#!/usr/bin/env python3
"""Split a Fenbi 1..N answer key into timeout-safe 5-item batches and subagent chunks."""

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
    parser = argparse.ArgumentParser(description="Build 5-question Fenbi fill batches and chunks.")
    parser.add_argument("--answers", required=True, help="Path to answer key file (.json/.txt) or inline answer string.")
    parser.add_argument("--batch-size", type=int, default=5, help="Questions per browser script step (default: 5).")
    parser.add_argument("--chunk-size", type=int, default=25, help="Questions per subagent message (default: 25).")
    parser.add_argument("--expected", type=int, default=0, help="Expected total question count.")
    args = parser.parse_args()

    ans_path = Path(args.answers)
    raw = ans_path.read_text(encoding="utf-8") if ans_path.exists() else args.answers
    answers = parse_answers(raw)
    if not answers:
        print("ERROR: No valid question-answer pairs parsed.", file=sys.stderr)
        return 1

    total = args.expected or max(answers)
    missing = sorted(set(range(1, total + 1)) - set(answers.keys()))
    if missing:
        print(f"ERROR: Missing answers for questions: {missing}", file=sys.stderr)
        return 1

    qnums = list(range(1, total + 1))
    batch_num = 1
    chunk_num = 1
    for c_start in range(0, len(qnums), args.chunk_size):
        chunk_qs = qnums[c_start : c_start + args.chunk_size]
        print(f"\n### Chunk {chunk_num} (Q{chunk_qs[0]}-Q{chunk_qs[-1]}, target checkedCount={chunk_qs[-1]})")
        for b_start in range(0, len(chunk_qs), args.batch_size):
            b_qs = chunk_qs[b_start : b_start + args.batch_size]
            arr = [[q, answers[q]] for q in b_qs]
            print(f"- Batch {batch_num} (Q{b_qs[0]}-Q{b_qs[-1]}): {json.dumps(arr)}")
            batch_num += 1
        chunk_num += 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
