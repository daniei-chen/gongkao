# Fenbi Playwright Patterns & Pitfalls

Battle-tested browser script patterns for `spa.fenbi.com` inside Antigravity's `webview_browser` sandbox.

## 1. Blocked Methods vs. Allowed Locators

The `webview_browser` worker facade rejects arbitrary page-context evaluation and array helper methods:

- **Forbidden (will throw)**: `page.evaluate(...)`, `locator.all()`, `locator.evaluateAll()`, `locator.allAttributeValues()`.
- **Allowed**: `locator.count()`, `locator.nth(i)`, `locator.first()`, `locator.innerText()`, `locator.getAttribute(name)`, `locator.isChecked()`, `locator.click(...)`, `locator.scrollIntoViewIfNeeded()`, `page.locator('body').innerText()`.

## 2. Safe Extraction of `div.ti` Question Blocks

Scrape at most `20` blocks per script step to stay well under the 30s `SCRIPT_ERROR` limit:

```js
await page.bringToFront();
const tis = page.locator('div.ti');
const total = await tis.count();
const START = 0; // advance by 20 per step: 0, 20, 40, ...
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

## 3. Minimal 5-Question Click Template (2–15s per Step)

Why this template:
- Omits redundant `scrollIntoViewIfNeeded()` and `badge.count()` round-trips that pushed 10-question batches over 30s.
- Targets `{ position: { x: 15, y: 15 } }` on `r.locator('..')` (left A/B/C/D radio badge) so clicking a pie/bar-chart option never triggers `div.image-preview-wrapper`.
- Recovers automatically from transient `SUBFRAME_TREE_UNAVAILABLE: cannot locate subframes` or modal popups via `Escape` + `{ force: true }`.

```js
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

## 4. Lazy Hydration Guard on First Open

Fenbi's SPA sometimes renders skeleton placeholders first, then hydrates `Q1–Q3` right as `Batch 1` starts clicking, leaving `Q1–Q3` unchecked (`checkedCount === 2` after Batch 1).
- Always wait ~2s after `page.goto(...)` and verify `radioCount === 4 * totalQuestions` AND `body.innerText()` contains a known keyword from Q1 before running Batch 1.
- Check the `delta` of `Batch 1` (`checkedCount` should be `5`). If `< 5`, re-run the affected range before continuing.

## 5. Reliable Two-Step Submission (`交卷` -> `确认`)

Avoid `getByText` or `getByRole('button', { name: /确定|交卷/ })` — on 130+ question DOMs they either hang (`OP_TIMEOUT`) or miss Fenbi's confirm button label (`确认`).

**Step A — Open Confirmation Modal:**
```js
await page.bringToFront();
await page.locator('div, span, button').filter({ hasText: /^交卷$/ }).first().click();
await page.waitForTimeout(1000);
return { confirmCount: await page.locator('button').filter({ hasText: /^确认$/ }).count() };
```

**Step B — Confirm & Read Scorecard (No Manual Screenshot):**
```js
await page.bringToFront();
await page.locator('button').filter({ hasText: /^确认$/ }).first().click();
await page.waitForTimeout(4000);
return {
  url: page.url(),
  scoreHeader: (await page.locator('body').innerText()).slice(0, 1800)
};
```

> Never call `page.screenshot()` inside `/ti/exam/solution/` — Fenbi's solution view mounts a restricted cross-origin subframe that causes `CAPTURE_FAILED: could not mask restricted cross-origin subframes`. Rely on `body.innerText()` and the harness's automatic HUD capture (`step_*_hud.txt`).
