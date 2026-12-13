"""将粉笔 div.ti JSON 或逐行 UIA 文本解析为 Markdown 和 plans.py 可用的试卷。"""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


# 材料和分区标题与题号同级，遇到它们时上一题的 D 项已经结束。
_HEADER = re.compile(
    r'^(?:(?P<number>\d+)[.．、]\s*单选题|(?P<unnumbered>单选题)|'
    r'(?P<material>材料)(?:[：:](?P<inline>.*))?|'
    r'(?P<section>政治理论|常识判断|数量关系|言语理解与表达|判断推理|资料分析)'
    r'(?:[ \t]*[（(]\d+题[）)])?)$', re.M)
_LABEL = re.compile(r'^([A-D])(?:[．.、：:]|[ \t]+|$)', re.M)
_VISUAL = re.compile(
    r'图形|[上下左右如]图|[上下]表|柱状图|饼图|折线图|[图表]中|图片|\ufffc|'
    r'\[图\]|【图】|<img\b|!\[|\b(?:img|image)\b', re.I)


def extract_blocks(payload):
    """支持单块、块数组和浏览器返回的 value/data、blocks、items、qN_M 等包装。"""
    if isinstance(payload, dict):
        if 'txt' in payload:
            return [payload]
        if 'value' in payload:
            return extract_blocks(payload['value'])
        payload = [b for group in payload.values() if isinstance(group, list) for b in group]
    if isinstance(payload, list):
        blocks = [b for b in payload if isinstance(b, dict) and 'txt' in b]
        if blocks:
            return blocks
    raise ValueError('JSON 中未找到带 txt 的题目块')


def _parts(text):
    text = '\n'.join(line.strip() for line in text.lstrip('\ufeff').splitlines() if line.strip())
    heads = list(_HEADER.finditer(text))
    if not heads:
        raise ValueError('未找到单选题题号或材料标题')
    for i, head in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        yield head, text[head.end():end].strip()


def _choices(number, body):
    # UIA 可能将纯图片选项读成连续的 A B C D，或 A A B B C C D D。
    labels = list(_LABEL.finditer(body))
    if not re.fullmatch('AA?BB?CC?DD?', ''.join(m[1] for m in labels)):
        raise ValueError(f'第 {number} 题缺少或错排 A、B、C、D 选项标记')
    starts = [next(m for m in labels if m[1] == letter) for letter in 'ABCD']
    ends = [m.start() for m in starts[1:]] + [len(body)]
    options = {m[1]: body[m.end():end].strip() for m, end in zip(starts, ends)}
    return body[:starts[0].start()].strip(), options


def _material(text):
    content, numbers = [], set()
    for line in text.splitlines():
        if re.fullmatch(r'(?:\d+\s*题\s*)+', line):
            numbers.update(map(int, re.findall(r'\d+', line)))
        elif line != '请选择题':
            content.append(line)
    return '\n'.join(content).strip(), numbers


def _media(block):
    # 仅保留文件名，不把访问参数、用户信息、临时链接或内嵌图片写进试卷。
    images = []
    for src in block.get('imgSrcs') or []:
        if not src:
            continue
        url = urlsplit(src)
        name = url.path.rsplit('/', 1)[-1] if url.scheme in ('', 'http', 'https') else ''
        images.append(name or '未命名图片')
    tables = block.get('tblData') or []
    if not isinstance(tables, list):
        tables = [tables]
    return images, tables, bool(block.get('has_images') or images or tables)


def parse_blocks(blocks, expected=0) -> list[dict]:
    """按题号返回完整试卷。expected 为 0 时只验证从 1 开始连续，无法检测末尾截断。"""
    if type(expected) is not int or expected < 0:
        raise ValueError('expected 必须是非负整数')
    questions = {}
    by_number = {}
    pending = None
    for block in blocks:
        if not isinstance(block, dict) or not isinstance(block.get('txt'), str):
            raise ValueError('每个题目块都需要字符串 txt')
        media = _media(block)
        # 默认材料只覆盖同一块内的题。明确列出题号时，也能跨块关联。
        current = pending
        for head, body in _parts(block['txt']):
            if head['section']:
                current = pending = None
                continue
            if head['material']:
                text, numbers = _material((head['inline'] or '') + '\n' + body)
                current = pending = (text, media)
                if numbers:
                    by_number.update(dict.fromkeys(numbers, current))
                    current = pending = None
                continue
            if head['unnumbered']:
                raise ValueError('单选题缺少题号')
            number = int(head['number'])
            if number < 1 or (expected and number > expected):
                raise ValueError(f'题号 {number} 超出试卷范围')
            if number in questions:
                raise ValueError(f'重复题号 {number}')
            pending = None
            stem, options = _choices(number, body)
            images, tables, visual = media
            group = by_number.get(number, current)
            material = ''
            if group:
                material, shared = group
                if shared is not media:
                    images, tables = shared[0] + images, shared[1] + tables
                visual = visual or shared[2] or not material
                material = material or '【材料无文字，请核对原图】'
            # plans.py 只按文字匹配。表格、缺图、空选项都需要人工核对。
            visual = (visual or not stem or any(not v or v == k for k, v in options.items())
                      or bool(_VISUAL.search(material + '\n' + body)))
            questions[number] = dict(number=number, stem=stem, options=options,
                                     material=material, has_images=visual,
                                     images=images, tables=tables)
    if not questions:
        raise ValueError('未解析到任何题目')
    if pending:
        raise ValueError('末尾材料后缺少题目')
    for n in range(1, (expected or max(questions)) + 1):
        if n not in questions:
            raise ValueError(f'缺少题号 {n}')
    return [questions[n] for n in sorted(questions)]


def render_markdown(title, questions):
    lines = [f'# {title}', '', f'共 {len(questions)} 题', '']
    previous = ''
    for q in questions:
        if q['material'] and q['material'] != previous:
            lines.extend(['### 综合材料', '', q['material'], ''])
        previous = q['material']
        lines.extend([f"**{q['number']}.** {q['stem']}", ''])
        if q['has_images']:
            lines.append('> 需核对原题图表或缺失内容，禁止自动复用文字答案。')
        if q['images']:
            lines.append('> 附图文件名 ' + '、'.join(q['images']))
        for table in q['tables']:
            value = table if isinstance(table, str) else json.dumps(table, ensure_ascii=False)
            lines.extend(['', '```text', value, '```'])
        for label, text in q['options'].items():
            lines.append(f"- **{label}.** {text or '【无文字】'}")
        lines.append('')
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, nargs='+', required=True, help='JSON 块或 UIA .txt 文件')
    parser.add_argument('--title', required=True)
    parser.add_argument('--id', help='试卷唯一标识，默认采用标题')
    parser.add_argument('--expected', type=int, default=0, help='实测总题数，省略时仅检查题号连续性')
    parser.add_argument('--output', type=Path, required=True, help='Markdown 输出路径')
    parser.add_argument('--json-out', type=Path, help='供 plans.py 使用的 JSON 输出路径')
    args = parser.parse_args(argv)
    try:
        paper_id = args.id if args.id is not None else args.title
        if not paper_id.strip():
            raise ValueError('试卷 id 不能为空')
        blocks = []
        for path in args.inputs:
            text = path.read_text(encoding='utf-8-sig')
            if path.suffix.lower() == '.txt':
                blocks.append({'txt': text})
            else:
                blocks.extend(extract_blocks(json.loads(text)))
        questions = parse_blocks(blocks, args.expected)
        outputs = [(args.output, render_markdown(args.title, questions))]
        if args.json_out:
            paper = dict(id=paper_id, title=args.title, questions=questions)
            outputs.append((args.json_out, json.dumps(paper, ensure_ascii=False, indent=2) + '\n'))
        paths = [p.resolve() for p in args.inputs + [p for p, _ in outputs]]
        if len(set(paths)) != len(paths):
            raise ValueError('输入和输出文件路径不能重复')
        for path, content in outputs:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'已解析 {len(questions)} 题，需核对图表或缺失内容 {sum(q["has_images"] for q in questions)} 题')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
