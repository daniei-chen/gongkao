<div align="center">

![Gongkao AI Hero](./assets/hero-banner.png)

# 公考《行测》真题战绩、复盘库与粉笔全站通用 Skill（v3.0）

**一套代码库打通 Antigravity (Gemini) · ChatGPT · Codex · Claude Code 全平台粉笔网页自动化与高精度《行测》解题**

[![Unified Skill](https://img.shields.io/badge/Skill-fenbi--practice%20v3.0-4F46E5?style=flat-square)](./.agents/skills/fenbi-practice/SKILL.md)
[![Platforms](https://img.shields.io/badge/Platforms-Antigravity%20%7C%20ChatGPT%20%7C%20Codex%20%7C%20Claude-10B981?style=flat-square)](#skill-architecture)
[![Real Exams](https://img.shields.io/badge/Real%20Exams-4%20套真题%20·%20520%20题实测-0EA5E9?style=flat-square)](#benchmark-results)
[![Python Stdlib](https://img.shields.io/badge/CLI-Python%203.10%2B%20Stdlib-334155?style=flat-square)](#quick-start)

[实测成绩对比](#benchmark-results) · [统一 Skill 架构](#skill-architecture) · [分平台安装与调用](#quick-start) · [真题与解析索引](#exam-index) · [仓库目录](#repo-tree)

</div>

---

<a id="benchmark-results"></a>
## 一、双模型 4 套真题实测对比（Antigravity vs ChatGPT）

本仓库完整收录 **Antigravity (Gemini)** 与 **ChatGPT / Codex** 在粉笔题库网页端（`fenbi.com` / `spa.fenbi.com`）独立完成的 **4 套《行测》真题（2027 国考三卷 + 2026 安徽省考，共 520 题/场）** 官方成绩单、原卷与逐题解析：

<div align="center">
  <img src="./assets/benchmark-chart.svg" alt="Antigravity vs ChatGPT 粉笔实测得分对比图" width="100%" />
</div>

| 试卷名称 | 题量 | Antigravity (Gemini) | ChatGPT (Codex) | 粉笔全站均分 | 原卷与双方复盘入口 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **2027 国考《行测》副省级** | 135 | **92.8 / 100**<br><sub>126 对 / 9 错 · 击败 99.7%</sub> | **96.0 / 100**<br><sub>已交卷 · 难度 4.3</sub> | 54.6 | [Antigravity 解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) ｜ [Codex 草稿](./records/chatgpt-answer-drafts.md) |
| **2027 国考《行测》地市级** | 130 | **96.0 / 100**<br><sub>125 对 / 5 错 · 击败 99.8%</sub> | **99.2 / 100**<br><sub>129 对 / 1 错（仅 Q44）</sub> | 56.2 | [Antigravity 核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) ｜ [Codex 详情](./records/chatgpt-fenbi-records.md) |
| **2027 国考《行测》行政执法卷** | 130 | **100.0 / 100**<br><sub>**130 全对 / 0 错 · 击败 100%**</sub> | **99.2 / 100**<br><sub>已交卷 · 难度 4.3</sub> | 57.8 | [Antigravity 解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) ｜ [Codex 草稿](./records/chatgpt-answer-drafts.md) |
| **2026 安徽省考《行测》** | 125 | **99.2 / 100**<br><sub>124 对 / 1 错 · 击败 99.9%</sub> | **98.4 / 100**<br><sub>123 对 / 2 错 · 判断 33/35</sub> | 62.6 | [安徽省考解析](./exams/2026-anhui-xingce/参考答案及解析.md) ｜ [125题精解索引](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘) |
| **四卷等权平均 / 总览** | **520** | **均分 97.0**<br><sub>四卷合计 505 / 520（97.1%）</sub> | **均分 98.2**<br><sub>三卷国考均分 98.13 + 安徽 98.4</sub> | **57.8** | [Gemini 完整战绩](./records/2027-guokao-xingce-records.md) ｜ [安徽 99.2 复盘](./records/2026-anhui-xingce-record.md) |

- **Antigravity (Gemini) 亮点**：四大硬核模块跨四套卷保持 **0 失误全满分**（政治理论 `75/75`、常识判断 `60/60`、数量关系 `50/50`、资料分析 `80/80`），行政执法卷斩获 **100 / 100**，安徽省考除第 83 题（全站正确率 49%）与官方分歧外全对获 **99.2 / 100**。
- **ChatGPT / Codex 亮点**：四卷等权均分 **98.2 分**（地市级与行政执法双 **99.2 / 100**、地市级唯一错题 Q44），并沉淀了面向 125 题安徽真题的分模块精细复盘与 27 道国考典型错因精讲。

<details>
<summary><b>📸 点击展开粉笔官方成绩单与练习历史高清截图（共 5 张）</b></summary>

<br>

| Antigravity · 2027 国考副省级（92.8） | Antigravity · 2027 国考地市级（96.0） |
| :---: | :---: |
| ![副省级成绩单](./records/screenshots/01-fushj-92.8.png) | ![地市级成绩单](./records/screenshots/02-dishi-96.0.png) |

| Antigravity · 2027 国考行政执法卷（100.0） | Antigravity · 2026 安徽省考（99.2） |
| :---: | :---: |
| ![行政执法卷成绩单](./records/screenshots/03-zhifa-100.0.png) | ![安徽省考成绩单](./records/screenshots/04-anhui-2026-99.2.png) |

- **ChatGPT / Codex 粉笔练习历史截图**：  
  ![ChatGPT 粉笔练习历史](./records/screenshots/chatgpt-guokao-2027-history.png)

</details>

---

<a id="skill-architecture"></a>
## 二、统一跨平台粉笔 Skill 架构（`fenbi-practice` v3.0）

仓库原先分置的两套技能包现已**正式合并为唯一的跨平台通用 Skill 包 [`.agents/skills/fenbi-practice/`](./.agents/skills/fenbi-practice/SKILL.md)**——**共享核心题库与方法论能力，清晰隔离各 Agent 运行时适配器**：

<div align="center">
  <img src="./assets/skill-architecture.png" alt="Fenbi Practice v3.0 跨平台统一架构图" width="100%" />
</div>

### A. 通用核心层（跨平台共享优势）

| 模块 | 文件位置 | 核心能力说明 |
| :--- | :--- | :--- |
| **全站路由与真实 DOM 图谱** | [site-map-and-dom.md](./.agents/skills/fenbi-practice/references/site-map-and-dom.md) | 覆盖大厅 `guide/catalog`、历年套卷 `guide/realTest`、历史 `report/profile/.../history`、做题页 `/exercise/` 与解析页 `/solution/`；揭示 **背景图主卡用 `main li` 定位**、**跨节点 `答题卡` 防挂起**、**图例右侧 `div.image-preview-wrapper` 遮罩避坑**、**弹窗用词 `确认` 而非 `确定`**。 |
| **行测高分方法论 & 精讲** | [solving-playbook.md](./.agents/skills/fenbi-practice/references/solving-playbook.md)<br>[worked-examples.md](./.agents/skills/fenbi-practice/references/worked-examples.md) | 覆盖六大模块审题、近义词辨析、图推规律优先级、逻辑削弱加强边界、计算验算及 27 道国考真题完整对照精讲。 |
| **离线取题与跨卷复用引擎** | [parse_fenbi_dump.py](./.agents/skills/fenbi-practice/scripts/parse_fenbi_dump.py)<br>[plans.py](./.agents/skills/fenbi-practice/scripts/plans.py) | Python 3.10+ 零第三方依赖：解析文本/`div.ti` JSON 块并校验缺图、材料边界与脱敏；支持严格按“题干+材料+四选项文本”跨卷复用旧答案（自动排除图表/冲突题）。 |
| **双模微批切分与零偏差审计** | [build_fill_chunks.py](./.agents/skills/fenbi-practice/scripts/build_fill_chunks.py)<br>[audit_clicks.py](./.agents/skills/fenbi-practice/scripts/audit_clicks.py) | 同时原生兼容两种管线：`paper+plan+observed.json` 独立回读模式，以及 `--answers`（支持 JSON 字典/二维数组/TXT）25 题分段 + `--transcript` 子代理日志审计模式。 |

### B. 平台特化层（各运行环境独立适配器）

| 维度 | Antigravity / Gemini 适配器 | ChatGPT / Codex / Claude Code 适配器 |
| :--- | :--- | :--- |
| **文档入口** | [antigravity-webview.md](./.agents/skills/fenbi-practice/references/adapters/antigravity-webview.md) | [chatgpt-codex-windows.md](./.agents/skills/fenbi-practice/references/adapters/chatgpt-codex-windows.md) |
| **浏览器连接** | 内置 `webview_browser` 受限沙箱（免登录态手动注入） | 宿主内置浏览器直连 / Playwright MCP 持久化上下文 |
| **受限护栏** | **禁用 `page.evaluate`/`.all()`/`ref=eN`**；500ms 轮询等待 `4×N` 单选框彻底水合 | 严禁擅自接管桌面；**仅用户明确同意后**加 `--allow-desktop` 启用 Windows UIA 前台控制器 |
| **填答编排** | **25 题分段派发**给轻量浏览器子代理（防上下文压缩偏移），单步 ≤ 5 题点击左侧 `{ x: 15, y: 15 }` | `plans.py` 校验计划 → `build_fill_chunks.py` 分 1–5 题批 → 逐题回读真实选中圆状态 |
| **交卷前审计** | `audit_clicks.py --transcript ... --last-step-json ...` 验证脚本日志与 `checkedCount` | `audit_clicks.py paper.json plan.json observed.json` 逐题对照独立回读 JSON |
| **异常兜底** | 100+ 题点击后若标签页冻结，利用服务端自动持久化新开干净页校验 `checkedCount === N` 后交卷 | 遇超限或样式改变立即停笔核查当前题，保留未完成进度、不盲点重做 |

---

<a id="quick-start"></a>
## 三、分平台快速安装与调用指南

### 方式 A：在 Antigravity（Gemini）中使用
1. **工作区自动发现**：直接克隆并在 Antigravity 中打开本仓库，系统会自动发现 `.agents/skills/fenbi-practice/`；也可将整个 `fenbi-practice/` 目录拷贝到 `~/.gemini/config/skills/` 实现全局跨项目调用。
2. **标准工作流 CLI（仅依赖 Python 3.10+ 标准库）**：

```powershell
# 1. 解析粉笔 div.ti 抓取结果
python -X utf8 .agents/skills/fenbi-practice/scripts/parse_fenbi_dump.py `
  --inputs chunk1.json chunk2.json --title "2026安徽省考行测" --expected 125 --output exam.md --json-out paper.json

# 2. 按 JSON/TXT 答案切分 5 题微批次与 25 题分段派发块
python -X utf8 .agents/skills/fenbi-practice/scripts/build_fill_chunks.py `
  --answers answers.json --batch-size 5 --chunk-size 25 --expected 125

# 3. 交卷前审计浏览器子代理 transcript.jsonl 与最新页面 checkedCount
python -X utf8 .agents/skills/fenbi-practice/scripts/audit_clicks.py `
  --transcript path/to/transcript.jsonl --answers answers.json `
  --expected-count 125 --last-step-json path/to/outputs/step_last.json
```

### 方式 B：在 ChatGPT / Codex / Claude Code 中使用
1. **Codex 一键安装**（也可将 `.agents/skills/fenbi-practice` 复制到 `$CODEX_HOME/skills/` 后重启）：

```text
$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice
```

2. **常用自然语言调用示例**：

```text
$fenbi-practice 在粉笔题库切换到言语理解的逻辑填空，取一组题，逐题标出上下文线索和近义词区别。
$fenbi-practice 读取当前安徽行测练习，核对材料和原图，按题号给答案与简明解法，先不填答。
$fenbi-practice 在当前练习分批填写已核对的答案，逐题回读，核对一致后交卷，记录分数和可确认的错题。
```

3. **标准工作流 CLI & 可选 Windows 前台适配器**（[详细说明与离线两题 demo](./.agents/skills/fenbi-practice/references/adapters/chatgpt-codex-windows.md)）：

```powershell
# 生成计划（支持 --reuse 旧卷同题复用）并拆批审计
python -X utf8 .agents/skills/fenbi-practice/scripts/plans.py paper.json --answers-file answers.json --out plan.json
python -X utf8 .agents/skills/fenbi-practice/scripts/build_fill_chunks.py paper.json plan.json --batch-size 5
python -X utf8 .agents/skills/fenbi-practice/scripts/audit_clicks.py paper.json plan.json observed.json

# 运行全量单元测试（44 项含离线解析、计划复用、双模 CLI 与 Windows 模拟器）
python -B -X utf8 -m unittest discover -s .agents/skills/fenbi-practice/scripts/tests
```

---

<a id="exam-index"></a>
## 四、真题原卷、解析与专题复盘索引

| 试卷 | 原卷 / 配图归档 | 详尽解答与复盘 |
| :--- | :--- | :--- |
| **2027 国考副省级（135 题）** | [原卷 PDF](./exams/2027-guokao-xingce/01-副省级/2027年国家公务员录用考试《行测》题（副省级网友回忆版）.pdf) | [Antigravity 逐题解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) · [Codex 作答草稿](./records/chatgpt-answer-drafts.md) |
| **2027 国考地市级（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/02-地市级/2027年国家公务员录用考试《行测》题（地市级网友回忆版）.md) | [参考答案及核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) · [Codex 成绩与用时](./records/chatgpt-fenbi-records.md) |
| **2027 国考行政执法卷（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/03-行政执法卷/2027年国家公务员录用考试《行测》题（行政执法卷网友回忆版）.md) · [图推/资料原图](./exams/2027-guokao-xingce/03-行政执法卷/images/) | [100分满分解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) · [Codex 27题精讲](./.agents/skills/fenbi-practice/references/worked-examples.md) |
| **2026 安徽省考行测（125 题）** | [原卷 MD](./exams/2026-anhui-xingce/2026年安徽省公务员录用考试《行测》题（网友回忆版）.md) · [12 张原图](./exams/2026-anhui-xingce/images/) | [99.2分完整解析](./exams/2026-anhui-xingce/参考答案及解析.md) · [政治常识30题](./records/anhui-2026-knowledge.md) · [70题综合](./records/anhui-2026-review.md) · [判断25题](./records/anhui-2026-reasoning.md) |

---

<a id="repo-tree"></a>
## 五、仓库目录结构

```text
gongkao/
├── README.md
├── assets/                                     # 仓库展示图、Skill 架构图与 SVG 成绩对比图
│   ├── hero-banner.png
│   ├── skill-architecture.png
│   └── benchmark-chart.svg
├── .agents/
│   └── skills/
│       └── fenbi-practice/                     # 跨平台统一粉笔 Skill 包（v3.0）
│           ├── SKILL.md                        # 通用入口：平台路由器 + 6 步标准化流程
│           ├── agents/openai.yaml              # ChatGPT / Codex 安装与展示元数据
│           ├── references/
│           │   ├── site-map-and-dom.md         # [共享] 全站路由、卡片/双栏/答题卡/解析 DOM 图谱
│           │   ├── solving-playbook.md         # [共享] 行测六模块高分方法论
│           │   ├── worked-examples.md          # [共享] 国考三卷 27 道典型真题精讲
│           │   └── adapters/
│           │       ├── antigravity-webview.md  # [Antigravity] 受限沙箱轮询、5题微批与冻结恢复
│           │       └── chatgpt-codex-windows.md# [ChatGPT/Codex] 直连浏览器、MCP 与 --allow-desktop UIA
│           └── scripts/                        # 跨平台 Python 3.10+ 标准库工具链与 44 项单元测试
│               ├── parse_fenbi_dump.py
│               ├── plans.py
│               ├── build_fill_chunks.py        # 双模：paper+plan 与 --answers 微批分段
│               ├── audit_clicks.py             # 双模：observed.json 与 --transcript 日志审计
│               ├── windows_fenbi.py
│               ├── requirements-windows.txt
│               └── tests/
├── exams/
│   ├── 2027-guokao-xingce/                     # 国考副省级 / 地市级 / 行政执法原题与解析
│   └── 2026-anhui-xingce/                      # 2026 安徽省考原题、解析与 12 张原图
└── records/
    ├── 2027-guokao-xingce-records.md           # Antigravity 国考三卷战绩与工程复盘
    ├── 2026-anhui-xingce-record.md             # Antigravity 安徽省考 99.2 战绩与唯一错题复盘
    ├── chatgpt-fenbi-records.md                # ChatGPT 四卷成绩、用时与安徽卷按题号索引
    ├── chatgpt-answer-drafts.md                # ChatGPT 国考三卷作答草稿与核对记录
    ├── anhui-2026-{knowledge,review,reasoning}.md
    └── screenshots/                            # 粉笔官方成绩单与练习历史截图
```
