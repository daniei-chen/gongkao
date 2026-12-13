"""离线核对粉笔练习历史或行测成绩报告，只输出可核实的统计和选项。"""

import argparse
import json
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path


NUMBER = r'\d{1,3}(?:\.\d{1,6})?'
DATE = r'\d{4}[./-]\d{2}[./-]\d{2}'
PRACTICE = re.compile(r'共\n*(\d+)\n*题\n*[,，]\n*答对\n*(\d+)\n*题')
MODULES = ('政治理论', '常识判断', '数量关系', '言语理解与表达', '判断推理', '资料分析')
MODULE = re.compile(r'(' + '|'.join(MODULES) + r')总题数:?(\d+)题答对:?(\d+)[道题]')
COUNTS = re.compile(r'共计:?(\d+)题答对:?(\d+)题答错:?(\d+)题未答:?(\d+)题')
DURATION = re.compile(r'用时:?(?:(\d+)分)?(\d+)秒')
QUESTION = re.compile(r'(?<!\d)(?:(\d+)[.．、]单选题|第(\d+)题(?:单选题|(?=:?(?:正确答案|[A-D]正确答案))))')


def compact(text):
    return re.sub(r'\s+', '', text).replace('：', ':').replace('／', '/')


def as_score(value):
    if not re.fullmatch(NUMBER, str(value)) or Decimal(str(value)) > 100:
        raise ValueError('分数应为 0 到 100 之间的数值')
    return float(value)


def iso_date(value):
    try:
        return date.fromisoformat(re.sub(r'[./]', '-', value)).isoformat()
    except ValueError:
        raise ValueError('请核对日期，格式为 YYYY-MM-DD') from None


def history(text, title, day, score=None):
    """按卷名、日期和可选分数筛选。保留重复行，避免合并同名场次。"""
    if not title.strip():
        raise ValueError('请提供完整卷名')
    day = iso_date(day)
    score = as_score(score) if score is not None else None
    # 只从行首或明确的记录边界开始匹配，避免把短标题当作长标题的后缀。
    lines = '\n'.join(compact(line) for line in text.splitlines() if line.strip())
    lines = PRACTICE.sub(r'\g<0>\n', lines)
    header = r'(?m)(?:^|(?<=批量管理)|(?<=继续做题)|(?<=/100分))' + re.escape(compact(title))
    row = re.compile(header + rf'\n*难度:?\n*({NUMBER})\n*({DATE})\n*')
    points = re.compile(rf'({NUMBER})\n*/\n*100(?!\d)\n*分?')
    matches, unfinished = [], 0
    for match in row.finditer(lines):
        difficulty, stamp = match.groups()
        if iso_date(stamp) != day:
            continue
        if lines.startswith('继续做题', match.end()):
            unfinished += 1
            continue
        grade = points.match(lines, match.end())
        if grade:
            value = as_score(grade[1])
            if score is None or value == score:
                matches.append(dict(score=value, difficulty=float(difficulty)))
            continue
        practice = PRACTICE.match(lines, match.end())
        if not practice:
            raise ValueError('同日同名记录不完整，请保留分数、题数统计或继续做题标记')
        total, correct = map(int, practice.groups())
        if total < 1 or correct > total:
            raise ValueError('练习总题数应大于零，答对数不能超过总题数')
        if score is None:
            matches.append(dict(total=total, correct=correct, difficulty=float(difficulty)))
    state = 'unique' if len(matches) == 1 else 'ambiguous' if matches else 'no_match'
    return dict(ok=state == 'unique', state=state, date=day, unfinished=unfinished, completed=matches)


def modules(text, total, correct):
    result = {}
    for match in MODULE.finditer(text):
        name, size, count = match.groups()
        size, count = int(size), int(count)
        if name in result or count > size:
            raise ValueError('模块重复或答对数超过题数')
        result[name] = dict(total=size, correct=count)
        duration = DURATION.match(text, match.end())
        rate = re.compile(r'正确率:?\d+(?:\.\d+)?%').match(text, match.end())
        if rate:
            duration = DURATION.match(text, rate.end())
        if duration:
            result[name]['seconds'] = seconds(duration)
    size = sum(row['total'] for row in result.values())
    count = sum(row['correct'] for row in result.values())
    if (size > total or count > correct or size - count > total - correct
            or (len(result) == len(MODULES) and size != total)):
        raise ValueError('模块合计与全卷不符')
    return result, size == total


def seconds(match):
    minutes, remainder = match.groups()
    return int(minutes or 0) * 60 + int(remainder)


def wrong_details(text, total, incorrect):
    headings = list(QUESTION.finditer(text))
    found, seen = [], set()
    for i, heading in enumerate(headings):
        number = int(heading[1] or heading[2])
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        # 只看本题判卷栏。排除解析、讨论与来源里的题号和字母。
        block = re.split('解析|题目讨论|来源|笔记|答题卡', text[heading.end():end], 1)[0]
        if number in seen or not 1 <= number <= total:
            raise ValueError('题号重复或越界，请核对逐题区范围')
        seen.add(number)
        if block.count('正确答案') != 1 or block.count('你的答案') != 1:
            continue
        # 脱敏文本常只剩四个选项字母，且“易错项”紧跟判卷栏。先排除两处干扰。
        block = re.sub(r'^ABCD(?=[A-D]?正确答案)', '', block)
        block = re.split(r'[A-D]易错项', block, 1)[0]
        # 粉笔常把字母放在字段名前。若两种顺序都能读通，保留歧义。
        pairs = re.findall(r'([A-D])正确答案([A-D])你的答案', block)
        pairs += re.findall(r'正确答案:?([A-D])你的答案:?([A-D])', block)
        if len(pairs) == 1 and pairs[0][0] != pairs[0][1]:
            found.append(dict(number=number, correct=pairs[0][0], selected=pairs[0][1]))
    if len(found) > incorrect:
        raise ValueError('逐题识别的错题数超过报告统计')
    return found


def report(text, title=None, score=None):
    # 相邻的难度和得分都是数字。压缩空白前先读取带标签的分数。
    raw_prefix = text.split('共计', 1)[0]
    values = re.findall(rf'(?<![\d.])({NUMBER})\s*[/／]\s*100\s*我的得分', raw_prefix)
    values += re.findall(rf'我的得分\s*[:：]?\s*({NUMBER})\s*[/／]\s*100(?!\d)', raw_prefix)
    text = compact(text)
    counts = list(COUNTS.finditer(text))
    if len(counts) != 1:
        raise ValueError('需要单份报告的共计、答对、答错和未答四项')
    summary = counts[0]
    prefix, body = text[:summary.start()], text[summary.end():]
    if title is not None:
        name = re.escape(compact(title))
        if not name or not re.match(name + r'(?=设置|下载|得分数据|难度|我的得分|\d+(?:\.\d+)?/100)', prefix):
            raise ValueError('报告开头与指定卷名不符')
    # 仅从“我的得分”读取分数，避免误取最高分、平均分等字段。
    if len(values) != 1:
        raise ValueError('需保留一份带有“我的得分”和满分 100 的成绩栏')
    points = as_score(values[0])
    if score is not None and as_score(score) != points:
        raise ValueError('报告得分与指定分数不符')
    total, correct, incorrect, unanswered = map(int, summary.groups())
    if total < 1 or correct + incorrect + unanswered != total:
        raise ValueError('答对、答错与未答合计不等于总题数')
    result = dict(ok=True, score=points, total=total, correct=correct, incorrect=incorrect,
                  unanswered=unanswered)
    timer = DURATION.match(body)
    elapsed = re.search(r'(?<!\d)(?:(\d+)\s*分\s*)?(\d+)\s*秒\s*总用时', raw_prefix)
    if timer and elapsed and seconds(timer) != seconds(elapsed):
        raise ValueError('考试情况和得分数据中的总用时不符')
    if timer or elapsed:
        result['seconds'] = seconds(timer or elapsed)
    average = re.search(rf'(?<![\d.])({NUMBER})平均分', prefix)
    beaten = re.search(rf'(?<![\d.])({NUMBER})%已击败考生', prefix)
    if average:
        result['average_score'] = as_score(average[1])
    if beaten:
        result['beaten_percent'] = as_score(beaten[1])
    start = QUESTION.search(body)
    stats = body[:start.start()] if start else body
    result['modules'], result['modules_complete'] = modules(stats, total, correct)
    result['wrong_details'] = wrong_details(body, total, incorrect)
    result['wrong_details_complete'] = len(result['wrong_details']) == incorrect
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    for name in ('history', 'report'):
        command = sub.add_parser(name)
        command.add_argument('input', help='UTF-8 页面纯文本文件，或 - 读取标准输入')
        command.add_argument('--title', required=name == 'history')
        command.add_argument('--score')
        if name == 'history':
            command.add_argument('--date', required=True)
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read() if args.input == '-' else Path(args.input).read_bytes()
        text = raw.decode('utf-8-sig')
    except (OSError, UnicodeError):
        parser.error('无法读取输入，请检查文件和 UTF-8 编码')
    try:
        if args.mode == 'history':
            result = history(text, args.title, args.date, args.score)
        else:
            result = report(text, args.title, args.score)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
