#!/usr/bin/env python3
"""Audit browser subagent transcript.jsonl against a master Fenbi answer key before submission."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def parse_answers(text: str) -> dict[int, str]:
    """Parse answer keys from JSON dict (`{\"1\": \"D\"}`), JSON 2D list, or text (`1C 2B`)."""
    stripped = text.strip()
    if stripped.startswith("{"):
        data = json.loads(stripped)
        return {int(k): str(v).strip().upper() for k, v in data.items()}
    if stripped.startswith("["):
        data = json.loads(stripped)
        return {int(q): str(a).strip().upper() for q, a in data}
    pairs = re.findall(r"(?<!\d)(\d{1,3})\s*[:.\-]?\s*([ABCDabcd])(?!\w)", text)
    return {int(q): a.upper() for q, a in pairs}


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit subagent click scripts before Fenbi submission.")
    parser.add_argument("--transcript", required=True, help="Path to subagent transcript.jsonl.")
    parser.add_argument("--answers", required=True, help="Path to answer key file (.json/.txt) or inline answer string.")
    parser.add_argument("--expected-count", type=int, default=0, help="Expected total questions (default: max in key).")
    parser.add_argument("--last-step-json", help="Optional latest step_*.json to verify live checkedCount.")
    args = parser.parse_args()

    ans_path = Path(args.answers)
    raw_ans = ans_path.read_text(encoding="utf-8") if ans_path.exists() else args.answers
    master = parse_answers(raw_ans)
    total = args.expected_count or max(master)
    if len(master) < total:
        print(f"ERROR: Master key has {len(master)} entries, expected {total}.", file=sys.stderr)
        return 1

    lines = [json.loads(line) for line in Path(args.transcript).read_text(encoding="utf-8").splitlines() if line.strip()]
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
            pairs = [(int(m.group(1)), m.group(2).upper()) for m in re.finditer(r"\[(\d+),\s*['\"]([ABCDabcd])['\"]\]", script)]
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
                anomalies.append(f"step_line={idx} ({intent}): ok={ok}, cnt={cnt}, delta={delta}, expected=+{len(pairs)}, diffs={diffs}")
            if ok == "true":
                for q, a in pairs:
                    clicked[q] = a

    live_checked = None
    if args.last_step_json:
        last_data = json.loads(Path(args.last_step_json).read_text(encoding="utf-8"))
        live_checked = last_data.get("value", {}).get("checkedCount")

    missing = sorted(set(range(1, total + 1)) - set(clicked.keys()))
    mismatches = [(q, clicked.get(q), master[q]) for q in range(1, total + 1) if clicked.get(q) != master[q]]

    print(f"Audited successful clicks: {len(clicked)}/{total}")
    if live_checked is not None:
        print(f"Latest live checkedCount: {live_checked}")
    if anomalies:
        print("Anomalies observed during run:")
        for item in anomalies:
            print(f"  - {item}")

    if missing or mismatches or (live_checked is not None and live_checked != total):
        if missing:
            print(f"FAIL: Missing from successful clicks: {missing}", file=sys.stderr)
        if mismatches:
            print(f"FAIL: Letter mismatches: {mismatches}", file=sys.stderr)
        if live_checked is not None and live_checked != total:
            print(f"FAIL: live checkedCount={live_checked} != {total}", file=sys.stderr)
        return 1

    print("PASS: 100% zero-deviation click audit succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
