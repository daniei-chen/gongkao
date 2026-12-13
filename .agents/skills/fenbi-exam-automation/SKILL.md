---
name: fenbi-exam-automation
description: >-
  Full-site automation Skill (v2.0) for Fenbi Question Bank (fenbi.com / spa.fenbi.com):
  navigating Tiku Catalog & past papers, extracting questions/charts/tables without blocked
  DOM APIs, converting JSON/TXT answer keys into timeout-safe 5-question micro-batches,
  auditing zero-deviation clicks prior to submission, recovering frozen tabs via persisted
  state, and extracting official scorecards & wrong-question analyses. Reusable across
  Antigravity, ChatGPT, Claude Code, and Codex browser/Playwright agents.
---

# Fenbi Exam Automation v2.0 (`fenbi.com` / `spa.fenbi.com`)

Production-tested end-to-end automation workflow for Fenbi (`行测` / `申论` / provincial & national civil service mock and past exams). Validated across **4 real exams (520 questions total, up to 100/100 and 99.2/100)**.

## References & Scripts Included

- [Site Map & DOM Reference](./references/site-map-and-dom.md) — Verified URL routes (`guide/catalog`, `guide/realTest`, `/ti/exam/exercise/`, `/ti/exam/solution/`), card locators (`main li`), dual-pane material layout (`app-resizable`), answer-card classes, and solution breakdown trees.
- [Playwright Patterns & Cross-Platform Guide](./references/playwright-patterns.md) — Hydration polling loops, 5-question edge-click templates, frozen-tab recovery, wrong-question extraction, and adaptation notes for **Antigravity**, **ChatGPT**, **Claude Code**, and **Codex**.
- [parse_fenbi_dump.py](./scripts/parse_fenbi_dump.py) — Converts scraped `div.ti` JSON chunks into clean deduplicated Markdown + structured JSON.
- [build_fill_chunks.py](./scripts/build_fill_chunks.py) — Validates answer keys (`.json` dict, `.json` 2D list, or `.txt`) and splits them into 5-question micro-batches grouped into 25-question chunks.
- [audit_clicks.py](./scripts/audit_clicks.py) — Audits browser subagent `transcript.jsonl` + latest `checkedCount` against your master `.json`/`.txt` answer key before clicking `交卷`.

---

## Core Safeguards (Battle-Tested Across 520 Questions)

1. **Wait for Full Hydration (Polling Loop)**: At `domcontentloaded`, Angular may have mounted only 60 radios (Q1–Q15). Poll `radios.count()` every 500ms up to 20s until `radioCount === 4 * totalQuestions`, then wait `2500ms`.
2. **Sandbox-Safe Selectors Only**: Never use `page.evaluate`, `.all()`, `.evaluateAll()`, `.allAttributeValues()`, or HUD `ref=eN` inside `script` (`page.locator('ref=...')` hangs AUIT webviews for 60s). Use `.nth()`, `.count()`, `.innerText()`, `.isChecked()`.
3. **Never Read Split-Span Progress Text**: Fenbi splits `5` and `/125` across child spans; `page.locator('text=/\\d+\\/125/')` hangs 30s (`OP_TIMEOUT`). Track progress solely via `await page.locator('input[type="radio"]:checked').count()`.
4. **5-Question Micro-Batches & Left-Edge Clicks**: Click `r.locator('..').click({ position: { x: 15, y: 15 }, timeout: 5000 })` on at most **5 questions per script** (2–15s) to prevent `div.image-preview-wrapper` popups on chart options and stay safely under 30s timeouts.
5. **Chunked Delegation Against Compaction Drift**: Dispatch **25 questions (5 micro-batches) per message** to a fresh browser subagent; forbid submitting (`交卷`) until `audit_clicks.py` prints `PASS`.
6. **Frozen-Tab Recovery Gate**: If `交卷` hits `SUBFRAME_TREE_UNAVAILABLE` or `EVAL_ISOLATED_TIMEOUT` after 100+ clicks, try `dispatchEvent('click')`; if still stuck, open a fresh browser session on the same `exercise` URL, verify `checkedCount === totalQuestions` (Fenbi auto-saves selections), and submit cleanly.

---

## Standardized 6-Step Workflow

### Step 1: Locate Exam URL (`guide/catalog` → `realTest`)
Either open the user's direct `https://spa.fenbi.com/ti/exam/exercise/{key}?routecs=xingce&examcatid=1000212` link, or start from `https://www.fenbi.com/spa/tiku/guide/catalog`, click `main li` index `1` (`历年试卷` — text sits inside artwork), filter region (e.g. `国考`, `安徽`), and open the target exam tab.

### Step 2: Scrape Question Blocks Safely
Wait for `radioCount === 4 * totalQuestions`, then scrape `div.ti` in `20`-block chunks and capture screenshots (`<= 12` per step) for geometric/graphic reasoning & data charts. Parse locally:

```bash
python .agents/skills/fenbi-exam-automation/scripts/parse_fenbi_dump.py \
  --inputs step_4.json step_6.json \
  --title "2026安徽省考行测（网友回忆版）" \
  --output exam.md --expected 125
```

### Step 3: Solve & Build Safe Fill Chunks
Verify math/geometry/3D-cube/data-analysis questions via Python and validate all `1..N` keys (supports JSON dict `{"1":"D"}`, JSON list `[[1,"D"]]`, or plain text `1D 2D ...`):

```bash
python .agents/skills/fenbi-exam-automation/scripts/build_fill_chunks.py \
  --answers answers.json --batch-size 5 --chunk-size 25 --expected 125
```

### Step 4: Fill in 25-Question Chunks (Never Auto-Submit)
Send one 25-question chunk per message (5 micro-batches of 5 questions each) using the minimal edge-click template in [Playwright Patterns](./references/playwright-patterns.md). Verify `checkedCount` climbs by `+25` per chunk (`25 → 50 → 75 → 100 → 125`).

### Step 5: Zero-Deviation Transcript Audit Before Submit
Before clicking `交卷`, run `audit_clicks.py` against `transcript.jsonl` and the latest `step_*.json`:

```bash
python .agents/skills/fenbi-exam-automation/scripts/audit_clicks.py \
  --transcript path/to/transcript.jsonl \
  --answers answers.json \
  --expected-count 125 \
  --last-step-json path/to/outputs/step_last.json
```

If any early/late batch timed out or dropped clicks, re-verify those specific questions (`Q1–Q5`, etc.) and re-run `audit_clicks.py` until exit code `0` (`PASS`).

### Step 6: Two-Step Submit (`交卷` → `确认`) & Report Extraction
1. Click `/^交卷$/` → wait 1500ms → verify `button` `/^确认$/` count is `1`.
2. Click `/^确认$/` → wait 4500ms for `/ti/exam/solution/...`.
3. **Never call `page.screenshot()` on `/ti/exam/solution/`** (cross-origin subframe causes `CAPTURE_FAILED`). Extract `page.url()`, `body.innerText()`, and any wrong `div.ti` blocks containing `你的答案`. Cross-verify against host HUD evidence before reporting scores.
