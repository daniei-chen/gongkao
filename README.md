# 行测真题、做卷记录与粉笔自动化 Skill

这里收录 2027 国考三卷和 2026 安徽省考行测网友回忆版的题目、解法和粉笔练习记录。ChatGPT 与 Antigravity 的 Skill 可分别安装，同一套卷的成绩按做卷工具分开记录。

**[下载 ChatGPT / Codex Skill（ZIP）](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip)** · [下载离线题库导航（HTML）](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-map.html) · [在线查页面功能](./.agents/skills/fenbi-practice/references/page-map.md) · [查国考 7 道错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题)

| 工具 | 成绩与复盘 | 自动化入口 |
| --- | --- | --- |
| ChatGPT / Codex | [四套练习记录](./records/chatgpt-fenbi-records.md) · [三套答题草稿](./records/chatgpt-answer-drafts.md) | [fenbi-practice](./.agents/skills/fenbi-practice/SKILL.md) |
| Antigravity / Gemini | [国考三卷记录](./records/2027-guokao-xingce-records.md) · [安徽省考 99.2 记录](./records/2026-anhui-xingce-record.md) | [fenbi-exam-automation (v2.0)](./.agents/skills/fenbi-exam-automation/SKILL.md) |

---

## 从题目看解法

- [六模块解题手册](./.agents/skills/fenbi-practice/references/solving-playbook.md)涵盖审题、识别题型、排除干扰项、计算验算和限时取舍。
- [国考三卷 27 道精讲](./.agents/skills/fenbi-practice/references/worked-examples.md)保留选项和关键条件。逻辑填空可从地市级第 44、47 题开始，判断推理可对照行政执法第 80、92、96、104、105 题。
- 安徽省考 125 题按原题号分为[政治与常识 30 题](./records/anhui-2026-knowledge.md)、[数量、言语、资料及判断精选 70 题](./records/anhui-2026-review.md)和[判断补充 25 题](./records/anhui-2026-reasoning.md)。[分模块索引](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘)可直接跳到相关题组。

---

## ChatGPT / Codex 练习记录

2026 年 12 月 13 日，ChatGPT / Codex 在粉笔完成了 2027 国考行测三套网友回忆版。三卷等权平均 **98.13 分**，共 395 题，答对 388 题、答错 7 题、未答 0 题。三场得分见[粉笔练习历史截图](./records/screenshots/chatgpt-guokao-2027-history.png)，答题情况与用时取自各场成绩报告。安徽卷单独统计。

| 试卷 | 粉笔得分 | 答对 / 题量 | 平台用时 | 错题（本场报告题号） |
| --- | ---: | ---: | ---: | --- |
| 2027 国考地市级 | **99.2 / 100** | 129 / 130 | 33 分 21 秒 | [第 44 题](./records/chatgpt-answer-drafts.md#2027-国考地市级) |
| 2027 国考行政执法卷 | **99.2 / 100** | 129 / 130 | 22 分 9 秒 | [第 102 题](./records/chatgpt-answer-drafts.md#2027-国考行政执法卷) |
| 2027 国考副省级 | **96 / 100** | 130 / 135 | 37 分 33 秒 | 第 44、57、90、111、112 题 |
| 2026 安徽省考 | **98.4 / 100** | 123 / 125 | 25 分 9 秒 | [判断推理 33 / 35](./records/chatgpt-fenbi-records.md#安徽卷分项成绩)，两道错题的题号未确认 |

- [成绩报告与七道错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题)逐题列出实选和正确答案。行政执法卷错题在本场是第 **102** 题，解析页的“题目来源”标为第 **111** 题。
- [385 题作答草稿与复盘](./records/chatgpt-answer-drafts.md)覆盖行政执法卷 130 题、地市级卷 130 题和安徽卷 125 题。副省级卷缺少完整草稿，保留已核实的判卷结果。

## 在 Codex 中安装和调用 `fenbi-practice`

打开本仓库作为 Codex 工作区即可使用。跨项目使用时，可[下载 ZIP](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip) 并将其中的 [fenbi-practice 目录](./.agents/skills/fenbi-practice)解压到 `$CODEX_HOME/skills/`。确认入口文件为 `$CODEX_HOME/skills/fenbi-practice/SKILL.md`，然后重启 Codex。也可以在 Codex 中用安装器安装。

```text
$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice
```

默认直连内置浏览器，不接管系统鼠标和键盘。直连不可用时保留原页面，可继续用已有文件或截图核对。只有明确要求使用桌面控制时才启用 Windows 前台适配器。按需要选用下面的指令。

```text
$fenbi-practice 用内置浏览器定位安徽省考模拟卷，核对两层分类，列出前几套卷名，先不开卷。
$fenbi-practice 查判断推理里的特殊问法，展开到对应层级，先不开始练习。
$fenbi-practice 在练习历史的试卷栏核对指定场次，列出报告中的错题号、实选、正确答案和用时。
$fenbi-practice 在粉笔题库切换到言语理解的逻辑填空，取一组题，逐题标出上下文线索和近义词区别。
$fenbi-practice 读取当前安徽行测练习，核对材料和原图，按题号给答案与简明解法，先不填答。
$fenbi-practice 在当前练习分批填写已核对的答案，逐题回读，核对一致后交卷，记录分数和可确认的错题。
```

### 查入口、切题型与核对成绩

下载[离线导航](./downloads/fenbi-map.html)后用浏览器打开 `fenbi-map.html`。在“行测题型”搜“逻填 搭配”可查完整路径，在“页面功能”搜“安徽模拟卷”可查筛选入口。点结果旁的“问法”，再点“复制问法”，即可把请求粘贴到 Codex。查目录无需登录粉笔。

| 要做的事 | 可查资料 |
| --- | --- |
| 定位行测、申论、套卷、历史和错题入口 | [页面导航](./.agents/skills/fenbi-practice/references/page-map.md)按 13 个区域列出 83 项功能与状态。56 项通过内置浏览器核对，20 项仅定位到入口，7 项依据先前截图或练习记录整理。 |
| 在同名题型之间切换 | [行测六模块目录](./.agents/skills/fenbi-practice/references/xingce-paths.txt)含 302 条路径，其中 234 条为末级考点。查询时可用 32 个简称和上级模块缩小范围。 |
| 读取题目、核对材料和填答 | [浏览器操作与脚本](./.agents/skills/fenbi-practice/references/browser-adaptation.md) · [网页结构与 DOM 图谱](./.agents/skills/fenbi-practice/references/site-map-and-dom.md) · [卷面、答题卡与交卷](./.agents/skills/fenbi-practice/references/exercise-view.md) |
| 核对已完成场次与错题 | [报告读取示例](./.agents/skills/fenbi-practice/references/report-reader.md)演示如何按卷名、日期和分数匹配历史，再核对题数、用时与判卷。 |

在 `fenbi-practice` 目录中可用 Python 3.10+ 标准库查询考点或重新生成离线导航。

```bash
python -B -X utf8 scripts/find_topic.py 逻填 搭配 --json
python -B -X utf8 scripts/find_topic.py 特殊问法 --module 判断 --json
python -B -X utf8 scripts/build_map.py --output fenbi-map.html
```

---

## Antigravity（Gemini）四次做卷战绩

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
<summary>点击展开 Antigravity 四次粉笔官方成绩单高清截图</summary>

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

## 仓库目录结构

```text
gongkao/
├── README.md
├── .agents/
│   └── skills/
│       ├── fenbi-practice/                   # ChatGPT / Codex 粉笔练习 Skill 包
│       │   ├── SKILL.md                      # 技能入口
│       │   ├── agents/openai.yaml            # 显示名称、描述、默认调用提示
│       │   ├── assets/map.html               # 离线导航模板
│       │   ├── references/
│       │   │   ├── page-map.md               # 页面功能、路径和核验范围
│       │   │   ├── xingce-paths.txt          # 行测六模块逐层目录
│       │   │   ├── exercise-view.md          # 卷面、材料组与答题卡
│       │   │   ├── report-reader.md          # 练习历史、成绩与错题
│       │   │   ├── browser-adaptation.md     # 浏览器接口与 Windows 前台适配器说明
│       │   │   ├── site-map-and-dom.md       # 粉笔全站路由、DOM 图谱与稳定性避坑
│       │   │   ├── solving-playbook.md       # 六模块解题手册
│       │   │   └── worked-examples.md        # 国考三卷 27 道精讲
│       │   └── scripts/                      # 题型查询、导航生成、取题、填答、回读、报告解析与测试
│       └── fenbi-exam-automation/            # Antigravity 粉笔全站自动化 Skill 包 (v2.0)
│           ├── SKILL.md                      # 通用入口与 6 步全站执行流
│           ├── references/
│           │   ├── site-map-and-dom.md       # 全站路由、卡片/双栏/答题卡/解析树 DOM 图谱
│           │   └── playwright-patterns.md    # 轮询水合、防遮挡、卡死兜底与多平台适配
│           └── scripts/
│               ├── parse_fenbi_dump.py       # 抓取 div.ti JSON 转 Markdown/JSON 试卷
│               ├── build_fill_chunks.py      # 支持 JSON/TXT 答案切分 5 题微批次 & 25 题块
│               └── audit_clicks.py           # 交卷前审计 transcript.jsonl 防漏选漂移
├── downloads/
│   ├── fenbi-practice.zip                    # ChatGPT / Codex 完整技能包
│   └── fenbi-map.html                        # 可独立打开的题库导航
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
    ├── chatgpt-fenbi-records.md              # ChatGPT 四套练习记录与安徽卷索引
    ├── chatgpt-answer-drafts.md              # 三套作答草稿与参考答案差异
    ├── anhui-2026-*.md                       # 安徽卷 125 题逐题复盘（分三篇）
    ├── 2027-guokao-xingce-records.md         # Antigravity (Gemini) 国考三卷战绩与技术复盘
    ├── 2026-anhui-xingce-record.md           # Antigravity (Gemini) 安徽省考 99.2 分战绩与复盘
    └── screenshots/                          # ChatGPT 练习历史截图 + Antigravity 四张官方成绩单
```

---

## Antigravity 粉笔全站自动化 Skill 包（`fenbi-exam-automation` v2.0）

升级后的 [fenbi-exam-automation](./.agents/skills/fenbi-exam-automation/SKILL.md) 支持 Antigravity 工作区自动发现，也可配合多平台 Agent 导入使用（或拷贝至 `~/.gemini/config/skills/` 全局复用）：

1. **全站路由与真实 DOM 图谱（[site-map-and-dom.md](./.agents/skills/fenbi-exam-automation/references/site-map-and-dom.md)）**：
   - 覆盖 **题库大厅** `guide/catalog`（含背景图卡 `main li` 定位规律）、**历年试卷** `guide/realTest/xingce/xingce`、**练习历史** `report/profile/xingce/xingce/history`、**做题页** `/ti/exam/exercise/{key}` 与 **解析页** `/ti/exam/solution/{key}`。
2. **四大实测稳定性护栏（[playwright-patterns.md](./.agents/skills/fenbi-exam-automation/references/playwright-patterns.md)）**：
   - `500ms` 轮询等待全卷 `4 × N` 单选框彻底水合后再作答；
   - 严禁使用会挂起 30s 的 `text=/\d+\/125/`（数字与 `/125` 跨节点拆分）与会冻结沙箱的 `page.locator('ref=...')`，改用 `input[type="radio"]:checked` `.count()`；
   - `5 题/步` + `{ position: { x: 15, y: 15 } }` 左侧圆圈边缘点击防 `div.image-preview-wrapper` 图例遮罩与超时；
   - 百题后若遇原标签页 `SUBFRAME_TREE_UNAVAILABLE` / `EVAL_ISOLATED_TIMEOUT`，依托服务端缓存新开干净会话并在 **`checkedCount === N` 门禁确认后**两步交卷（点击 `确认` 而非 `确定`）。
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
