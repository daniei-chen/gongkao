"""按行测目录快照定位粉笔题型。只读本地目录，不访问网页或开题。"""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


SOURCE = Path(__file__).resolve().parents[1] / "references" / "xingce-paths.txt"
ALIASES = {
    "政治": "政治理论", "政理": "政治理论", "常识": "常识判断",
    "数量": "数量关系", "言语": "言语理解与表达", "言语理解": "言语理解与表达",
    "判断": "判断推理", "资料": "资料分析", "资分": "资料分析",
    "马哲": "马克思主义哲学", "时政": "时事政治",
    "数运": "数学运算", "排列组合": "排列组合问题", "工程": "工程问题",
    "行程": "行程问题", "概率": "概率问题", "几何": "几何问题",
    "逻填": "逻辑填空", "选词填空": "逻辑填空", "片段": "片段阅读",
    "主旨": "中心理解题", "主旨概括": "中心理解题", "语句排序": "语句排序题",
    "图推": "图形推理", "类比": "类比推理", "定义": "定义判断",
    "逻判": "逻辑判断", "加强": "加强题型", "削弱": "削弱题型",
    "比重": "比重问题", "平均数": "平均数问题", "倍数": "倍数与比值相关",
}
LABELS = {"module": "模块", "branch": "分支", "all": "全部", "leaf": "末级"}


def parse_paths(lines):
    """保留网页顺序。名称内部可以包含 / 或 -，只有 > 分隔目录层级。"""
    paths = {}
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        path = tuple(part.strip() for part in line.split(">"))
        if not all(path):
            raise ValueError(f"第 {number} 行有空白层级")
        if path in paths:
            raise ValueError(f"第 {number} 行路径重复，{' > '.join(path)}")
        paths[path] = number
    if not paths:
        raise ValueError("行测目录为空")
    for path, number in paths.items():
        if len(path) > 1 and path[:-1] not in paths:
            raise ValueError(f"第 {number} 行缺少上级，{' > '.join(path[:-1])}")
    return list(paths)


def load_paths():
    with SOURCE.open(encoding="utf-8-sig") as source:
        return parse_paths(source)


def match(paths, query):
    # 显式路径按连续层级精确匹配，避免把错序或缺级的路径当作关键词。
    if re.search(r"[>＞→]", query):
        names = [name.strip() for name in re.split(r"[>＞→]", query)]
        if not all(names):
            raise ValueError("路径中有空白层级")
        suffix = tuple(ALIASES.get(name, name) for name in names)
        return [path for path in paths if path[-len(suffix):] == suffix]

    # 优先完整名称和简称，同时保留词义。“数量”可单指数量关系，
    # “图推 数量”则能找到图形推理下的数量规律。相同分数保留全部候选。
    terms = {word: ALIASES.get(word, word) for word in query.split()}
    scores = {}
    for path in paths:
        if all(full in path or any(word in name for name in path) for word, full in terms.items()):
            scores[path] = sum(full in path for full in terms.values())
    best = max(scores.values(), default=0)
    # 仅因上级已满足全部关键词而命中的子树，留给 --children 逐级展开。
    return [path for path, score in scores.items() if score == best and scores.get(path[:-1]) != best]


def lookup(paths, query="", module=None, children=False):
    counts = Counter(path[:-1] for path in paths)

    def describe(path):
        if len(path) == 1:
            kind = "module"
        elif path[-1] == "全部":
            kind = "all"
        else:
            kind = "branch" if counts[path] else "leaf"
        return {"path": list(path), "kind": kind, "depth": len(path), "child_count": counts[path]}

    modules = [p[0] for p in paths if len(p) == 1]
    if module is not None:
        module = ALIASES.get(module.strip(), module.strip())
        if module not in modules:
            raise ValueError("未知模块，请选用" + "、".join(modules) + "或其简称")
        paths = [p for p in paths if p[0] == module]

    query = query.strip()
    parent = None
    hits = match(paths, query) if query else [p for p in paths if len(p) == 1]
    if not query and module is None:
        status, message = "modules", "行测模块。用模块名加 --children 查看下一级。"
    elif not hits:
        status, message = "not_found", "未匹配，请检查模块或缩短关键词。不可自动开题。"
    elif len(hits) > 1:
        status, message = "ambiguous", "未唯一定位。请补充上级关键词或 --module，不可自动开题。"
    elif children:
        selected = hits[0]
        parent = describe(selected)
        hits = [p for p in paths if p[:-1] == selected]
        status, message = "children", "下一级" if hits else "该入口没有下一级。"
    else:
        status, message = "unique", "已唯一定位。请在页面核对完整路径。"
    return {"status": status, "message": message, "parent": parent,
            "count": len(hits), "results": [describe(path) for path in hits]}


def render(item):
    suffix = f"（下一级 {item['child_count']} 项）" if item["child_count"] else ""
    return f"[{LABELS[item['kind']]}] {' > '.join(item['path'])}{suffix}"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="示例  图推 --children | 特殊问法 --module 判断 | 逻填 转折 | \"资料 > 增长率\"",
    )
    parser.add_argument("keywords", nargs="*", help="关键词、简称或带引号的 > 路径，省略时列出模块")
    parser.add_argument("--module", help="限定模块，例如言语、判断、资料")
    parser.add_argument("--children", action="store_true", help="仅列出唯一命中入口的下一级")
    parser.add_argument("--json", action="store_true", help="输出 JSON，只有 status=unique 表示唯一定位")
    args = parser.parse_intermixed_args(argv)
    try:
        data = lookup(load_paths(), " ".join(args.keywords), args.module, args.children)
    except (OSError, ValueError) as exc:
        data = {"status": "error", "message": str(exc), "parent": None, "count": 0, "results": []}
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        if data["parent"]:
            print(render(data["parent"]))
        print(data["message"])
        for item in data["results"]:
            print(render(item))
    return {"not_found": 1, "error": 2, "ambiguous": 3}.get(data["status"], 0)


if __name__ == "__main__":
    raise SystemExit(main())
