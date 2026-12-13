# 行测真题、做卷记录与粉笔自动化 Skill

用原题号查解法，按工具查战绩。这里收录 2027 国考三卷和 2026 安徽省考网友回忆版的真题资料、实测成绩与解法复盘。两个 Skill 分目录安装，各自保留作答记录和核验依据，并共享实测验证的粉笔全站路由与 DOM 图谱。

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

2026 年 12 月 13 日，ChatGPT / Codex 在粉笔完成了 2027 国考行测三套网友回忆版试卷（等权平均 **98.13 分**）与 2026 安徽省考行测（**98.4 分**），各卷成绩已逐条核对[粉笔练习历史截图](./records/screenshots/chatgpt-guokao-2027-history.png)。

| 试卷 | 得分 | 粉笔记录 |
| --- | ---: | --- |
| 2027 国考地市级 | **99.2 / 100** | 已交卷，答对 129 / 130，唯一错题为第 44 题 |
| 2027 国考行政执法卷 | **99.2 / 100** | 已交卷，练习历史显示难度 4.3 |
| 2027 国考副省级 | **96 / 100** | 已交卷，练习历史显示难度 4.3 |
| 2026 安徽省考 | **98.4 / 100** | 已交卷，答对 123 / 125，判断推理 33 / 35，其余模块全对 |

查看[成绩与分项用时](./records/chatgpt-fenbi-records.md)或[作答草稿与复盘](./records/chatgpt-answer-drafts.md)。地市级第 44 题已核对粉笔判卷，行政执法卷第 102 题仅有草稿与参考答案的比对结果。

### 在 Codex 中安装和调用 ChatGPT 自动化包

打开本仓库作为 Codex 工作区，或在 Codex 中输入下面的安装指令。也可把完整的 [fenbi-practice 目录](./.agents/skills/fenbi-practice)放到 `$CODEX_HOME/skills/`。安装后重启 Codex 以加载技能。

```text
$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice
```

按需要选择一种调用方式：

```text
$fenbi-practice 在粉笔题库切换到言语理解的逻辑填空，取一组题，逐题标出上下文线索和近义词区别。
$fenbi-practice 读取当前安徽行测练习，核对材料和原图，按题号给答案与简明解法，先不填答。
$fenbi-practice 在当前练习分批填写已核对的答案，逐题回读，核对一致后交卷，记录分数和可确认的错题。
```

- 详见[浏览器操作与脚本示例](./.agents/skills/fenbi-practice/references/browser-adaptation.md)与新增的[粉笔全站路由与真实 DOM 图谱](./.agents/skills/fenbi-practice/references/site-map-and-dom.md)（含题库大厅背景图卡 `main li` 定位、`app-exercise`/`app-resizable` 双栏骨架、跨节点 `答题卡` 计数陷阱、左侧安全点击偏移与 `/solution/` 解析页错题特征）。
- 默认通过内置浏览器接口操作当前标签页。直连不可用时，保留页面原状，继续处理已有资料。只有用户明确要求使用桌面控制时才启用 Windows 前台适配器。离线解析、分批和审计使用 Python 3.10+ 标准库。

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
│       │   ├── references/
│       │   │   ├── browser-adaptation.md     # 浏览器接口与 Windows 前台适配器说明
│       │   │   ├── site-map-and-dom.md       # 粉笔全站路由、DOM 图谱与稳定性避坑
│       │   │   ├── solving-playbook.md       # 六模块解题手册
│       │   │   └── worked-examples.md        # 国考三卷 27 道精讲
│       │   └── scripts/                      # 取题、计划、分批、回读、Windows 适配器与单元测试
│       └── fenbi-exam-automation/            # Antigravity 粉笔全站自动化 Skill 包 (v2.0)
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
