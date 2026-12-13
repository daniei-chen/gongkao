# 公考《行测》Antigravity（Gemini）实测战绩与粉笔全站自动化 Skill v2.0

本仓库完整收录 **Antigravity（Gemini）** 在粉笔题库网页端（`fenbi.com` / `spa.fenbi.com`）自动完成 **4 套公务员录用考试《行测》真题（2027 国考三卷 + 2026 安徽省考）** 的粉笔官方实测成绩单、完整试题、高清题图与逐题答案解析，并内置升级至 **v2.0 跨平台版** 的 **粉笔题库自动化 Skill 包（`fenbi-exam-automation`）**，可直接复用于 Antigravity、ChatGPT、Claude Code 与 Codex。

---

## 一、Antigravity（Gemini）四次做卷战绩汇总

> **执行主体**：全部 4 次真题实测（总计 520 题）均由 **Antigravity（Gemini）** 独立完成解题、浏览器自动填涂与官方交卷。

| 序号 | 试卷名称 | 执行主体 | 题量 | 官方得分 | 答对 / 错题 | 击败全站考生 | 全站均分 | 详情与解析 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| **1** | **2027 国考《行测》副省级** | **Antigravity (Gemini)** | 135 | **92.8 / 100** | 126 / 9 | **99.7%** | 54.6 | [参考答案及解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) |
| **2** | **2027 国考《行测》地市级** | **Antigravity (Gemini)** | 130 | **96 / 100** | 125 / 5 | **99.8%** | 56.2 | [参考答案及核验记录](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) |
| **3** | **2027 国考《行测》行政执法卷** | **Antigravity (Gemini)** | 130 | **100 / 100** | 130 / 0 | **100%** | 57.8 | [参考答案及解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) |
| **4** | **2026 安徽省考《行测》** | **Antigravity (Gemini)** | 125 | **99.2 / 100** | 124 / 1 | **99.9%** | 62.6 | [参考答案及解析](./exams/2026-anhui-xingce/参考答案及解析.md) |
| — | **四卷合计 / 平均** | **Antigravity (Gemini)** | **520** | **均分 97.0** | **505 / 15（97.1%）** | — | — | [国考记录](./records/2027-guokao-xingce-records.md) ｜ [安徽省考记录](./records/2026-anhui-xingce-record.md) |

- **四大硬核模块四卷全满（0 失误）**：
  - **政治理论**：**75 / 75（100%）**
  - **常识判断**：**60 / 60（100%）**
  - **数量关系**：**50 / 50（100%）**
  - **资料分析**：**80 / 80（100%）**
- **2026 安徽省考亮点**：图推 5/5、定义 10/10、类比 10/10、言语 25/25 全部满分，全卷仅第 83 题（全站正确率 49%）与官方存在判定分歧，实得 **99.2 分**。

<details>
<summary>点击展开四次粉笔官方成绩单高清截图</summary>

- **1. 2027 国考副省级（92.8 / 100）**  
  ![副省级成绩单](./records/screenshots/01-fushj-92.8.png)
- **2. 2027 国考地市级（96 / 100）**  
  ![地市级成绩单](./records/screenshots/02-dishi-96.0.png)
- **3. 2027 国考行政执法卷（100 / 100）**  
  ![行政执法卷成绩单](./records/screenshots/03-zhifa-100.0.png)
- **4. 2026 安徽省考（99.2 / 100）**  
  ![安徽省考成绩单](./records/screenshots/04-anhui-2026-99.2.png)

</details>

---

## 二、仓库目录结构

```text
gongkao/
├── README.md
├── .agents/
│   └── skills/
│       └── fenbi-exam-automation/            # 粉笔题库全站自动化 Skill 包 (v2.0)
│           ├── SKILL.md                      # 通用入口与 6 步全站执行流
│           ├── references/
│           │   ├── site-map-and-dom.md       # 全站路由、卡片/双栏/答题卡/解析树 DOM 图谱
│           │   └── playwright-patterns.md    # 轮询水合、防遮挡、卡死兜底与多平台适配
│           └── scripts/
│               ├── parse_fenbi_dump.py       # 抓取 div.ti JSON 转 Markdown/JSON 试卷
│               ├── build_fill_chunks.py      # 支持 JSON/TXT 答案切分 5 题微批次 & 25 题块
│               └── audit_clicks.py           # 交卷前审计 transcript.jsonl 防漏选漂移
├── exams/
│   ├── 2027-guokao-xingce/
│   │   ├── 01-副省级/                        # 原卷 PDF + 解析
│   │   ├── 02-地市级/                        # 原卷 MD + 核验记录
│   │   └── 03-行政执法卷/                    # 原卷 MD + 解析 + 图推/资料原图
│   └── 2026-anhui-xingce/
│       ├── 2026年安徽省公务员录用考试《行测》题（网友回忆版）.md
│       ├── 参考答案及解析.md
│       └── images/                           # 几何/图推/资料原图（q41-45, q91-95, q111-125）
└── records/
    ├── 2027-guokao-xingce-records.md         # 2027 国考三卷战绩详情与技术复盘
    ├── 2026-anhui-xingce-record.md           # 2026 安徽省考 99.2 分战绩详情与复盘
    └── screenshots/                          # 四张粉笔官方成绩单截图
```

---

## 三、粉笔全站自动化 Skill 包 v2.0（多平台兼容 Antigravity / ChatGPT / Claude / Codex）

升级后的 [fenbi-exam-automation](./.agents/skills/fenbi-exam-automation/SKILL.md) 不仅支持 Antigravity 工作区自动发现，也可直接导入 **ChatGPT / Claude Code / Codex** 等支持文件知识库与浏览器自动化的 Agent 使用：

1. **全站路由与真实 DOM 图谱（[site-map-and-dom.md](./.agents/skills/fenbi-exam-automation/references/site-map-and-dom.md)）**：
   - **题库大厅** `https://www.fenbi.com/spa/tiku/guide/catalog`（揭示“快速练习 / 历年试卷 / 智能组卷”文字嵌在背景图内的陷阱，改用 `main li` 索引精确定位）、**历年试卷页** `guide/realTest/xingce/xingce`、**做题页** `/ti/exam/exercise/{key}`（`app-exercise` / `app-tis` / `div.ti` / `app-resizable` 双栏分屏）、**解析页** `/ti/exam/solution/{key}`（`answer-btn correct`、多级知识点树与 `你的答案` 错题标记）。
2. **四大实测稳定性护栏（[playwright-patterns.md](./.agents/skills/fenbi-exam-automation/references/playwright-patterns.md)）**：
   - `500ms` 轮询等待全卷 `4 × N` 单选框彻底水合后再作答；
   - 严禁使用会挂起 30s 的 `text=/\d+\/125/`（数字与 `/125` 跨节点拆分）与会冻结沙箱的 `page.locator('ref=...')`，改用 `input[type="radio"]:checked` `.count()`；
   - `5 题/步` + `{ position: { x: 15, y: 15 } }` 左侧圆圈边缘点击防图例遮罩与超时；
   - 百题后若遇原标签页 `SUBFRAME_TREE_UNAVAILABLE` / `EVAL_ISOLATED_TIMEOUT`，依托服务端缓存新开干净会话并在 **`checkedCount === N` 门禁确认后**两步交卷。
3. **升级版 CLI 工具（同时原生兼容 JSON 字典、JSON 二维数组与纯文本格式）**：

```bash
# 1. 解析粉笔 div.ti 抓取结果
python .agents/skills/fenbi-exam-automation/scripts/parse_fenbi_dump.py \
  --inputs step_4.json step_6.json --title "2026安徽省考行测" --output exam.md --expected 125

# 2. 切分 5 题微批次 & 25 题分段（支持 .json 字典/数组 与 .txt）
python .agents/skills/fenbi-exam-automation/scripts/build_fill_chunks.py \
  --answers answers.json --batch-size 5 --chunk-size 25 --expected 125

# 3. 交卷前审计 transcript.jsonl 与 live checkedCount
python .agents/skills/fenbi-exam-automation/scripts/audit_clicks.py \
  --transcript path/to/transcript.jsonl --answers answers.json \
  --expected-count 125 --last-step-json path/to/step_last.json
```
