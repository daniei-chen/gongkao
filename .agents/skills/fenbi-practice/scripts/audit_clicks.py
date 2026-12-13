"""逐题对照计划与从页面独立回读的答题卡，存在漏答或不符时退出码为 1。"""

import argparse
import json

from plans import read_json, validate_plan


def audit(paper, plan, sheet):
    expected = validate_plan(paper, plan)
    observed = validate_plan(paper, sheet, partial=True)
    count = sheet.get('answered_count', len(observed))
    if type(count) is not int or not 0 <= count <= len(expected):
        raise ValueError('页面已答数不合法')
    missing = [i for i in expected if i not in observed]
    wrong = [dict(number=i, expected=expected[i], observed=value)
             for i, value in observed.items() if expected[i] != value]
    return dict(paper_id=paper['id'], total=len(expected), observed=len(observed),
                answered_count=count, missing=missing, mismatches=wrong,
                ok=not missing and not wrong and count == len(observed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paper')
    parser.add_argument('plan')
    parser.add_argument('sheet')
    args = parser.parse_args()
    try:
        report = audit(read_json(args.paper), read_json(args.plan), read_json(args.sheet))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
