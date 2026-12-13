# Fenbi Question Bank Site Map & Real DOM Reference (`fenbi.com` / `spa.fenbi.com`)

> Ground-truth architecture, URL routes, UI controls, and Angular DOM selectors directly observed across live sessions on Fenbi Web (`www.fenbi.com/spa/tiku/...` and `spa.fenbi.com/ti/...`).

---

## 1. URL Routing & Navigation Map

| Page / Section | Observed URL Pattern | Notes & Key Query Params |
| --- | --- | --- |
| **Tiku Catalog (题库大厅)** | `https://www.fenbi.com/spa/tiku/guide/catalog` (or `https://www.fenbi.com/spa/tiku` redirect) | Entry dashboard for exam category (`公考笔试 · 安徽·A类`), subject tabs (`行测` / `申论`), mock contests, special practice, and personal stats. |
| **Past Papers List (历年试卷)** | `https://www.fenbi.com/spa/tiku/guide/realTest/xingce/xingce` | Filterable by `推荐`, `国考`, `国考模拟题`, `省考模拟题`, provinces (`安徽` ... `重庆`), `深圳市考`, `广州市考`, `政法干警`, `选调`. |
| **Practice History (练习历史)** | `https://www.fenbi.com/spa/tiku/report/profile/xingce/xingce/history` | Full history list distinguishing submitted scored reports from in-progress `继续做题` sessions. |
| **Exam Exercise Page (做题作答页)** | `https://spa.fenbi.com/ti/exam/exercise/{key}?routecs=xingce&examcatid=1000212` | `{key}` identifies the paper session (e.g. `1_1_4312bhr`, `1_1_4319q6h`); `routecs=xingce` = subject route; `examcatid=1000212` = exam category ID. |
| **Solution & Scorecard Page (交卷报告与解析页)** | `https://spa.fenbi.com/ti/exam/solution/{key}?routecs=xingce&examcatid=1000212` | Same `{key}` and query params after replacing `/exercise/` with `/solution/`. |
| **Backend Exercise API (Observed)** | `https://tiku.fenbi.com/combine/exercise/getExercise?format=html&key={key}&routecs=xingce&kav=...&av=...&hav=...&app=web&apcid=0&deviceId=&gav=2` | Underlying JSON/HTML data endpoint fetched by the Angular SPA. |
| **Search / CMS Entry (Observed)** | `https://spa.fenbi.com/cube-module-cms/` | Linked in the sub-navigation alongside `textbox "输入试题关键字"` (`试题`). |

---

## 2. Tiku Catalog Dashboard (`guide/catalog`) Layout

1. **Global Top Bar**:
   - Links: `首页` (`fenbi.com/page/home?original=tiku`), `课程` (`.../spa/pwa/tourist/gwy`), `题库` (`.../spa/tiku/guide/redirect`), `关于粉笔`, `下载客户端`, `投资者关系`, plus `用户头像` (login indicator).
2. **Exam Category & Subject Bar**:
   - Exam & region selector dropdown (e.g. `公考笔试 · 安徽·A类`).
   - Subject tabs (`行测` / `申论`).
   - Keyword search box (`试题` + `textbox "输入试题关键字"`).
3. **Top 3 Feature Cards Inside `<main>` (`main li`)**:
   - **CRITICAL DOM GOTCHA**: The card labels (`快速练习`, `历年试卷`, `智能组卷`) are rendered inside **background artwork/images**, NOT as visible DOM text! Calling `getByText('历年试卷')` fails with `locator matched no elements`.
   - Reliable index locators inside `<main>`:
     - `page.locator('main li').nth(0)` → **快速练习**
     - `page.locator('main li').nth(1)` → **历年试卷** (opens `realTest/xingce/xingce`)
     - `page.locator('main li').nth(2)` → **智能组卷**
4. **Mock Contest & Special Practice (Left Column)**:
   - Live contest banner (`19:30开考` / `进入考场` / `排名规则`) & `模考大赛` (`开始考试`).
   - `专项练习` section (`自定义刷题` toggle in top-right) with expandable module tree: `政治理论`, `常识判断`, `数量关系`, `言语理解与表达`, `判断推理`, `资料分析`.
5. **Practice History & Personal Stats (Right Sidebar)**:
   - `练习历史` (`全部 >`) list items showing paper/practice title, tag (`试卷` vs `练习`), difficulty (`难度4.4`), date, and status pill (`已完成` vs `继续做题`).
   - Personal metrics list: `预测分` (e.g. `74.4 /100`), `错题` (count), `笔记` (count), `收藏` (count).

---

## 3. Past Papers List (`guide/realTest/xingce/xingce`)

- **Breadcrumb**: `< 公考笔试 · 行测` (click to return to catalog).
- **Region / Type Filter Cloud**:
  - Row 1: `推荐`, `国考`, `国考模拟题`, `省考模拟题`, `安徽`, `北京`, `福建`, `甘肃`, `广东`, `广西`, `贵州`, `海南`, `河北`, `河南`, `黑龙江`, `湖北`, `湖南`
  - Row 2: `吉林`, `江苏`, `江西`, `辽宁`, `内蒙古`, `宁夏`, `青海`, `山东`, `山西`, `陕西`, `上海`, `四川`, `天津`, `西藏`, `新疆`, `云南`, `浙江`, `重庆`
  - Row 3: `深圳市考`, `广州市考`, `政法干警`, `选调`
- **Paper Counter & Rows**: Shows `共39套` / `共20套`, paper title, `难度X.X`, and right-side status pill (`完成2次`, `未完成`, or blank).
- **Tab Opening Behavior**: Clicking a paper row may navigate in-tab OR open a new popup tab (`page.waitForEvent('popup')` / `context.pages()` scan for `/ti/exam/exercise/`).

---

## 4. Exercise Page (`/ti/exam/exercise/{key}`) DOM Anatomy

1. **Angular Component Tree**:
   - Root `app-exercise` → `app-tis` → **`div.ti`** (one block per single question, OR one block per 5-question grouped material).
   - Therefore: 125-question exam = **109 `div.ti` blocks** (`105` single + `4` materials); 130-question exam = **110 `div.ti` blocks** (`106` single + `4` materials).
   - **Grouped Material Split-Pane (`资料分析` / Composite Qs)**: Uses `<a name="anchor-ti-...">` + `app-resizable` → `div.resizable-container` → `div.nz-resizable.left` (scrollable passage/charts/tables) + `nz-resize-handle` + right-side question switcher tabs (`111题`, `112题`, ...).
2. **Top Fixed Banner (`banner`)**:
   - Left: Back arrow, timer (`00:01` + pause icon), paper title (`h1`/text).
   - Right: `设置` (settings), `下载` (download), `交卷` (submit button).
3. **Question Block Controls**:
   - Header: `{N}. 单选题` + top-right icon buttons (favorite/star, mark/flag, report error).
   - Options: 4 list items containing `input[type="radio"]`. Total radio count strictly equals `4 * totalQuestions` (`500` for 125 Qs, `520` for 130 Qs, `540` for 135 Qs).
   - **Image-Option Preview Trap**: Options containing charts/formulas wrap `<img>` inside `div.image-preview-wrapper`. Clicking option center opens a fullscreen image overlay blocking further clicks; click `{ position: { x: 15, y: 15 } }` on `r.locator('..')` to target only the left A/B/C/D circle.
4. **Floating Bottom Answer Card (`答题卡`)**:
   - Displayed at bottom-left (`答题卡 0/125`).
   - **DOM Gotcha**: The answered count (`0`) and `/125` live in **separate child spans**, so `page.locator('text=/\\d+\\/125/')` fails to match and hangs 30s (`OP_TIMEOUT`)! Always measure progress via `page.locator('input[type="radio"]:checked').count()`.
   - Expanding `答题卡` renders question-number buttons `1..N` (clickable jump anchors; blue = answered).
5. **Submit Confirmation Modal**:
   - Clicking `交卷` opens modal `确认交卷？` containing two `<button>` controls: **`取消`** and **`确认`** (note: Fenbi uses `确认`, **not** `确定` or `确认交卷`).

---

## 5. Solution & Scorecard Page (`/ti/exam/solution/{key}`) DOM Anatomy

1. **Top Summary & Analytics**:
   - `得分数据`: `难度X.X`, `我的得分` (`XX/100`), `总用时`, `最高分`, `平均分`, `已击败考生` (`XX%`), `试卷点评`.
   - `得分分布图`: Score curve chart.
   - `考试情况`: Overall summary (`共计 X题 / 答对 X题 / 答错 X题 / 未答 X题 / 用时`) followed by a multi-level collapsible **Knowledge Point Tree** (`一级模块` → `二级题型` → `三级/四级考点`), each node showing `总题数`, `答对`, `正确率`, and `用时`.
2. **Answer Card & Per-Question Anatomy**:
   - Answer card `<button>` elements distinguish status by class: correct questions carry **`answer-btn correct`**; wrong questions omit `correct` (and carry wrong/error styling).
   - Disabled `input[type="radio"]` (`[disabled]`) preserve user selections.
   - Metadata row below options: `{X} 正确答案`, `{Y%} 全站正确率`, `{Z秒} 答题用时`, `{W} 易错项`; **incorrect questions additionally show `{U} 你的答案`**.
   - Analysis footer: `解析视频`, `解析` (step-by-step official solution), `题目讨论` (`我也说两句...`), `考点` tag(s), `来源` (e.g. `2026年湖北省公务员录用考试《行测》题...` for multi-province joint exam reuse), and `笔记` (`textbox "添加笔记"`).
3. **Subframe Restriction**:
   - `/ti/exam/solution/` mounts a restricted cross-origin subframe. Calling `page.screenshot()` manually can fail with `CAPTURE_FAILED: could not mask restricted cross-origin subframes`. Prefer reading `body.innerText()` / `div.ti.nth(i)` and relying on host HUD captures.
