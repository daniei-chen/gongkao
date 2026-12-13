"""离线生成、复用与校验粉笔单选题的答题计划。"""

import argparse
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path


def _questions(paper):
    if not isinstance(paper, dict) or not isinstance(paper.get('id'), str) or not paper['id'].strip():
        raise ValueError('试卷缺少有效 id')
    questions = paper.get('questions')
    if not isinstance(questions, list) or not questions:
        raise ValueError('试卷 questions 不能为空')
    for n, q in enumerate(questions, 1):
        if not isinstance(q, dict) or type(q.get('number')) is not int or q['number'] != n:
            raise ValueError(f'题号必须从 1 连续递增，请检查第 {n} 题')
        if not isinstance(q.get('options'), dict) or set(q['options']) != set('ABCD'):
            raise ValueError(f'第 {n} 题缺少完整的 A、B、C、D 单选项')
    return questions


def _answers(raw, count):
    if not isinstance(raw, dict):
        raise ValueError('answers 须为题号到单个字母的映射')
    result = {}
    for key, value in raw.items():
        if type(key) is int:
            n = key
        elif isinstance(key, str) and re.fullmatch(r'[1-9][0-9]*', key):
            n = int(key)
        else:
            raise ValueError(f'题号无效 {key!r}')
        if not 1 <= n <= count:
            raise ValueError(f'第 {n} 题超出试卷范围 1–{count}')
        if n in result:
            raise ValueError(f'重复题号 {n}')
        if not isinstance(value, str) or not re.fullmatch('[A-Da-d]', value.strip()):
            raise ValueError(f'第 {n} 题只接受单个字母 A、B、C、D')
        result[n] = value.strip().upper()
    return result


def validate_plan(paper, plan, partial=False) -> dict[int, str]:
    """以当前试卷和实际答案为准，忽略计划中可能过期的统计字段。"""
    count = len(_questions(paper))
    if not isinstance(plan, dict) or plan.get('paper_id') != paper['id']:
        raise ValueError('答题计划与当前试卷 id 不匹配')
    answers = _answers(plan.get('answers'), count)
    if not partial and len(answers) != count:
        missing = sorted(set(range(1, count + 1)) - answers.keys())
        raise ValueError(f'还缺 {len(missing)} 题，题号 {missing}')
    return dict(sorted(answers.items()))


def _text(value):
    # 保留大小写、负号、上标、圈号和词间间隔，以免误合并不同题目。
    return ' '.join(unicodedata.normalize('NFC', value).split())


def _match(q):
    if q.get('images') or q.get('has_images') or q.get('tables') or q.get('skip_reuse'):
        return None
    options = q['options']
    if not all(isinstance(v, str) for v in (q.get('stem'), q.get('material', ''), *options.values())):
        return None
    stem = _text(q['stem'])
    choices = {label: _text(text) for label, text in options.items()}
    values = set(choices.values())
    if not stem or '' in values or len(values) != 4 or values == set('ABCD'):
        return None
    key = (stem, _text(q.get('material', '')), tuple(sorted(values)))
    return key, choices


def build_plan(paper, spec, sources=()) -> dict:
    """显式答案优先。将旧题所选文本映射到新题字母，冲突项留空。"""
    questions = _questions(paper)
    if isinstance(spec, str):
        letters = ''.join(spec.split())
        if len(letters) != len(questions):
            raise ValueError(f'答案串须有 {len(questions)} 个字母，实际 {len(letters)} 个')
        spec = dict(enumerate(letters, 1))
    explicit = _answers({} if spec is None else spec, len(questions))
    index = defaultdict(set)
    for old, previous in sources:
        for n, letter in validate_plan(old, previous, partial=True).items():
            match = _match(old['questions'][n - 1])
            if match:
                key, choices = match
                index[key].add(choices[letter])

    answers, reused, conflicts, missing = {}, [], [], []
    for n, question in enumerate(questions, 1):
        if n in explicit:
            answers[str(n)] = explicit[n]
            continue
        match = _match(question)
        if match:
            key, choices = match
            votes = index.get(key, set())
            if len(votes) == 1:
                answers[str(n)] = next(k for k, text in choices.items() if text in votes)
                reused.append(n)
                continue
            if votes:
                conflicts.append(n)
        missing.append(n)
    return dict(paper_id=paper['id'], answers=answers, missing=missing,
                reused=reused, conflicts=conflicts)


def _unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'JSON 中的键重复 {key!r}')
        obj[key] = value
    return obj


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'), object_pairs_hook=_unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paper', type=Path, help='当前试卷 JSON')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--answers', help='完整答案串，允许空格')
    group.add_argument('--answers-file', type=Path, help='题号到选项的 JSON 映射，允许只提供部分题号')
    parser.add_argument('--reuse', type=Path, action='append', nargs=2, default=[],
                        metavar=('OLD_PAPER', 'OLD_PLAN'), help='复用旧卷计划，可重复指定')
    parser.add_argument('--out', type=Path, required=True, help='新计划文件路径，禁止覆盖现有文件')
    args = parser.parse_args()
    try:
        spec = read_json(args.answers_file) if args.answers_file else args.answers
        if args.answers_file and not isinstance(spec, dict):
            raise ValueError('--answers-file 需要 JSON 对象，如 {"1":"B"}')
        sources = ((read_json(p), read_json(a)) for p, a in args.reuse)
        plan = build_plan(read_json(args.paper), spec, sources)
        with args.out.open('x', encoding='utf-8') as stream:
            json.dump(plan, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
    except FileExistsError:
        parser.error(f'{args.out} 已存在，请指定新的输出路径')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"已生成 {args.out}，已填 {len(plan['answers'])}，复用 {len(plan['reused'])}，"
          f"冲突 {plan['conflicts']}，待答 {plan['missing']}")


if __name__ == '__main__':
    main()
