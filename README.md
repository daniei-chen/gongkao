# 行测真题、做卷记录与粉笔自动化 Skill

用原题号查解法，按工具查战绩。这里收录 2027 国考三卷和 2026 安徽省考网友回忆版的练习资料。两个 Skill 分目录安装，各自保留作答记录和核验依据。

| 工具 | 成绩与复盘 | 自动化入口 |
| --- | --- | --- |
| ChatGPT / Codex | [四套练习记录](./records/chatgpt-fenbi-records.md) · [三套答题草稿](./records/chatgpt-answer-drafts.md) | [fenbi-practice](./.agents/skills/fenbi-practice/SKILL.md) |
| Antigravity / Gemini | [国考三卷成绩单与订正](./records/2027-guokao-xingce-records.md) | [fenbi-exam-automation](./.agents/skills/fenbi-exam-automation/SKILL.md) |

## 从题目看解法

- [六模块解题手册](./.agents/skills/fenbi-practice/references/solving-playbook.md)涵盖审题、识别题型、排除干扰项、计算验算和限时取舍。
- [国考三卷 27 道精讲](./.agents/skills/fenbi-practice/references/worked-examples.md)保留选项和关键条件。逻辑填空可从地市级第 44、47 题开始，判断推理可对照行政执法第 80、92、96、104、105 题。
- 安徽省考 125 题按原题号分为[政治与常识 30 题](./records/anhui-2026-knowledge.md)、[数量、言语、资料及判断精选 70 题](./records/anhui-2026-review.md)和[判断补充 25 题](./records/anhui-2026-reasoning.md)。[分模块索引](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘)可直接跳到相关题组。

## ChatGPT / Codex 练习记录

2026 年 12 月 13 日，ChatGPT / Codex 在粉笔完成了 2027 国考行测三套网友回忆版试卷。三卷等权平均 **98.13 分**，各卷成绩已逐条核对[粉笔练习历史截图](./records/screenshots/chatgpt-guokao-2027-history.png)。

| 试卷 | 得分 | 粉笔记录 |
| --- | ---: | --- |
| 2027 国考地市级 | **99.2 / 100** | 已交卷，答对 129 / 130，唯一错题为第 44 题 |
| 2027 国考行政执法卷 | **99.2 / 100** | 已交卷，练习历史显示难度 4.3 |
| 2027 国考副省级 | **96 / 100** | 已交卷，练习历史显示难度 4.3 |
| 2026 安徽省考 | **98.4 / 100** | 已交卷，答对 123 / 125，判断推理 33 / 35，其余模块全对 |

查看[成绩与分项用时](./records/chatgpt-fenbi-records.md)或[作答草稿与复盘](./records/chatgpt-answer-drafts.md)。地市级第 44 题已核对粉笔判卷，行政执法卷第 102 题仅有草稿与参考答案的比对结果。

## 在 Codex 中安装和调用 ChatGPT 自动化包

打开本仓库作为 Codex 工作区，或在 Codex 中输入下面的安装指令。也可把完整的 [fenbi-practice 目录](./.agents/skills/fenbi-practice)放到 `$CODEX_HOME/skills/`。安装后重启 Codex 以加载技能。

```text
$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice
```

按需要选择一种调用方式。

```text
$fenbi-practice 在粉笔题库切换到言语理解的逻辑填空，取一组题，逐题标出上下文线索和近义词区别。
$fenbi-practice 读取当前安徽行测练习，核对材料和原图，按题号给答案与简明解法，先不填答。
$fenbi-practice 在当前练习分批填写已核对的答案，逐题回读，核对一致后交卷，记录分数和可确认的错题。
```

详见[浏览器操作与脚本示例](./.agents/skills/fenbi-practice/references/browser-adaptation.md)。默认通过内置浏览器接口操作当前标签页。直连不可用时，保留页面原状，继续处理已有资料。只有用户明确要求使用桌面控制时才启用 Windows 前台适配器。离线解析、分批和审计使用 Python 3.10+ 标准库。

---

## Antigravity（Gemini）三次做卷战绩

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

## 仓库目录结构

```text
gongkao/
├── README.md
├── .agents/
│   └── skills/
│       ├── fenbi-practice/                # ChatGPT / Codex 粉笔练习包
│       │   ├── SKILL.md                   # 技能入口
│       │   ├── agents/openai.yaml         # 显示名称、描述、默认调用提示
│       │   ├── references/                # 浏览器操作、解题手册、27 道例题
│       │   └── scripts/                   # 取题、计划、分批、回读、测试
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
    ├── chatgpt-fenbi-records.md          # ChatGPT 四套练习记录与安徽卷索引
    ├── chatgpt-answer-drafts.md          # 三套作答草稿与参考答案差异
    ├── anhui-2026-*.md                   # 安徽卷 125 题复盘，分三篇
    ├── 2027-guokao-xingce-records.md     # Antigravity (Gemini) 三次做卷详细战绩与复盘
    └── screenshots/                      # 粉笔练习历史与成绩单截图
```

---

## Antigravity 粉笔网页自动化 Skill 包（`fenbi-exam-automation`）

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
