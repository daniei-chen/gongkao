"""以题号切分完整单选计划，供当前浏览器按批填写。"""

import argparse
import json

from plans import read_json, validate_plan


def batches(paper, plan, size=5):
    if type(size) is not int or size <= 0:
        raise ValueError('每批题数必须是正整数')
    answers = list(validate_plan(paper, plan).items())
    return [dict(answers[i:i + size]) for i in range(0, len(answers), size)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paper')
    parser.add_argument('plan')
    parser.add_argument('--batch-size', type=int, default=5)
    args = parser.parse_args()
    try:
        paper = read_json(args.paper)
        chunks = batches(paper, read_json(args.plan), args.batch_size)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(dict(paper_id=paper['id'], batches=chunks), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
