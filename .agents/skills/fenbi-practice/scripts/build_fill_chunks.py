"""以题号切分单选作答计划：兼容 paper+plan 批处理模式与通用 --answers 微批分段模式。"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from plans import read_json, validate_plan

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def batches(paper, plan, size=5):
    """按题号将已校验的 paper+plan 切分为指定大小的批次字典列表。"""
    if type(size) is not int or size <= 0:
        raise ValueError("每批题数必须是正整数")
    answers = list(validate_plan(paper, plan).items())
    return [dict(answers[i : i + size]) for i in range(0, len(answers), size)]


def parse_answers(text: str) -> dict[int, str]:
    """解析 JSON 字典（{\"1\":\"D\"}）、JSON 二维数组或纯文本答案表（1C 2B）。"""
    stripped = text.strip()
    if stripped.startswith("{"):
        data = json.loads(stripped)
        return {int(k): str(v).strip().upper() for k, v in data.items()}
    if stripped.startswith("["):
        data = json.loads(stripped)
        return {int(q): str(a).strip().upper() for q, a in data}
    pairs = re.findall(r"(?<!\d)(\d{1,3})\s*[:.\-]?\s*([ABCDabcd])(?!\w)", text)
    return {int(q): a.upper() for q, a in pairs}


def build_dispatch_chunks(
    answers: dict[int, str],
    batch_size: int = 5,
    chunk_size: int = 25,
    expected: int = 0,
) -> dict:
    """将 1..N 答案字典切分为 chunk_size 大段与 batch_size 浏览器微批次。"""
    if type(batch_size) is not int or batch_size <= 0:
        raise ValueError("batch_size 必须是正整数")
    if type(chunk_size) is not int or chunk_size <= 0:
        raise ValueError("chunk_size 必须是正整数")
    if not answers:
        raise ValueError("未解析出有效的题号与选项")
    for q, a in answers.items():
        if a not in ("A", "B", "C", "D"):
            raise ValueError(f"第 {q} 题答案 '{a}' 不合法")

    total = expected or max(answers)
    missing = sorted(set(range(1, total + 1)) - set(answers.keys()))
    if missing:
        raise ValueError(f"缺少以下题号答案: {missing}")

    qnums = list(range(1, total + 1))
    chunks = []
    batch_num = 1
    for c_idx, c_start in enumerate(range(0, len(qnums), chunk_size), start=1):
        chunk_qs = qnums[c_start : c_start + chunk_size]
        sub_batches = []
        for b_start in range(0, len(chunk_qs), batch_size):
            b_qs = chunk_qs[b_start : b_start + batch_size]
            sub_batches.append(
                {
                    "batch_index": batch_num,
                    "start": b_qs[0],
                    "end": b_qs[-1],
                    "pairs": [[q, answers[q]] for q in b_qs],
                }
            )
            batch_num += 1
        chunks.append(
            {
                "chunk_index": c_idx,
                "start": chunk_qs[0],
                "end": chunk_qs[-1],
                "target_checked_count": chunk_qs[-1],
                "batches": sub_batches,
            }
        )
    return {"total": total, "batch_size": batch_size, "chunk_size": chunk_size, "chunks": chunks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", nargs="?", help="paper.json 路径（paper+plan 模式）")
    parser.add_argument("plan", nargs="?", help="plan.json 路径（paper+plan 模式）")
    parser.add_argument("--answers", help="通用微批模式：答案文件路径（.json/.txt）或内联答案字符串")
    parser.add_argument("--batch-size", type=int, default=5, help="每批题数（默认 5）")
    parser.add_argument("--chunk-size", type=int, default=25, help="仅 --answers 模式：每段派发题数（默认 25）")
    parser.add_argument("--expected", type=int, default=0, help="仅 --answers 模式：期望总题数")
    parser.add_argument("--json", action="store_true", help="仅 --answers 模式：以 JSON 结构化输出")
    args = parser.parse_args()

    if args.answers is not None:
        try:
            ans_path = Path(args.answers)
            raw = ans_path.read_text(encoding="utf-8") if ans_path.exists() else args.answers
            result = build_dispatch_chunks(
                parse_answers(raw),
                batch_size=args.batch_size,
                chunk_size=args.chunk_size,
                expected=args.expected,
            )
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            parser.error(str(exc))
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            for chunk in result["chunks"]:
                print(
                    f"\n### Chunk {chunk['chunk_index']} "
                    f"(Q{chunk['start']}-Q{chunk['end']}, target checkedCount={chunk['target_checked_count']})"
                )
                for b in chunk["batches"]:
                    print(f"- Batch {b['batch_index']} (Q{b['start']}-Q{b['end']}): {json.dumps(b['pairs'])}")
        return

    if not args.paper or not args.plan:
        parser.error("必须同时提供 paper 和 plan，或传入 --answers 进入通用微批模式")
    try:
        paper = read_json(args.paper)
        chunks = batches(paper, read_json(args.plan), args.batch_size)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(dict(paper_id=paper["id"], batches=chunks), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
