---
name: fenbi-exam-automation
description: >-
  Automate Fenbi (spa.fenbi.com / fenbi.com) online exam extraction, batch filling,
  zero-deviation click auditing, and submission via Antigravity webview browser subagents.
  Use when extracting Fenbi questions/charts without blocked DOM APIs, converting answers
  into timeout-safe micro-batches, auditing browser click logs prior to submission, or
  submitting full 130/135-question exams reliably.
---

# Fenbi Exam Automation (`spa.fenbi.com`)

Reliable end-to-end workflow for extracting, solving, filling, auditing, and submitting full-length Fenbi practice papers (`行测` / `申论` / mock exams) using Antigravity's built-in `browser` subagent without triggering sandbox errors, 30s script timeouts, modal occlusion, or LLM context-compaction hallucinations.

## When to Use

- The user shares a `https://spa.fenbi.com/ti/exam/exercise/...` link and wants the exam scraped, solved, filled, and submitted (`交卷`).
- Previous `browser` subagent attempts hit `page.evaluate is not a function`, `30000ms` timeouts, `div.image-preview-wrapper` occlusion on chart options, or wrong-letter drift across 100+ questions.

## Core Safeguards (Learned from Real Runs)

1. **Webview Sandbox Limits**: Never use `page.evaluate`, `.all()`, `.evaluateAll()`, or `.allAttributeValues()`. Use standard Playwright locators (`nth()`, `count()`, `innerText()`, `getAttribute()`, `isChecked()`). See [Playwright Patterns](./references/playwright-patterns.md).
2. **5-Question Micro-Batches**: Keep every browser `script` call to **5 questions max** (~2–15s). Clicking 10+ items with scroll/retry calls hits the 30s `SCRIPT_ERROR` limit.
3. **Chunked Delegation Against Compaction Drift**: Never send 100+ answers to a lightweight browser subagent (e.g., `flash_lite`) in one turn; long-session checkpoints drop middle batches and cause invented option letters. Send **25–30 questions per message** (`5–6` micro-batches) to a clean browser subagent, and forbid it from clicking `交卷` until audited.
4. **Edge-Click on Image Options**: Click `r.locator('..').click({ position: { x: 15, y: 15 }, timeout: 5000 })` on the left A/B/C/D badge instead of the center of the option row, preventing chart `<img>` clicks from opening `div.image-preview-wrapper`.
5. **Pre-Submit Transcript Audit**: Before clicking `交卷`, run [audit_clicks.py](./scripts/audit_clicks.py) against the subagent's `transcript.jsonl` and latest `checkedCount` to guarantee 100% zero-deviation clicks and catch missed questions (e.g., lazy-hydrated Q1–Q3 or final-batch drops).

## Workflow

### Step 1: Open Exam & Verify Lazy Hydration

In the browser subagent, navigate to the exercise URL, wait 2s if needed, and verify:
- `url` has not redirected to login or 404.
- `await page.locator('input[type="radio"]').count()` equals `4 * totalQuestions` (e.g., `520` for 130 questions, `540` for 135).
- Sample keywords from start/middle/end questions appear in `body.innerText()`.

### Step 2: Scrape Question Blocks Safely

Extract `div.ti` blocks in chunks of `20` blocks per script (to avoid timeout and output truncation), capturing `txt`, `imgSrcs`, and `tblData` via standard locator loops. Save or parse the JSON chunk files locally with [parse_fenbi_dump.py](./scripts/parse_fenbi_dump.py):

```bash
python .agents/skills/fenbi-exam-automation/scripts/parse_fenbi_dump.py \
  --inputs chunk1.json chunk2.json \
  --title "2027国考行测（行政执法卷）" \
  --output exam.md
```

For graphic reasoning and data analysis charts where DOM `<img>` resolution or formula rendering requires visual inspection, capture targeted screenshots of those specific `div.ti` blocks (`scrollIntoViewIfNeeded()` + `page.screenshot()`).

### Step 3: Solve & Build Safe Micro-Batches

Verify all answers (reusing matched identical stems/options/image hashes where applicable, and using Python for quantitative/data-analysis questions). Format the full `1..N` answer key into timeout-safe 5-question micro-batches and 25–30-question subagent chunks using [build_fill_chunks.py](./scripts/build_fill_chunks.py):

```bash
python .agents/skills/fenbi-exam-automation/scripts/build_fill_chunks.py \
  --answers answers.txt \
  --batch-size 5 \
  --chunk-size 25
```

### Step 4: Fill in Short Chunks (Never Auto-Submit)

Send one chunk (25–30 questions) per `send_message` turn to a clean `browser` subagent using the minimal 5-question click template in [Playwright Patterns](./references/playwright-patterns.md). After each callback, verify `checkedCount` increased by the expected count before sending the next chunk.

### Step 5: Audit Every Click Before Submission

Once the subagent reports `checkedCount == totalQuestions` (or before clicking `交卷`), run [audit_clicks.py](./scripts/audit_clicks.py) on the subagent's `transcript.jsonl`:

```bash
python .agents/skills/fenbi-exam-automation/scripts/audit_clicks.py \
  --transcript path/to/subagent/transcript.jsonl \
  --answers answers.txt \
  --expected-count 130 \
  --last-step-json path/to/outputs/step_last.json
```

If any question is missing (`delta < batch_size`) or mismatched, send a targeted fix batch and re-verify `checkedCount === totalQuestions` before proceeding.

### Step 6: Two-Step Submit & Score Extraction

1. Click `交卷`: `await page.locator('div, span, button').filter({ hasText: /^交卷$/ }).first().click();`
2. Click modal `确认`: `await page.locator('button').filter({ hasText: /^确认$/ }).first().click();` (Fenbi's confirm button text is `确认`, **not** `确定` or `确认交卷`).
3. Wait 4000ms for `/ti/exam/solution/...`. **Do NOT call `page.screenshot()` on `/solution/`** (Fenbi's cross-origin subframe causes `CAPTURE_FAILED`). Read `{ url: page.url(), scoreHeader: (await page.locator('body').innerText()).slice(0, 1800) }` instead and cross-check against `step_*_hud.txt` and `BROWSER_HOST_FACTS`.
