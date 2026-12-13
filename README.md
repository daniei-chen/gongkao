# 2027 国考《行测》Antigravity（Gemini）实测记录与粉笔网页自动化做题 Skill

本仓库完整收录 **Antigravity（Gemini）** 在粉笔题库网页端（`spa.fenbi.com`）自动完成 **2027 年国家公务员录用考试《行测》全部三套试卷（副省级、地市级、行政执法卷）** 的实测成绩单、完整试题与答案解析，以及一套可复用的 **Antigravity Skill 包（`fenbi-exam-automation`）**，用于在受限 Webview/Playwright 环境中快速、零偏差地自动抓取试题、分批填涂与审计交卷。

---

## 一、Antigravity（Gemini）三次做卷战绩

> **执行主体**：全部三次做卷均由 **Antigravity（Gemini）** 独立完成解题与网页自动交卷。

| 试卷 | 执行主体 | 题量 | 得分 | 答对 / 错题 | 击败全站考生 | 全站均分 | 详情与解析 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| **2027 国考《行测》副省级** | **Antigravity (Gemini)** | 135 | **92.8 / 100** | 126 / 9 | **99.7%** | 54.6 | [参考答案及解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) |
| **2027 国考《行测》地市级** | **Antigravity (Gemini)** | 130 | **96 / 100** | 125 / 5 | **99.8%** | 56.2 | [参考答案及核验记录](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) |
| **2027 国考《行测》行政执法卷** | **Antigravity (Gemini)** | 130 | **100 / 100** | 130 / 0 | **100%** | 57.8 | [参考答案及解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) |
| **合计 / 平均** | **Antigravity (Gemini)** | **395** | **均分 96.3** | **381 / 14（96.5%）** | — | — | [完整战绩与复盘](./records/2027-guokao-xingce-records.md) |

- **硬核模块零失误**：三卷合计 **政治理论 60/60（100%）**、**常识判断 45/45（100%）**、**数量关系 35/35（100%）**、**资料分析 60/60（100%）**。
- 查看高清成绩单截图与各模块明细：[**三次做卷实测记录**](./records/2027-guokao-xingce-records.md)

<details>
<summary>点击展开三次粉笔官方成绩单截图</summary>

- **副省级（92.8 / 100）**  
  ![副省级成绩单](./records/screenshots/01-fushj-92.8.png)
- **地市级（96 / 100）**  
  ![地市级成绩单](./records/screenshots/02-dishi-96.0.png)
- **行政执法卷（100 / 100）**  
  ![行政执法卷成绩单](./records/screenshots/03-zhifa-100.0.png)

</details>

---

## 二、仓库目录结构

```text
gongkao/
├── README.md
├── .agents/
│   └── skills/
│       └── fenbi-exam-automation/        # Antigravity 粉笔网页自动化做题 Skill 包
│           ├── SKILL.md                  # Skill 入口与 6 步标准化执行流
│           ├── references/
│           │   └── playwright-patterns.md# Webview 沙箱 API 规范、防超时与防遮挡模板
│           └── scripts/
│               ├── parse_fenbi_dump.py   # 抓取 JSON 转完整 Markdown/JSON 试卷
│               ├── build_fill_chunks.py  # 答案转 5 题微批次 & 25 题分段派发块
│               └── audit_clicks.py       # 交卷前逐题审计 transcript.jsonl 防偏错
├── exams/
│   └── 2027-guokao-xingce/
│       ├── 01-副省级/
│       │   ├── 2027年国家公务员录用考试《行测》题（副省级网友回忆版）.pdf
│       │   └── 参考答案及解析.md
│       ├── 02-地市级/
│       │   ├── 2027年国家公务员录用考试《行测》题（地市级网友回忆版）.md
│       │   └── 参考答案及核验记录.md
│       └── 03-行政执法卷/
│           ├── 2027年国家公务员录用考试《行测》题（行政执法卷网友回忆版）.md
│           ├── 参考答案及解析.md
│           └── images/                   # 行政执法卷新增图形推理与资料分析原图
└── records/
    ├── 2027-guokao-xingce-records.md     # Antigravity (Gemini) 三次做卷详细战绩与复盘
    └── screenshots/                      # 三张粉笔成绩单截图
```

---

## 三、粉笔网页自动化 Skill 包（`fenbi-exam-automation`）

仓库内置符合 Antigravity Workspace Discovery 规范的 [fenbi-exam-automation](./.agents/skills/fenbi-exam-automation/SKILL.md)，克隆本仓库并在工作区打开后，Antigravity 会自动发现并加载 `.agents/skills/fenbi-exam-automation/`；也可直接将该目录复制到全局 `~/.gemini/config/skills/` 下跨项目复用。

### 核心解决的实战痛点

1. **受限沙箱提取**：不使用被禁用的 `page.evaluate` / `.all()` / `.allAttributeValues()`，分 20 题块安全提取题目文本、公式与图表。
2. **防超时 & 防弹窗遮挡**：单步严格控制 **≤ 5 题**（2–15 秒完成），统一点击选项左侧 `{ position: { x: 15, y: 15 } }` 避开右侧图片预览遮罩 `div.image-preview-wrapper`。
3. **防轻量模型长上下文压缩幻觉**：通过短轮次分段（每轮 25–30 题）与交卷前自动化日志审计，将行政执法卷填涂准确度做到 **130 / 130（100%）**。
4. **精准两步交卷**：先匹配 `/^交卷$/`，再精确点击弹窗中的 `/^确认$/`，并跳过 `/solution/` 页的跨域截图限制直接读取成绩单。

### 配套 Python CLI 工具快速使用（仅依赖标准库）

```bash
# 1. 将粉笔抓取的 div.ti JSON 块解析为结构化 Markdown 试卷
python .agents/skills/fenbi-exam-automation/scripts/parse_fenbi_dump.py \
  --inputs chunk1.json chunk2.json \
  --title "2027国考行测（地市级网友回忆版）" \
  --output exam.md --expected 130

# 2. 将答案表切分为 5 题微批次 + 25 题安全分段派发块
python .agents/skills/fenbi-exam-automation/scripts/build_fill_chunks.py \
  --answers answers.txt --batch-size 5 --chunk-size 25 --expected 130

# 3. 交卷前逐题审计浏览器子代理 transcript.jsonl 与最新 checkedCount
python .agents/skills/fenbi-exam-automation/scripts/audit_clicks.py \
  --transcript path/to/transcript.jsonl \
  --answers answers.txt \
  --expected-count 130 \
  --last-step-json path/to/step_last.json
```
