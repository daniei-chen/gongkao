"""把页面实测表和行测题型目录生成为一份可离线检索的 HTML。"""

import argparse
import json
import re
from pathlib import Path

if __package__:
    from .find_topic import ALIASES
else:
    from find_topic import ALIASES


ROOT = Path(__file__).resolve().parents[1]
HEADER = ['区域', '功能', '操作路径', '核验与边界', '证据']
MARKER = '__FENBI_MAP_DATA__'


def cells(line):
    return [cell.strip().replace(r'\|', '|') for cell in
            re.split(r'(?<!\\)\|', line.strip().strip('|'))]


def read_pages(source):
    lines = source.splitlines()
    positions = [i for i, line in enumerate(lines) if cells(line) == HEADER]
    if len(positions) != 1:
        raise ValueError('page-map.md 需要一张表格，列名为 ' + '、'.join(HEADER))
    start = positions[0]
    divider = cells(lines[start + 1]) if start + 1 < len(lines) else []
    if len(divider) != len(HEADER) or not all(re.fullmatch(':?-+:?', c) for c in divider):
        raise ValueError('请检查页面表格的分隔行')
    pages = []
    for i, line in enumerate(lines[start + 2:], start + 3):
        if '|' not in line:
            break
        row = cells(line)
        if len(row) != len(HEADER) or not all(row) or row[-1] not in ('直连', '入口', '留存'):
            raise ValueError(f'page-map.md 第 {i} 行的字段或证据类型不正确')
        pages.append(row)
    if not pages:
        raise ValueError('页面表格为空')
    date = re.search(r'(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)', '\n'.join(lines[:start]))
    return pages, date[0] if date else ''


def read_topics(source):
    topics = []
    seen = set()
    for i, line in enumerate(source.splitlines(), 1):
        if not line.strip():
            continue
        path = tuple(part.strip() for part in line.split('>'))
        if not all(path) or path in seen or (len(path) > 1 and path[:-1] not in seen):
            raise ValueError(f'xingce-paths.txt 第 {i} 行含空节点、路径重复或缺少上级')
        seen.add(path)
        topics.append(path)
    if not topics:
        raise ValueError('题型目录为空')
    return topics


def build(output, root=ROOT):
    refs = root / 'references'
    pages, date = read_pages((refs / 'page-map.md').read_text(encoding='utf-8-sig'))
    topics = read_topics((refs / 'xingce-paths.txt').read_text(encoding='utf-8-sig'))
    template = (root / 'assets' / 'map.html').read_text(encoding='utf-8')
    if template.count(MARKER) != 1:
        raise ValueError('导航页模板数据占位符异常')
    names = {name for path in topics for name in path}
    aliases = {short: name for short, name in ALIASES.items() if name in names}
    data = json.dumps(dict(pages=pages, topics=topics, date=date, aliases=aliases), ensure_ascii=False,
                      separators=(',', ':')).replace('<', r'\u003c')
    if output.suffix.lower() not in ('.html', '.htm') or output.resolve() == root / 'assets' / 'map.html':
        raise ValueError('请另选 HTML 输出文件，保留导航页模板')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(template.replace(MARKER, data), encoding='utf-8', newline='\n')
    return len(pages), len(topics)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='输出文件，如 fenbi-map.html')
    args = parser.parse_args()
    try:
        pages, topics = build(args.output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'{args.output}   {pages} 项页面功能 · {topics} 条行测路径')


if __name__ == '__main__':
    main()
