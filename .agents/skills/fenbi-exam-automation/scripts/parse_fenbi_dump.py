#!/usr/bin/env python3
"""Parse Fenbi scraped `div.ti` JSON chunks into clean Markdown and structured JSON."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def extract_blocks(payload: Any) -> list[dict[str, Any]]:
    """Normalize different scraper JSON output shapes into a flat list of question blocks."""
    value = payload.get("value", payload) if isinstance(payload, dict) else payload
    if isinstance(value, list):
        return [b for b in value if isinstance(b, dict) and "txt" in b]
    if isinstance(value, dict):
        # Prefer explicit chunk keys in known formats (`data`, `q51_75`, etc.)
        for key in ("data", "blocks", "items", "q51_75"):
            sub = value.get(key)
            if isinstance(sub, list):
                return [b for b in sub if isinstance(b, dict) and "txt" in b]
        blocks: list[dict[str, Any]] = []
        for sub in value.values():
            if isinstance(sub, list):
                blocks.extend(b for b in sub if isinstance(b, dict) and "txt" in b)
        return blocks
    return []


def parse_blocks(blocks: list[dict[str, Any]]) -> dict[int, dict[str, Any]]:
    """Parse scraped `div.ti` blocks into a dict keyed by 1-based question number."""
    questions: dict[int, dict[str, Any]] = {}
    q_split_re = re.compile(r"(?m)(?=^\s*\d+\.\s*\n\s*单选题)")
    q_head_re = re.compile(r"^\s*(\d+)\.\s*\n\s*单选题\s*\n([\s\S]*)$")
    opts_re = re.compile(
        r"\n\s*A\s*\n([\s\S]*?)\n\s*B\s*\n([\s\S]*?)\n\s*C\s*\n([\s\S]*?)\n\s*D\s*\n([\s\S]*)$"
    )
    mat_re = re.compile(r"^(材料[\s\S]*?)(?=\n\s*\d+\.\s*\n\s*单选题)")

    for blk in blocks:
        txt = blk.get("txt", "")
        imgs = blk.get("imgSrcs") or []
        mat_match = mat_re.match(txt)
        material = mat_match.group(1).strip() if mat_match else ""
        # Strip navigation header line like "111题 112题 ..." inside Material header if present
        if material:
            material = re.sub(r"\n(?:\s*\d+题\s*)+$", "", material).strip()

        for part in q_split_re.split(txt):
            head_m = q_head_re.match(part.strip())
            if not head_m:
                continue
            qnum = int(head_m.group(1))
            body = head_m.group(2).strip()
            opt_m = opts_re.search(body)
            if opt_m:
                stem = body[: opt_m.start()].strip()
                opts = {
                    letter: re.sub(r"\s+", " ", opt_m.group(idx)).strip()
                    for idx, letter in enumerate(["A", "B", "C", "D"], start=1)
                }
            else:
                stem = body
                opts = {}
            questions[qnum] = {
                "q": qnum,
                "material": material,
                "stem": stem,
                "options": opts,
                "images": imgs,
            }
    return questions


def render_markdown(title: str, questions: dict[int, dict[str, Any]]) -> str:
    """Format parsed questions into readable Markdown, deduplicating shared materials."""
    lines: list[str] = [f"# {title}", "", f"> 共收录 **{len(questions)}** 道试题（自动解析自粉笔网页题目结构）。", ""]
    last_material = ""
    for qnum in sorted(questions):
        item = questions[qnum]
        mat = item["material"]
        if mat and mat != last_material:
            lines.extend(["---", "", "### 综合材料", "", mat, ""])
            last_material = mat
        elif not mat:
            last_material = ""

        lines.append(f"**{qnum}.** {item['stem']}")
        if item["images"]:
            img_note = ", ".join(f"`{u.split('/')[-1].split('?')[0]}`" for u in item["images"][:6])
            lines.append(f"  - *附图*：{img_note}")
        for letter in ("A", "B", "C", "D"):
            if letter in item["options"]:
                lines.append(f"  - **{letter}.** {item['options'][letter]}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Parse Fenbi div.ti JSON dumps to Markdown.")
    parser.add_argument("--inputs", nargs="+", required=True, help="Input JSON chunk files in order.")
    parser.add_argument("--title", required=True, help="Document title for the Markdown output.")
    parser.add_argument("--output", required=True, help="Output Markdown path.")
    parser.add_argument("--json-out", help="Optional structured JSON output path.")
    parser.add_argument("--expected", type=int, default=0, help="Expected total question count.")
    args = parser.parse_args()

    all_blocks: list[dict[str, Any]] = []
    for path_str in args.inputs:
        with open(path_str, "r", encoding="utf-8") as f:
            all_blocks.extend(extract_blocks(json.load(f)))

    questions = parse_blocks(all_blocks)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_markdown(args.title, questions), encoding="utf-8")

    if args.json_out:
        json_path = Path(args.json_out)
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(
            json.dumps([questions[k] for k in sorted(questions)], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    expected = args.expected or (max(questions) if questions else 0)
    missing = sorted(set(range(1, expected + 1)) - set(questions.keys()))
    print(f"Parsed {len(questions)} questions -> {out_path}")
    if missing:
        print(f"WARNING: Missing question numbers: {missing}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
