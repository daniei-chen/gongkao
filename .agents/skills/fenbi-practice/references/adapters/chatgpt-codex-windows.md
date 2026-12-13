# ChatGPT / Codex / Claude Code 适配器（内置浏览器直连 + Playwright MCP + 可选 Windows 前台）

> 适用环境：**ChatGPT / Codex 内置浏览器**、**Claude Code / Codex Playwright MCP（支持持久上下文）**，以及在用户明确允许时启用的 **Windows UIA 前台适配器（`--allow-desktop`）**。
>
> 底层页面路由、Angular 骨架与通用 DOM 陷阱请同时参阅共享文档：[全站路由与真实 DOM 图谱](../site-map-and-dom.md)。

---

## 1. 默认直连当前浏览器会话（及 Playwright MCP）

默认使用宿主的内置浏览器接口（或完整 Playwright / MCP 会话）。按宿主文档连接当前会话，列出标签页并复用目标页；在持久化 Chrome 上下文中可复用已登录态（如 `launchPersistentContext`）直接打开粉笔。在标签页内读取页面文本、答题卡和题图，使用页面元素定位操作。若接口不可用，保留页面原状，说明影响并继续核对现有材料。**不要在未经用户明确允许时自动改用桌面鼠标/键盘操作**。

核对[练习历史](https://www.fenbi.com/spa/tiku/report/profile/xingce/xingce/history)时，先定位有得分的目标行，再从同一行打开报告。核实报告标题和分数一致，逐项记录答对、答错、未答和用时，检查三项题数之和。按答题卡错题标记（非 `answer-btn correct`）和题目解析里的“你的答案”“正确答案”复核错题。保留各场次的证据，发布时去掉个人链接和账号信息。

### 选页面与切题型

1. 查看当前标签页，确认是用户指定的练习。新选题从[粉笔题库目录](https://www.fenbi.com/spa/tiku/guide/catalog)进入，确认科目为行测。若已经在练习页，先确认标题、题数、已有进度和用户指定的操作。
2. 专项训练按界面从模块进入细分题型，例如“言语理解与表达 → 逻辑填空”或“判断推理 → 图形推理”。套卷按地区、年份和卷别定位，例如“安徽 → 2026”或“国考 → 行政执法卷”。每次只选一层，检查高亮项和新列表后再继续。重名时用上级模块、所在行或相邻标题限定。
3. 切换前保留上一份练习的答案和未完成状态。进入新题组后核对标题和第一题，为新卷生成独立文件。已有作答时优先查看“继续练习”，留意重做会清除进度的提示。
4. 有完整 Playwright / MCP 工具时，直接复用共享选择器（`div.ti`、`input[type="radio"]`、`{ position: { x: 15, y: 15 } }` 避开 `div.image-preview-wrapper`、`/^\交卷$/` → `/^确认$/`），或按可见范围滚动并以原题号去重。宿主只支持截图时按题号整理短段，缩小范围到题干和选项。

---

## 2. Windows 内置浏览器前台适配器（需显式 `--allow-desktop`）

此模式需**用户明确同意使用桌面**。`select` 和 `fill` 会操作系统鼠标，`audit` 可能滚动前台页面，这三条命令必须显式传入 `--allow-desktop`。用户限定直连或要求不动鼠标时，跳过 Windows 适配器。以下命令从 `.agents/skills/fenbi-practice` 目录执行，使用 Python 3.10 或更高版本。安装可选依赖后需保持内置浏览器在前台。

```powershell
python -m pip install -r scripts/requirements-windows.txt
python -X utf8 scripts/windows_fenbi.py inspect
```

`inspect` 在目录列出已识别的可见标签，在练习页报告标题、总数和已答数。确认需要切换时，逐次运行相应命令。以下为两级切换示例，具体以每次检查的可见标签为准：

```powershell
python -X utf8 scripts/windows_fenbi.py select 判断推理 --allow-desktop
python -X utf8 scripts/windows_fenbi.py inspect
python -X utf8 scripts/windows_fenbi.py select 图形推理 --allow-desktop
```

只会点击限定列表中唯一可见的同名标签。页面用其他名称、控件不显示为文本或存在多个入口时，按实际界面和上级分组选择。打开目标练习后取题：

```powershell
python -X utf8 scripts/windows_fenbi.py inspect
python -X utf8 scripts/windows_fenbi.py extract --out paper.json
```

取题时检查前台进程、粉笔域名和路径、文档唯一性、题号顺序和答题卡总数。练习标识由路径和题目文本的摘要组成。保留 `paper.json` 原样，修订、图表、答案和推导另存。脚本只提取辅助功能暴露的文字，`review` 为疑似缺图题号，仍要对照原卷查漏。若顶层文档结构或题号控件变化，使用宿主浏览器或下方的离线方式。

---

## 3. 离线输入与旧卷答案复用（`plans.py`）

离线脚本仅使用 Python 标准库。整卷文本可用按行排列的 `1.`、`单选题`、题干、`A`、选项文字、`B` 等，或提供多段 JSON，每段为带 `txt` 字段的题块数组。图表题把 `imgSrcs`、`tblData` 或 `has_images` 放在对应题块，每块只放相关题目。`材料` 开头的共享段与适用题目放在同一块，跨块时须有明确的题号列表。检查材料只出现一次且未混入上一题 D 项。指定实测 `--expected` 才能识别尾部截断。

下面是一份可以直接跑通的两题小样。把这一行保存为 UTF-8 的 `demo.json`：

```json
[{"txt":"1. 单选题\n40 的 25% 是多少？\nA. 5\nB. 10\nC. 15\nD. 20"},{"txt":"2. 单选题\n从 10 增长到 12，增长率是多少？\nA. 2%\nB. 10%\nC. 12%\nD. 20%"}]
```

```powershell
python -X utf8 scripts/parse_fenbi_dump.py --inputs demo.json --title 两题自测 --id demo-01 --expected 2 --output demo.md --json-out demo-paper.json
python -X utf8 scripts/plans.py demo-paper.json --answers BD --out demo-plan.json
python -X utf8 scripts/build_fill_chunks.py demo-paper.json demo-plan.json --batch-size 1
```

第一题 `40 × 0.25 = 10`，第二题 `(12 − 10) ÷ 10 = 20%`。实际使用时把答案另存为 `answers.json`，格式如 `{"1":"B","2":"D"}`。未确定的题号可以暂时省略，不能填 `?`。已从 Windows 提取 `paper.json` 时直接运行下列命令，无须再解析：

```powershell
python -X utf8 scripts/plans.py paper.json --answers-file answers.json --out plan.json
python -X utf8 scripts/build_fill_chunks.py paper.json plan.json --batch-size 5
```

要复用已复核的旧卷答案，可按下例生成候选计划。`reused` 需要人工复查，`conflicts` 为旧卷相互矛盾的题号，`missing` 为所有待答题。显式给出的答案优先。用新文件名保留各版本：

```powershell
python -X utf8 scripts/plans.py paper.json --answers-file answers.json --reuse old-paper.json old-plan.json --out candidate.json
```

脚本只按完整题干、共享材料、四个互异的选项文本匹配，允许字母顺序变化，排除已标记的图片、表格和 `skip_reuse` 题。时政法规、图表缺失或题意发生变化时另行重做。分批和审计要求计划完整，重复键、非法字母、越界题号和错误的试卷标识会报错。

---

## 4. 实际填答与独立回读核对（`audit_clicks.py`）

首次用 Windows 适配器填写时，先确认浅色主题中选中项为蓝色实心圆。按当前选项左缘到圆心的横向像素设置 `--offset`，默认 16，允许 8–32。先填一题并目视检查，核实位置、已选字母和总数后再按批继续：

```powershell
python -X utf8 scripts/windows_fenbi.py fill paper.json plan.json --start 1 --size 1 --allow-desktop
python -X utf8 scripts/windows_fenbi.py fill paper.json plan.json --start 2 --size 5 --allow-desktop
```

第二条示例填写第 2–6 题。以后按未完成题号继续，每次 1–5 题。点击前重新核对卷面、选项顺序和命中控件。相同选项跳过，出现其他选中项、遮挡、失焦、计数异常或回读不确定会停止。遇到超时先查当前题再恢复。颜色阈值依赖主题、缩放和网页样式，首次使用、样式改变或误识别时由宿主直接查看选中状态。

```powershell
python -X utf8 scripts/windows_fenbi.py audit paper.json plan.json --out observed.json --allow-desktop
python -X utf8 scripts/audit_clicks.py paper.json plan.json observed.json
```

`audit` 会滚动并逐题读取四个选项，保存页面结果。其他浏览器可从选中标记独立制成相同格式。两题示例的回读文件如下：

```json
{"paper_id":"demo-01","answered_count":2,"answers":{"1":"B","2":"D"}}
```

`python -X utf8 scripts/audit_clicks.py demo-paper.json demo-plan.json demo-sheet.json` 可以核对保存为 `demo-sheet.json` 的样例。试着交换 B、D，两题均会报错。页面已答数 `answered_count` 可以省略，空题省略对应键。用真实回读结果，不能把计划复制成回读文件。`ok` 只说明填答与计划一致。退出码 0 为一致，1 为有差异，2 为输入或参数错误。

用户已要求交卷且核对完成后，由宿主通过当前浏览器可见的“交卷”按钮和“确认”弹窗完成提交。核对弹窗里的卷名与未答数，出现意外提示时先处理提示。提交后查看成绩页，记录总分、题量、分项、用时及逐题订正，个人账号、练习地址和完整界面截图留在本地。

---

## 5. 测试范围

```powershell
python -B -X utf8 -m unittest discover -s scripts/tests
```

测试涵盖本地样题、统一双模 CLI 与模拟的 Windows 浏览器。原始练习文本回归为可选项，缺少本地测试数据时跳过。网页版本、系统缩放、主题、图像缺失和虚拟滚动都会影响真实界面，先用 `inspect` 验证当前环境。
