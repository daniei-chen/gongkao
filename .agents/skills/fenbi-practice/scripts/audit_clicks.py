"""逐题审计粉笔填答一致性：兼容独立回读模式（paper+plan+sheet）与子代理日志审计模式（--transcript）。"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from build_fill_chunks import parse_answers
from plans import read_json, validate_plan

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def audit(paper, plan, sheet):
    """逐题比对计划（plan）与页面独立回读结果（sheet）。"""
    expected = validate_plan(paper, plan)
    observed = validate_plan(paper, sheet, partial=True)
    count = sheet.get("answered_count", len(observed))
    if type(count) is not int or not 0 <= count <= len(expected):
        raise ValueError("页面已答数不合法")
    missing = [i for i in expected if i not in observed]
    wrong = [
        dict(number=i, expected=expected[i], observed=value)
        for i, value in observed.items()
        if expected[i] != value
    ]
    return dict(
        paper_id=paper["id"],
        total=len(expected),
        observed=len(observed),
        answered_count=count,
        missing=missing,
        mismatches=wrong,
        ok=not missing and not wrong and count == len(observed),
    )


def audit_transcript(
    transcript_path: str | Path,
    answers_spec: str,
    expected_count: int = 0,
    last_step_json: str | Path | None = None,
) -> dict:
    """审计浏览器子代理 transcript.jsonl 中的点击脚本及最新页面 checkedCount。"""
    ans_path = Path(answers_spec)
    raw_ans = ans_path.read_text(encoding="utf-8") if ans_path.exists() else answers_spec
    master = parse_answers(raw_ans)
    if not master:
        raise ValueError("未解析出有效标准答案")
    total = expected_count or max(master)
    if len(master) < total or any(q not in master for q in range(1, total + 1)):
        raise ValueError(f"标准答案覆盖不全：实际 {len(master)} 题，期望 {total} 题")

    lines = [
        json.loads(line)
        for line in Path(transcript_path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    clicked: dict[int, str] = {}
    prev_cnt = 0
    anomalies: list[str] = []

    for idx, obj in enumerate(lines):
        for tc in obj.get("tool_calls") or []:
            if tc.get("name") != "webview_browser":
                continue
            args_dict = tc.get("args") or {}
            s_raw = args_dict.get("script", "")
            try:
                script = json.loads(s_raw) if isinstance(s_raw, str) and s_raw.startswith('"') else s_raw
            except Exception:
                script = s_raw
            pairs = [
                (int(m.group(1)), m.group(2).upper())
                for m in re.finditer(r"\[(\d+),\s*['\"]([ABCDabcd])['\"]\]", script)
            ]
            if not pairs:
                continue

            nxt = lines[idx + 1].get("content", "") if idx + 1 < len(lines) else ""
            m_ok = re.search(r'"ok":\s*(true|false)', nxt)
            m_cnt = re.search(r'"checkedCount":\s*(\d+)', nxt)
            ok = m_ok.group(1) if m_ok else "unknown"
            cnt = int(m_cnt.group(1)) if m_cnt else None
            delta = (cnt - prev_cnt) if cnt is not None else None
            if cnt is not None:
                prev_cnt = cnt

            diffs = [(q, a, master.get(q)) for q, a in pairs if master.get(q) != a]
            if ok != "true" or diffs or (delta is not None and delta != len(pairs)):
                intent = str(args_dict.get("intention", "")).strip('"')
                anomalies.append(
                    f"step_line={idx} ({intent}): ok={ok}, cnt={cnt}, delta={delta}, expected=+{len(pairs)}, diffs={diffs}"
                )
            if ok == "true":
                for q, a in pairs:
                    clicked[q] = a

    live_checked = None
    if last_step_json:
        last_data = json.loads(Path(last_step_json).read_text(encoding="utf-8"))
        live_checked = last_data.get("value", {}).get("checkedCount")

    missing = sorted(set(range(1, total + 1)) - set(clicked.keys()))
    mismatches = [(q, clicked.get(q), master[q]) for q in range(1, total + 1) if clicked.get(q) != master[q]]
    ok = not missing and not mismatches and (live_checked is None or live_checked == total)
    return {
        "total": total,
        "audited_clicks": len(clicked),
        "live_checked": live_checked,
        "anomalies": anomalies,
        "missing": missing,
        "mismatches": mismatches,
        "ok": ok,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", nargs="?", help="paper.json 路径（独立回读模式）")
    parser.add_argument("plan", nargs="?", help="plan.json 路径（独立回读模式）")
    parser.add_argument("sheet", nargs="?", help="observed.json 路径（独立回读模式）")
    parser.add_argument("--transcript", help="日志审计模式：子代理 transcript.jsonl 路径")
    parser.add_argument("--answers", help="日志审计模式：标准答案路径（.json/.txt）或内联答案")
    parser.add_argument("--expected-count", type=int, default=0, help="日志审计模式：期望总题数")
    parser.add_argument("--last-step-json", help="日志审计模式：最新 step_*.json 路径以校验 checkedCount")
    args = parser.parse_args()

    if args.transcript is not None:
        if not args.answers:
            parser.error("使用 --transcript 时必须提供 --answers")
        try:
            report = audit_transcript(
                args.transcript,
                args.answers,
                expected_count=args.expected_count,
                last_step_json=args.last_step_json,
            )
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1

        print(f"Audited successful clicks: {report['audited_clicks']}/{report['total']}")
        if report["live_checked"] is not None:
            print(f"Latest live checkedCount: {report['live_checked']}")
        if report["anomalies"]:
            print("Anomalies observed during run:")
            for item in report["anomalies"]:
                print(f"  - {item}")
        if not report["ok"]:
            if report["missing"]:
                print(f"FAIL: Missing from successful clicks: {report['missing']}", file=sys.stderr)
            if report["mismatches"]:
                print(f"FAIL: Letter mismatches: {report['mismatches']}", file=sys.stderr)
            if report["live_checked"] is not None and report["live_checked"] != report["total"]:
                print(f"FAIL: live checkedCount={report['live_checked']} != {report['total']}", file=sys.stderr)
            return 1
        print("PASS: 100% zero-deviation click audit succeeded.")
        return 0

    if not args.paper or not args.plan or not args.sheet:
        parser.error("必须提供 paper plan sheet，或传入 --transcript 与 --answers")
    try:
        report = audit(read_json(args.paper), read_json(args.plan), read_json(args.sheet))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
