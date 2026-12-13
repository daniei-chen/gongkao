# Antigravity / Gemini 适配器（`webview_browser` 受限沙箱实战规范）

> 适用环境：**Antigravity (`webview_browser` 工具)**，或任何禁用 `page.evaluate()` / `.all()`、带 30s 脚本超时与 IPC 隔离预算的受限浏览器沙箱。在 4 套真题（总计 520 题）实测中实现 100% 零漂移填涂与最高 100/100 战绩。
>
> 底层页面路由与 DOM 构造请先参阅共享文档：[全站路由与真实 DOM 图谱](../site-map-and-dom.md)。

---

## 1. 沙箱禁用 API 与允许清单

在 `webview_browser` 的 `script` 参数内：
- **严禁调用（直接报错或挂起）**：
  - `page.evaluate(...)`、`locator.all()`、`locator.evaluateAll()`、`locator.allAttributeValues()`
  - **严禁把 HUD 引用 `ref=eN` 传入 `script`**：如 `page.locator('ref=e5')` 会导致 AUIT Webview IPC 工作线程卡死（`timed out after 1m0s waiting for AUIT webview`）。脚本内一律使用标准 CSS / 文本过滤定位器。
  - **严禁匹配跨节点进度文本**：`page.locator('text=/\\d+\\/125/')` 或无保护的 `text=答题卡` 会触发 30s `OP_TIMEOUT`，一律改用 `await page.locator('input[type="radio"]:checked').count()`。
- **安全高速 API**：`locator.count()`、`locator.nth(i)`、`locator.first()`、`locator.innerText()`、`locator.getAttribute(name)`、`locator.isChecked()`、`locator.click(...)`、`locator.dispatchEvent('click')`、`page.locator('body').innerText()`。

---

## 2. 首次开卷：500ms 轮询水合守卫

`domcontentloaded` 时 Angular 往往仅挂载首批模块（如前 15 题 = 60 个单选框），必须轮询至全部 `4 × TOTAL_Q` 个单选框挂载完毕：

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
await page.waitForTimeout(2500); // 等待前几题 Angular 绑定稳定
const q1 = (await page.locator('div.ti').nth(0).innerText()).slice(0, 80);
return { url: page.url(), radioCount, q1 };
```

---

## 3. 分块安全抓题（每步 ≤ 20 个 `div.ti`）

将单次抓题控制在 20 块以内（约 3–10 秒），远低于 30 秒 `SCRIPT_ERROR` 上限；`page.screenshot()` 每次脚本调用不超过 12 张（沙箱硬上限约 16 张）：

```js
await page.bringToFront();
const tis = page.locator('div.ti');
const total = await tis.count();
const START = 0; // 按 20 递增：0, 20, 40, ...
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

---

## 4. 5 题微批次极简左侧点击模板（2–15 秒/步）

之所以能在国考执法 130/130 与安徽 125/125 中做到 100% 零漂移：
- 去掉慢速的 `scrollIntoViewIfNeeded()` 与 `答题卡` 文本检索；
- 对 `r.locator('..')` 使用 `{ position: { x: 15, y: 15 } }` 精准点击左侧圆圈，避开图推/资料题右侧 `div.image-preview-wrapper` 放大弹窗；
- 异常时自动 `Escape` + `{ force: true }` 重试；
- 分段派发：每轮子代理消息仅派发 **25 题（5 个微批次）**，防止轻量模型长上下文压缩幻觉；且在子代理简报中明令禁止自行点 `交卷`。

```js
const batch = [[1,'D'], [2,'D'], [3,'C'], [4,'B'], [5,'A']]; // 每次严格 ≤ 5 题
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

生成切分指令与交卷前零偏差审计命令：

```powershell
python -X utf8 .agents/skills/fenbi-practice/scripts/build_fill_chunks.py `
  --answers answers.json --batch-size 5 --chunk-size 25 --expected 125

python -X utf8 .agents/skills/fenbi-practice/scripts/audit_clicks.py `
  --transcript path/to/transcript.jsonl --answers answers.json `
  --expected-count 125 --last-step-json path/to/outputs/step_last.json
```

---

## 5. 两步精准交卷与百题卡死“服务端持久化门禁兜底”

### 第一步：打开确认弹窗
```js
const btn = page.locator('div, span, button').filter({ hasText: /^交卷$/ }).first();
await btn.click({ timeout: 5000 });
await page.waitForTimeout(1500);
return { confirmCount: await page.locator('button').filter({ hasText: /^确认$/ }).count() };
```

### 第二步：点击 `确认` 并读取文本成绩单（禁止调用 `page.screenshot()`）
```js
await page.locator('button').filter({ hasText: /^确认$/ }).first().click({ timeout: 5000 });
await page.waitForTimeout(4500);
const txt = await page.locator('body').innerText();
return { url: page.url(), textLen: txt.length, scoreReport: txt.slice(0, 4500) };
```

### 标签页冻结恢复协议
100+ 次交互后，重型 Angular DOM 偶发 `SUBFRAME_TREE_UNAVAILABLE` 或 `EVAL_ISOLATED_TIMEOUT`：
1. 先尝试 `await btn.dispatchEvent('click')` 绕过指针命中测试；
2. 若仍无响应：**利用粉笔服务端实时保存特性**，另开全新干净的 `browser` 子代理打开同一 `exercise` URL，执行第 2 节的轮询守卫；
3. **强制门禁**：仅当确认 `radioCount === 4 * TOTAL_Q && checkedCount === TOTAL_Q` 时才允许点击 `交卷` → `确认`，否则停止并补填缺失题号。

---

## 6. 交卷后错题提取与大厅→套卷导航脚本

### `/ti/exam/solution/` 错题提取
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

### 题库大厅 → 历年试卷定位（`main li` 背景图卡规则）
```js
await page.goto('https://www.fenbi.com/spa/tiku/guide/catalog', { waitUntil: 'domcontentloaded' });
await page.waitForTimeout(2500);
// 卡片文字在背景图内，按 <main> 下第 2 个 li 定位“历年试卷”
await page.locator('main li').nth(1).click();
await page.waitForTimeout(2500);
await page.locator('li, span, a, div').filter({ hasText: /^国考$/ }).first().click();
await page.waitForTimeout(2000);
return { url: page.url(), listText: (await page.locator('body').innerText()).slice(0, 2000) };
```
