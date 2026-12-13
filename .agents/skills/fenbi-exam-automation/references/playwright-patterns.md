# Fenbi Playwright Patterns, Recovery Protocols & Cross-Platform Guide

Battle-tested browser automation patterns for `spa.fenbi.com` / `fenbi.com`, validated across 4 full-length exams (520 questions total).

---

## 1. Restricted Sandbox Rules (`webview_browser`) vs. Standard Playwright

In sandboxed agent runners (such as Antigravity's `webview_browser`):
- **Forbidden inside `script` (throws or hangs)**:
  - `page.evaluate(...)`, `locator.all()`, `locator.evaluateAll()`, `locator.allAttributeValues()`
  - **CRITICAL**: Never pass HUD refs like `page.locator('ref=e5')` inside a `script` string — invalid ref syntax can wedge the webview IPC worker (`timed out after 1m0s waiting for AUIT webview`). Always use standard CSS / text filter locators.
  - **CRITICAL**: Never rely on `page.locator('text=/\\d+\\/125/')` or un-timeouted `text=答题卡` innerText reads — Fenbi splits the answered count and `/total` across child elements, causing 30s `OP_TIMEOUT`.
- **Safe & fast**: `locator.count()`, `locator.nth(i)`, `locator.first()`, `locator.innerText()`, `locator.getAttribute(name)`, `locator.isChecked()`, `locator.click(...)`, `locator.dispatchEvent('click')`, `page.locator('body').innerText()`.

---

## 2. Polling Guard for Lazy Hydration on First Open

At `domcontentloaded`, Angular often renders only the first module (e.g., 60 radios for Q1–Q15 instead of all 500–540). Poll before scraping or clicking:

```js
await page.goto(examUrl, { waitUntil: 'domcontentloaded' });
const radios = page.locator('input[type="radio"]');
let radioCount = await radios.count();
for (let i = 0; i < 40 && radioCount < 4 * TOTAL_Q; i++) {
  await page.waitForTimeout(500);
  radioCount = await radios.count();
}
if (radioCount < 4 * TOTAL_Q) {
  return { error: 'Incomplete hydration', radioCount, url: page.url() };
}
await page.waitForTimeout(2500); // settle Q1-Q3 Angular bindings
const q1 = (await page.locator('div.ti').nth(0).innerText()).slice(0, 80);
return { url: page.url(), radioCount, q1 };
```

---

## 3. Safe Extraction of `div.ti` Question Blocks

Scrape at most `20` `div.ti` blocks per step (~3–10s), well below the 30s `SCRIPT_ERROR` cap:

```js
await page.bringToFront();
const tis = page.locator('div.ti');
const total = await tis.count();
const START = 0; // advance by 20: 0, 20, 40, ...
const END = Math.min(START + 20, total);
const data = [];

for (let i = START; i < END; i++) {
  const ti = tis.nth(i);
  const txt = await ti.innerText();
  const imgs = ti.locator('img');
  const imgCount = await imgs.count();
  const imgSrcs = [];
  for (let j = 0; j < imgCount; j++) {
    const src = await imgs.nth(j).getAttribute('src');
    if (src) imgSrcs.push(src);
  }
  data.push({ i, imgSrcs, txt });
}
return { START, END, total, url: page.url(), data };
```

> **Screenshot budget note**: Browser sandboxes often limit `page.screenshot()` calls to `<= 16` per script. Split figure/chart screenshots across steps of `<= 12` shots each.

---

## 4. Minimal 5-Question Click Template (2–15s per Step)

Why this exact template achieves 100% zero-deviation clicks:
- Omits slow `scrollIntoViewIfNeeded()` and DOM `答题卡` text queries.
- Targets `{ position: { x: 15, y: 15 } }` on `r.locator('..')` (the left A/B/C/D radio badge), preventing chart/formula `<img>` options from popping `div.image-preview-wrapper`.
- Recovers automatically via `Escape` + `{ force: true }`.
- Uses `input[type="radio"]:checked` `.count()` (~50ms) instead of `text=...` locators.

```js
const batch = [[1,'D'], [2,'D'], [3,'C'], [4,'B'], [5,'A']]; // 5 items max
const radios = page.locator('input[type="radio"]');
const map = { A: 0, B: 1, C: 2, D: 3 };
for (const [q, ans] of batch) {
  const r = radios.nth((q - 1) * 4 + map[ans]);
  if (await r.isChecked()) continue;
  const p = r.locator('..');
  try {
    await p.click({ position: { x: 15, y: 15 }, timeout: 5000 });
  } catch (e) {
    await page.keyboard.press('Escape').catch(() => {});
    await page.waitForTimeout(200);
    await p.click({ position: { x: 15, y: 15 }, force: true, timeout: 5000 });
  }
}
return { checkedCount: await page.locator('input[type="radio"]:checked').count() };
```

---

## 5. Two-Step Submit & Frozen-Tab Recovery Protocol

Avoid `getByText` or `getByRole('button', { name: /确定|交卷/ })` — on 125–135 question DOMs they either hang (`OP_TIMEOUT`) or miss Fenbi's exact button text (`确认`).

**Step A — Open Confirmation Modal:**
```js
const btn = page.locator('div, span, button').filter({ hasText: /^交卷$/ }).first();
await btn.click({ timeout: 5000 });
await page.waitForTimeout(1500);
return { confirmCount: await page.locator('button').filter({ hasText: /^确认$/ }).count() };
```

**Step B — Confirm & Read Scorecard (NO `page.screenshot()`):**
```js
await page.locator('button').filter({ hasText: /^确认$/ }).first().click({ timeout: 5000 });
await page.waitForTimeout(4500);
const txt = await page.locator('body').innerText();
return { url: page.url(), textLen: txt.length, scoreReport: txt.slice(0, 4500) };
```

### Recovery if Original Tab Freezes After 100+ Questions
After ~90–100 interactions on heavy Angular DOMs, the top banner click can occasionally stall with `SUBFRAME_TREE_UNAVAILABLE` or `EVAL_ISOLATED_TIMEOUT`.
1. First try DOM `await btn.dispatchEvent('click')` (skips pointer hit-testing).
2. If still stuck, exploit **Fenbi server-side answer persistence**:
   - Open a **brand-new clean browser subagent / context**, navigate to the exact same `exercise` URL, and run the **Section 2 polling guard**.
   - **Mandatory Gate**: Submit **ONLY IF** `radioCount === 4 * TOTAL_Q && checkedCount === TOTAL_Q` (`125/125`, `130/130`, etc.). Never submit if any answer was not persisted.

---

## 6. Post-Submit Wrong-Question & Catalog Discovery Scripts

### Extract All Wrong Questions & Explanations from `/ti/exam/solution/`
Instead of calling `getByText` (which can `OP_TIMEOUT` on huge DOMs), loop over `div.ti` indices or slice `你的答案`:

```js
const tis = page.locator('div.ti');
const cnt = await tis.count();
const wrongs = [];
for (let i = 0; i < cnt; i++) {
  const t = await tis.nth(i).innerText();
  if (t.includes('你的答案') || t.includes('回答错误')) {
    wrongs.push({ i, snippet: t.slice(0, 1500) });
  }
}
return { totalBlocks: cnt, wrongCount: wrongs.length, wrongs };
```

### Navigate Tiku Catalog → Past Papers (`国考` / Provinces)
```js
await page.goto('https://www.fenbi.com/spa/tiku/guide/catalog', { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(2500);
// Card text is inside background images; click 2nd listitem in <main> (历年试卷)
await page.locator('main li').nth(1).click();
await page.waitForTimeout(2500);
// Click region filter (e.g. '国考' or '安徽') and read visible paper rows
await page.locator('li, span, a, div').filter({ hasText: /^国考$/ }).first().click();
await page.waitForTimeout(2000);
return { url: page.url(), listText: (await page.locator('body').innerText()).slice(0, 2000) };
```

---

## 7. Cross-Platform Agent Compatibility Matrix

| Agent / Runtime | Navigation & Auth | Extraction & Click Loops | Audit & Batch Helpers |
| --- | --- | --- | --- |
| **Antigravity (`webview_browser`)** | Inherits desktop user login session automatically | **Strict Sandbox**: NO `page.evaluate`, `.all()`, or `ref=` inside `script`; use `nth()` + 5-item batches | `scripts/*.py` run locally in PowerShell/Bash |
| **ChatGPT (Operator / Browser / Playwright MCP)** | Log in manually on `fenbi.com` once in browser pane | Can reuse exact CSS selectors (`div.ti`, `input[type="radio"]`, `/^交卷$/`, `/^确认$/`) or fast `page.evaluate` batching if unrestricted | Copy `scripts/build_fill_chunks.py` & `scripts/parse_fenbi_dump.py` locally |
| **Claude Code / Codex (Playwright MCP / CLI)** | Launch persistent Chrome profile (`launchPersistentContext`) with saved Fenbi cookies | Supports both full Playwright APIs and the safe 5-item edge-click template (`{ position: { x: 15, y: 15 } }`) | Run `scripts/audit_clicks.py` or build JSON answers directly |
