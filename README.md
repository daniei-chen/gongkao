<div align="center">

![Gongkao AI Hero](./assets/hero-banner.png)

# 公考《行测》真题战绩、复盘库与粉笔全站通用 Skill（v3.0）

**一套代码库打通 Antigravity (Gemini) · ChatGPT · Codex · Claude Code · DeepSeek Harness 全平台粉笔全站导航、高精度《行测》解题与零偏差自动化交卷**

[![Unified Skill](https://img.shields.io/badge/Skill-fenbi--practice%20v3.0-4F46E5?style=flat-square)](./.agents/skills/fenbi-practice/SKILL.md)
[![Platforms](https://img.shields.io/badge/Platforms-Antigravity%20%7C%20ChatGPT%20%7C%20Codex%20%7C%20Claude%20%7C%20DeepSeek-10B981?style=flat-square)](#skill-architecture)
[![Antigravity 十场均分 97.22](https://img.shields.io/badge/Antigravity-10%20场%20·%20均分%2097.22-4F46E5?style=flat-square)](#benchmark-results)
[![ChatGPT 十场均分 96.41](https://img.shields.io/badge/ChatGPT-10%20场%20·%20均分%2096.41-0EA5E9?style=flat-square)](#results-all)
[![DeepSeek 十场均分 84.98](https://img.shields.io/badge/DeepSeek-10%20场%20·%20均分%2084.98-0F172A?style=flat-square)](#deepseek-results)
[![Python Stdlib](https://img.shields.io/badge/CLI-Python%203.10%2B%20Stdlib-334155?style=flat-square)](#quick-start)

**[下载通用 Skill 包（ZIP）](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip)** · **[下载离线题库导航（HTML）](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-map.html)** · [在线查 83 项页面功能](./.agents/skills/fenbi-practice/references/page-map.md) · [查国考 7 道错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题)

[十场战绩](#results-all) · [DeepSeek 十卷 84.98](./records/deepseek-fenbi-records.md) · [安徽成绩与复盘](./records/chatgpt-fenbi-records.md#安徽卷分项成绩) · [广东、天津、四川逐题记录](./records/chatgpt-gd-tj-sc-2027.md) · [三卷错题复盘](./records/chatgpt-gd-tj-sc-2027-review.md) · [浙江逐题记录](./records/chatgpt-zhejiang-2027.md) · [浙江错题复盘](./records/chatgpt-zhejiang-2027-review.md)

[双模型对比](#benchmark-results) · [DeepSeek 十卷实测](#deepseek-results) · [统一 Skill 架构](#skill-architecture) · [分平台安装与调用](#quick-start) · [真题与解析索引](#exam-index) · [仓库目录](#repo-tree)

</div>

---

<a id="results-all"></a>
<a id="results-2027"></a>
## 一、ChatGPT / Codex 行测十场战绩

2027 年九场和 2026 年安徽省考一场，**十场等权均分 96.41 分**，累计答对 **1134/1175**，按题正确率 **96.51%**。年份指试卷年度，十份均为网友回忆版。得分和用时取自粉笔交卷报告，每卷满分 100 分。

| 试卷 | 粉笔得分 | 答对 / 题量 | 答错 | 未答 | 平台用时 | 记录与复盘 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 2027 国考副省级 | **96** | 130 / 135 | 5 | 0 | 37 分 33 秒 | [成绩与 5 道错题]([DeepSeek 91.5](./records/deepseek-fenbi-records.md) · [思路](./records/deepseek-answers/guo_fusheng_作答与思路.md) |
| 2027 国考行政执法卷 | **99.2** | 129 / 130 | 1 | 0 | 22 分 9 秒 | [第 102 题复盘](./records/chatgpt-answer-drafts.md#2027-国考行政执法卷) |
| 2027 国考地市级 | **99.2** | 129 / 130 | 1 | 0 | 33 分 21 秒 | [第 44 题复盘]([DeepSeek 89.7](./records/deepseek-fenbi-records.md) · [思路](./records/deepseek-answers/guo_dishi_作答与思路.md) |
| 2027 浙江 A 类 | **93** | 112 / 120 | 8 | 0 | 10 分 1 秒 | [A 卷答题卡](./records/chatgpt-zhejiang-2027.md#a-类逐题核对) |
| 2027 浙江 B 类 | **94.6** | 109 / 115 | 6 | 0 | 5 分 40 秒 | [B 卷答题卡](./records/chatgpt-zhejiang-2027.md#b-类逐题核对) |
| 2027 浙江 C 类 | **94.6** | 104 / 110 | 6 | 0 | 1 分 57 秒 | [C 卷答题卡](./records/chatgpt-zhejiang-2027.md#c-类逐题核对) |
| 2027 广东省考 | **97.9** | 88 / 90 | 2 | 0 | 8 分 48 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) · [2 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#广东卷) |
| 2027 天津市考 | **95.2** | 114 / 120 | 6 | 0 | 11 分 23 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) · [6 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#天津卷) |
| 2027 四川省考 / 选调 | **96** | 96 / 100 | 4 | 0 | 11 分 35 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) · [4 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#四川卷) |
| **2027 九场小计** | **96.19** | **1011 / 1050** | **39** | **0** | | 按题正确率 **96.29%** |
| 2026 安徽省考 | **98.4** | 123 / 125 | 2 | 0 | 25 分 9 秒 | [分项成绩](./records/chatgpt-fenbi-records.md#安徽卷分项成绩) · [作答草稿](./records/chatgpt-answer-drafts.md#2026-安徽省考) · [第 83、92 题复盘](./records/chatgpt-anhui-2026-review.md) · [125 题复盘](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘) |
| **十场等权均分 / 累计题数** | **96.41** | **1134 / 1175** | **41** | **0** | | [成绩核验记录](./records/chatgpt-fenbi-records.md) |

- **安徽**判断推理答对 33/35，其他五个模块全对。逐题对照草稿和粉笔同卷答案，只有[第 83 题 C → B](./records/chatgpt-anhui-2026-review.md#q83)和[第 92 题 B → C](./records/chatgpt-anhui-2026-review.md#q92)不同。原场次的逐题实选未能读回。
- **广东、天津、四川**共答对 298/310 题。查看[分项成绩和 310 题实选对照](./records/chatgpt-gd-tj-sc-2027.md)及[12 道错题复盘](./records/chatgpt-gd-tj-sc-2027-review.md)。
- **浙江**三卷有大量同题，B、C 卷复用了先前的作答，每卷还含 2 道按提示选 A 得分的缺失题。上表按场次累计，重复题照计。详见[分项成绩和跨卷题号](./records/chatgpt-zhejiang-2027.md)及[20 次错误对应的 8 道题](./records/chatgpt-zhejiang-2027-review.md)。

<a id="benchmark-results"></a>
### 双模型共同完成的 10 套试卷（Antigravity vs ChatGPT）

下表对比两个模型均有粉笔官方成绩报告的全部十套试卷（2027 国考三卷、2027 浙江 A/B/C、2027 广东/天津/四川、2026 安徽）。ChatGPT 的对应十场成绩均已计入上方十场总表，每场只计一次。

<div align="center">
  <img src="./assets/benchmark-chart.svg" alt="Antigravity vs ChatGPT 粉笔十套实测得分对比图" width="100%" />
</div>

| 试卷名称 | 题量 | Antigravity (Gemini) | ChatGPT (Codex) | **DeepSeek (DSH)** | 粉笔全站均分 | 原卷与复盘入口 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **2027 国考《行测》副省级** | 135 | **92.8 / 100**<br><sub>126 对 / 9 错 · 击败 99.7%</sub> | **96.0 / 100**<br><sub>130 对 / 5 错 · 用时 37 分 33 秒</sub> | **91.5 / 100**<br><sub>124 对 / 11 错 · 26 秒 · 击败 99.6%</sub> | 54.6 | [Antigravity 解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) ｜ [Codex 错题报告](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题) |
| **2027 国考《行测》地市级** | 130 | **96.0 / 100**<br><sub>125 对 / 5 错 · 击败 99.8%</sub> | **99.2 / 100**<br><sub>129 对 / 1 错（仅 Q44） · 33 分 21 秒</sub> | **89.7 / 100**<br><sub>117 对 / 13 错 · 28 秒 · 击败 99.4%</sub> | 56.2 | [Antigravity 核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) ｜ [Codex 草稿与用时](./records/chatgpt-answer-drafts.md#2027-国考地市级) |
| **2027 国考《行测》行政执法卷** | 130 | **100.0 / 100**<br><sub>**130 全对 / 0 错 · 击败 100%**</sub> | **99.2 / 100**<br><sub>129 对 / 1 错（Q102） · 22 分 9 秒</sub> | **92.0 / 100**<br><sub>120 对 / 10 错 · 44 秒 · 击败 99.7%</sub> | 57.8 | [Antigravity 解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) ｜ [Codex 草稿与错因](./records/chatgpt-answer-drafts.md#2027-国考行政执法卷) |
| **2027 浙江省考《行测》A 类** | 120 | **92.2 / 100**<br><sub>111 对 / 9 错 · 击败 99.9%</sub> | **93.0 / 100**<br><sub>112 对 / 8 错 · 用时 10 分 1 秒</sub> | **82.9 / 100**<br><sub>100 对 / 20 错 · 46 秒 · 击败 99.4%</sub> | 59.7 | [Antigravity 解析](./exams/2027-zhejiang-xingce/01-A类/参考答案及解析.md) ｜ [Codex A 卷答题卡](./records/chatgpt-zhejiang-2027.md#a-类逐题核对) |
| **2027 浙江省考《行测》B 类** | 115 | **100.0 / 100**<br><sub>**115 全对 / 0 错 · 击败 100%**</sub> | **94.6 / 100**<br><sub>109 对 / 6 错 · 用时 5 分 40 秒</sub> | **83.5 / 100**<br><sub>96 对 / 19 错 · 19 秒 · 击败 99.3%</sub> | 58.8 | [Antigravity 解析](./exams/2027-zhejiang-xingce/02-B类/参考答案及解析.md) ｜ [Codex B 卷答题卡](./records/chatgpt-zhejiang-2027.md#b-类逐题核对) |
| **2027 浙江省考《行测》C 类** | 110 | **100.0 / 100**<br><sub>**110 全对 / 0 错 · 击败 100%**</sub> | **94.6 / 100**<br><sub>104 对 / 6 错 · 用时 1 分 57 秒</sub> | **85.3 / 100**<br><sub>94 对 / 16 错 · 59 秒 · 击败 99.7%</sub> | 60.2 | [Antigravity 解析](./exams/2027-zhejiang-xingce/03-C类/参考答案及解析.md) ｜ [Codex C 卷答题卡](./records/chatgpt-zhejiang-2027.md#c-类逐题核对) |
| **2027 广东省考《行测》** | 90 | **99.0 / 100**<br><sub>89 对 / 1 错（仅 Q69）· 击败 99.9%</sub> | **97.9 / 100**<br><sub>88 对 / 2 错 · 用时 8 分 48 秒</sub> | **83.9 / 100**<br><sub>75 对 / 15 错 · 2 分 43 秒 · 击败 95.6%</sub> | 66.6 | [Antigravity 解析](./exams/2027-guangdong-xingce/参考答案及解析.md) ｜ [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) |
| **2027 天津市考《行测》** | 120 | **96.0 / 100**<br><sub>115 对 / 5 错 · 击败 99.9%</sub> | **95.2 / 100**<br><sub>114 对 / 6 错 · 用时 11 分 23 秒</sub> | **77.6 / 100**<br><sub>95 对 / 25 错 · 击败 97.5%</sub> | 58.7 | [Antigravity 解析](./exams/2027-tianjin-xingce/参考答案及解析.md) ｜ [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) |
| **2027 四川省考 / 选调《行测》** | 100 | **97.0 / 100**<br><sub>97 对 / 3 错 · 击败 99.9%</sub> | **96.0 / 100**<br><sub>96 对 / 4 错 · 用时 11 分 35 秒</sub> | **77.0 / 100**<br><sub>77 对 / 23 错 · 57 秒 · 击败 86.8%</sub> | 65.6 | [Antigravity 解析](./exams/2027-sichuan-xingce/参考答案及解析.md) ｜ [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) |
| **2026 安徽省考《行测》** | 125 | **99.2 / 100**<br><sub>124 对 / 1 错 · 击败 99.9%</sub> | **98.4 / 100**<br><sub>123 对 / 2 错 · 判断 33/35 · 25 分 9 秒</sub> | **86.4 / 100**<br><sub>108 对 / 17 错 · 46 秒 · 击败 98.2%</sub> | 62.7 | [安徽省考解析](./exams/2026-anhui-xingce/参考答案及解析.md) ｜ [125题精解索引](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘) |
| **十卷等权平均 / 总览** | **1175** | **均分 97.22**<br><sub>十卷合计 1142 / 1175（97.19%）</sub> | **均分 96.41**<br><sub>十卷合计 1134 / 1175（96.51%）</sub> | **均分 84.98**<br><sub>十卷合计 1006 / 1175（85.6%）· 图形推理 23 / 79</sub> | **60.09** | [Gemini 粤津川](./records/2027-gd-tj-sc-xingce-records.md) ｜ [浙江](./records/2027-zhejiang-xingce-records.md) ｜ [国考](./records/2027-guokao-xingce-records.md) ｜ [安徽](./records/2026-anhui-xingce-record.md) |

> **浙江三卷作答口径说明**：Antigravity 的 2027 浙江 A 类（`92.2`）为首轮独立盲做并直接交卷；因 B 类（115 题）与 C 类（110 题）全部题目均为 A 类的真子集，B、C 两场（双 `100.0`）通过 `plans.py --reuse` 与图文指纹校验复用了 A 类交卷后经官方解析校准的标准答案（详情见 [2027 浙江省考三卷记录](./records/2027-zhejiang-xingce-records.md)）。广东（`99.0`）、天津（`96.0`）、四川（`97.0`）三卷均为首轮独立盲做并直接交卷（详情见 [2027 粤津川三卷记录](./records/2027-gd-tj-sc-xingce-records.md)）。

- **Antigravity (Gemini) 亮点**：十套试卷均分 **`97.22`**（2027 九场均分 `97.00`、`1018/1050`），斩获 **3 个 100 分满分**（国考行政执法卷、浙江 B 类、浙江 C 类），在 **粤津川三连考中全胜（99.0 / 96.0 / 97.0，均分 97.33、301/310 对）**，十场中 **常识判断**、**数量关系** 与 **资料分析** 长期保持极高准确率甚至全卷满分。
- **ChatGPT / Codex 亮点**：国考三卷报告 388/395、浙江 A 类首轮盲做 `93.0 / 100`、广东 `97.9 / 100`、天津 `95.2 / 100`、四川 `96.0 / 100`、安徽 `98.4 / 100`，并沉淀 13 区 83 项离线页面导航、302 条行测路径表、27 道国考精讲及安徽 125 题全复盘。

<details>
<summary><b>📸 点击展开粉笔官方成绩单与练习历史高清截图（共 9 张）</b></summary>

<br>

| Antigravity · 2027 国考副省级（92.8） | Antigravity · 2027 国考地市级（96.0） | Antigravity · 2027 国考行政执法卷（100.0） |
| :---: | :---: | :---: |
| ![副省级成绩单](./records/screenshots/01-fushj-92.8.png) | ![地市级成绩单](./records/screenshots/02-dishi-96.0.png) | ![行政执法卷成绩单](./records/screenshots/03-zhifa-100.0.png) |

| Antigravity · 2026 安徽省考（99.2） | Antigravity · 2027 浙江 C 类（100.0） | Antigravity · 2027 广东省考（99.0） |
| :---: | :---: | :---: |
| ![安徽省考成绩单](./records/screenshots/04-anhui-2026-99.2.png) | ![浙江C类成绩单](./records/screenshots/05-zhejiang-c-100.0.png) | ![广东省考成绩单](./records/screenshots/06-guangdong-99.0.png) |

| Antigravity · 2027 天津市考（96.0） | Antigravity · 2027 四川省考（97.0） | ChatGPT / Codex 粉笔练习历史 |
| :---: | :---: | :---: |
| ![天津市考成绩单](./records/screenshots/07-tianjin-96.0.png) | ![四川省考成绩单](./records/screenshots/08-sichuan-97.0.png) | ![ChatGPT 粉笔练习历史](./records/screenshots/chatgpt-guokao-2027-history.png) |

</details>

---

<a id="deepseek-results"></a>
### DeepSeek Harness（DSH）十卷实测

执行主体为 **DeepSeek Harness**，浏览器侧走 `browser-skill`（bsk）直连粉笔题库：只抓做题页的题干与选项（页面不含答案与解析），逐题自行推理后批量填答，交卷前逐题回读审计，再交卷读官方报告。十卷均通过交卷前审计（逐题回读 `checkedCount` 与答案表 `bad = []`）。全程未打开任何解析页或参考答案。

| 试卷 | 得分 | 答对 / 题量 | 用时 | 排名 | 政治 | 常识 | 数量 | 言语 | 判断（图形） | 资料 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2027 国考副省级 | **91.5** | 124 / 135 | 26 秒 | 99.6% | 20/20 | 15/15 | 14/15 | 27/30 | 29/35（**4/10**） | 19/20 |
| 2027 国考地市级 | **89.7** | 117 / 130 | 28 秒 | 99.4% | 20/20 | 15/15 | 9/10 | 28/30 | 26/35（**1/10**） | 19/20 |
| 2027 国考行政执法卷 | **92.0** | 120 / 130 | 44 秒 | 99.7% | 20/20 | 15/15 | 10/10 | 29/30 | 27/35（**3/10**） | 19/20 |
| 2027 浙江 A 类 | **82.9** | 100 / 120 | 46 秒 | 99.4% | **7/10** | 10/10 | **20/20** | **20/25** | 29/40（**3/10**） | 14/15 |
| 2027 浙江 B 类 | **83.5** | 96 / 115 | 19 秒 | 99.3% | **7/10** | 9/10 | 19/20 | 21/25 | 27/35（**2/8**） | 13/15 |
| 2027 浙江 C 类 | **85.3** | 94 / 110 | 59 秒 | 99.7% | **8/10** | — | 14/15 | — | 27/35（**2/8**） | **15/15** |
| 2026 安徽 | **86.4** | 108 / 125 | 46 秒 | 98.2% | 14/15 | 15/15 | 12/15 | 22/25 | 33/35（**3/5**） | **12/20** |
| 2027 广东 | **83.9** | 75 / 90 | 2 分 43 秒 | 95.6% | 10/10 | 5/5 | 14/15 | 15/15 | 17/25（**0/5**） | 14/20 |
| 2027 天津 | **77.6** | 95 / 120 | — | 97.5% | 12/15 | 9/10 | 13/15 | 23/25 | 30/35（**3/5**） | **8/20** |
| 2027 四川 | **77.0** | 77 / 100 | 57 秒 | 86.8% | 9/10 | 8/10 | 8/10 | 22/25 | 21/30（**2/8**） | 9/15 |
| **十卷合计** | **84.98** | **1006 / 1175** | | | 127/140 | 86/90 | 133/145 | 207/230 | 266/340（**23/79**） | 142/180 |

- **图形推理仍是最大短板**：十卷 79 道图形推理只对 23 道（29.1%）。广东卷 5 题全错、四川卷 8 题对 2。
- **图片型资料分析是新增失分块**：前六卷资料分析 99/105（94%，文字＋简单表格）；安徽、广东、天津、四川四卷的资料分析大量使用图片型图表（安徽债券材料 3 张图、天津商品交易市场 2 图、四川港口与茶叶 6 图），文字层拿不到数值，这四卷只有 43/75（57%）。凡文字型材料，正确率立刻回到 90% 以上（安徽文字资料 5/5、天津服装出口 4/5、四川软件业务 3/3、广东 APEC 5/5）。
- **文字型模块已在高分区**：政治 127/140、常识 86/90、数量 133/145、言语 207/230，四块合计 553/605（91.4%）。
- **省级时政仍是缺口**：浙江 22/30、天津 12/15，失分集中在省级政策文件与地方表述；国考同模块 60/60 全对。
- **浙江风格言语也偏低**：A、B 两卷 41/50，与国考的"中心理解"取向不同。
- 短板性质要分开看：图形推理是**图像判读精度**问题（思路里能写出该看的维度——平移、叠加、对称、点线面、空间重构，但落到位图上读黑格坐标、灰阶层次、折叠邻接时会看错）；图片型资料分析是**输入通道**问题，不是推理能力下降。
- 详细分项、失分结构、可复现 key 与结论见 [DeepSeek 粉笔实测记录](./records/deepseek-fenbi-records.md)；十卷 1175 题作答记录见 [records/deepseek-answers/](./records/deepseek-answers/)。
- 安徽卷口径：本地留存的《2026安徽行测_作答与解析.md》实为 **2025 年版**（政治理论 13 题），与粉笔 2026 版（政治理论 15 题）不是同一份卷子。本轮按粉笔 2026 版重新盲做，未使用该文件。
- 说明：DeepSeek 的用时（19 秒–2 分 43 秒）是脚本填涂与交卷的墙上时间，推理发生在抓题与判断阶段，与另两个模型的人工节奏口径不同，比较时不宜连用时一并比较。

---

<a id="skill-architecture"></a>
## 二、统一跨平台粉笔 Skill 架构（`fenbi-practice` v3.0）

仓库原先分置的两套技能包现已**正式合并为唯一的跨平台通用 Skill 包 [`.agents/skills/fenbi-practice/`](./.agents/skills/fenbi-practice/SKILL.md)**——**共享全站导航、DOM 图谱、解题手册与 Python 管线优势，并将浏览器运行时差异清晰隔离至平台适配器**：

<div align="center">
  <img src="./assets/skill-architecture.png" alt="Fenbi Practice v3.0 跨平台统一架构图" width="100%" />
</div>

### A. 通用核心层（跨平台共享优势）

| 模块 | 文件位置 | 核心能力说明 |
| :--- | :--- | :--- |
| **全站页面导航与 302 路径表** | [page-map.md](./.agents/skills/fenbi-practice/references/page-map.md)<br>[xingce-paths.txt](./.agents/skills/fenbi-practice/references/xingce-paths.txt) | 按 13 个区域收录 **83 项实测功能**（含行测/申论/搜索/自定义刷题/个人报告错题笔记收藏），附 **302 条行测六模块层级路径**（234 条末级考点）及离线 HTML 模板 [map.html](./.agents/skills/fenbi-practice/assets/map.html)。 |
| **DOM 图谱、卷面与报告规范** | [site-map-and-dom.md](./.agents/skills/fenbi-practice/references/site-map-and-dom.md)<br>[exercise-view.md](./.agents/skills/fenbi-practice/references/exercise-view.md)<br>[report-reader.md](./.agents/skills/fenbi-practice/references/report-reader.md) | 揭示大厅主卡 `main li` 定位、`答题卡 0/125` 跨节点拆分、`div.image-preview-wrapper` 遮罩避坑、弹窗按钮 **`确认`** 与报告题号/来源序号区分规则。 |
| **行测高分方法论 & 精讲** | [solving-playbook.md](./.agents/skills/fenbi-practice/references/solving-playbook.md)<br>[worked-examples.md]([DeepSeek 92.0](./records/deepseek-fenbi-records.md) · [思路](./records/deepseek-answers/guo_zhifa_作答与思路.md) | 六大模块审题、排除干扰项、演算验算与 27 道国考典型真题详细对照解析。 |
| **Python 3.10+ 全功能工具链** | [find_topic.py](./.agents/skills/fenbi-practice/scripts/find_topic.py) · [build_map.py](./.agents/skills/fenbi-practice/scripts/build_map.py)<br>[parse_fenbi_dump.py](./.agents/skills/fenbi-practice/scripts/parse_fenbi_dump.py) · [plans.py](./.agents/skills/fenbi-practice/scripts/plans.py)<br>[build_fill_chunks.py](./.agents/skills/fenbi-practice/scripts/build_fill_chunks.py) · [audit_clicks.py](./.agents/skills/fenbi-practice/scripts/audit_clicks.py) · [read_report.py](./.agents/skills/fenbi-practice/scripts/read_report.py) | 零第三方依赖支持：题型路径检索、离线 HTML 导航生成、试题 JSON/文本解析、**跨卷同题严格复用**、**双模微批切分**（`paper+plan` & `--answers`）与**双模审计**（`observed.json` & `--transcript`）。 |

### B. 平台特化层（各运行环境独立适配器）

| 维度 | Antigravity / Gemini 适配器 | ChatGPT / Codex / Claude Code 适配器 |
| :--- | :--- | :--- |
| **文档入口** | [antigravity-webview.md](./.agents/skills/fenbi-practice/references/adapters/antigravity-webview.md) | [chatgpt-codex-windows.md](./.agents/skills/fenbi-practice/references/adapters/chatgpt-codex-windows.md) |
| **浏览器连接** | 内置 `webview_browser` 受限沙箱（自动继承桌面登录态） | 宿主内置浏览器直连 / Playwright MCP 持久化上下文 |
| **受限护栏** | **禁用 `page.evaluate`/`.all()`/`ref=eN`**；500ms 轮询等待 `4×N` 单选框彻底水合 | 严禁擅自接管桌面；**仅用户明确允许时**加 `--allow-desktop` 启用 Windows UIA 前台控制器 |
| **填答编排** | **25 题分段派发**给轻量浏览器子代理（防上下文压缩偏移），单步 ≤ 5 题点击 `{ x: 15, y: 15 }` | `plans.py` 校验/复用计划 → `build_fill_chunks.py` 分 1–5 题批 → 逐题回读真实选中圆 |
| **交卷前审计** | `audit_clicks.py --transcript ... --last-step-json ...` 校验点击日志与 `checkedCount` | `audit_clicks.py paper.json plan.json observed.json` 逐题对照独立回读 JSON |
| **异常兜底** | 百题后若原页冻结，依托服务端自动持久化新开干净页并核对 `checkedCount === N` 后交卷 | 优先回读当前页或查同场练习历史，已交卷则直接用 `read_report.py` 读报告，不盲目重做 |

---

<a id="quick-start"></a>
## 三、分平台快速安装与调用指南

### 方式 A：在 Antigravity（Gemini）中使用
1. **工作区自动发现**：直接克隆并在 Antigravity 中打开本仓库，系统自动加载 `.agents/skills/fenbi-practice/`；也可将整个 `fenbi-practice/` 目录拷贝到 `~/.gemini/config/skills/` 全局复用。
2. **常用 CLI 命令（在仓库根目录执行）**：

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
1. **Codex 安装**（三选一）：直接打开本仓库作工作区；或[下载完整打包 ZIP](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip) 解压到 `$CODEX_HOME/skills/fenbi-practice/`；或在 Codex 执行安装指令：

```text
$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice
```

2. **常用自然语言调用示例**（也可打开[离线题库导航](./downloads/fenbi-map.html)检索后点击“复制问法”）：

```text
$fenbi-practice 用内置浏览器定位安徽省考模拟卷，核对两层分类，列出前几套卷名，先不开卷。
$fenbi-practice 查判断推理里的特殊问法，展开到对应层级，先不开始练习。
$fenbi-practice 在粉笔题库切换到言语理解的逻辑填空，取一组题，逐题标出上下文线索和近义词区别。
$fenbi-practice 读取当前安徽行测练习，核对材料和原图，按题号给答案与简明解法，先不填答。
$fenbi-practice 在当前练习分批填写已核对的答案，逐题回读，核对一致后交卷，记录分数和可确认的错题。
```

3. **题型检索、离线导航与全量测试 CLI**（在 `.agents/skills/fenbi-practice` 目录运行）：

```powershell
python -B -X utf8 scripts/find_topic.py 逻填 搭配 --json
python -B -X utf8 scripts/build_map.py --output fenbi-map.html
python -B -X utf8 scripts/plans.py paper.json --answers-file answers.json --out plan.json
python -B -X utf8 scripts/audit_clicks.py paper.json plan.json observed.json

# 运行全量单元测试（Python 全套 + 可选 Node.js 离线导航测试）
python -B -X utf8 -m unittest discover -s scripts/tests
node --test scripts/tests/test_map_ui.cjs
```

---

<a id="exam-index"></a>
## 四、真题原卷、解析与专题复盘索引

| 试卷 | 原卷 / 配图归档 | 详尽解答与复盘 |
| :--- | :--- | :--- |
| **2027 国考副省级（135 题）** | [原卷 PDF](./exams/2027-guokao-xingce/01-副省级/2027年国家公务员录用考试《行测》题（副省级网友回忆版）.pdf) | [Antigravity 逐题解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) · [Codex 错题报告](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题) |
| **2027 国考地市级（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/02-地市级/2027年国家公务员录用考试《行测》题（地市级网友回忆版）.md) | [参考答案及核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) · [Codex 130题草稿](./records/chatgpt-answer-drafts.md#2027-国考地市级) |
| **2027 国考行政执法卷（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/03-行政执法卷/2027年国家公务员录用考试《行测》题（行政执法卷网友回忆版）.md) · [图推/资料原图](./exams/2027-guokao-xingce/03-行政执法卷/images/) | [100分满分解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) · [Codex 27题精讲](./.agents/skills/fenbi-practice/references/worked-examples.md) |
| **2027 浙江省考 A / B / C 类** | [A类原卷](./exams/2027-zhejiang-xingce/01-A类/2027年浙江省公务员录用考试《行测》题（A类网友回忆版）.md) · [B类原卷](./exams/2027-zhejiang-xingce/02-B类/2027年浙江省公务员录用考试《行测》题（B类网友回忆版）.md) · [C类原卷](./exams/2027-zhejiang-xingce/03-C类/2027年浙江省公务员录用考试《行测》题（C类网友回忆版）.md) | [Antigravity 三卷战绩](./records/2027-zhejiang-xingce-records.md) · [A类解析](./exams/2027-zhejiang-xingce/01-A类/参考答案及解析.md) · [Codex 345 实选与分项](./records/chatgpt-zhejiang-2027.md#分项成绩) · [跨卷错题复盘](./records/chatgpt-zhejiang-2027-review.md) |
| **2027 广东省考（90 题）** | [原卷 MD](./exams/2027-guangdong-xingce/2027年广东省公务员录用考试《行测》题（网友回忆版）.md) | [Antigravity 99分解析](./exams/2027-guangdong-xingce/参考答案及解析.md) · [粤津川总记录](./records/2027-gd-tj-sc-xingce-records.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) |
| **2027 天津市考（120 题）** | [原卷 MD](./exams/2027-tianjin-xingce/2027年天津市公务员录用考试《行测》题（网友回忆版）.md) | [Antigravity 96分解析](./exams/2027-tianjin-xingce/参考答案及解析.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) · [6题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#天津卷) |
| **2027 四川省考（100 题）** | [原卷 MD](./exams/2027-sichuan-xingce/2027年四川省公务员录用考试《行测》题（网友回忆版）.md) | [Antigravity 97分解析](./exams/2027-sichuan-xingce/参考答案及解析.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) · [4题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#四川卷) |
| **2026 安徽省考行测（125 题）** | [原卷 MD](./exams/2026-anhui-xingce/2026年安徽省公务员录用考试《行测》题（网友回忆版）.md) · [12 张原图](./exams/2026-anhui-xingce/images/) | [Antigravity 99.2 分解析](./exams/2026-anhui-xingce/参考答案及解析.md) · [ChatGPT 98.4 分报告](./records/chatgpt-fenbi-records.md#安徽卷分项成绩) · [政治常识 30 题](./records/anhui-2026-knowledge.md) · [综合 70 题](./records/anhui-2026-review.md) · [判断 25 题](./records/anhui-2026-reasoning.md) |

---

<a id="repo-tree"></a>
## 五、仓库目录结构

```text
gongkao/
├── README.md
├── assets/                                     # 仓库主视觉 Banner、统一 Skill 架构图与 SVG 成绩对比图
│   ├── hero-banner.png
│   ├── skill-architecture.png
│   └── benchmark-chart.svg
├── downloads/                                  # 开箱即用的完整技能包 ZIP 与离线题库导航 HTML
│   ├── fenbi-practice.zip
│   └── fenbi-map.html
├── .agents/
│   └── skills/
│       └── fenbi-practice/                     # 跨平台统一粉笔 Skill 包（v3.0）
│           ├── SKILL.md                        # 通用入口：平台路由器 + 按任务工具表 + 6 步流程
│           ├── agents/openai.yaml              # ChatGPT / Codex 安装与展示元数据
│           ├── assets/map.html                 # 离线题库导航生成模板
│           ├── references/
│           │   ├── page-map.md                 # [共享] 13 区 83 项功能与核验边界
│           │   ├── xingce-paths.txt            # [共享] 行测六模块 302 条路径目录
│           │   ├── site-map-and-dom.md         # [共享] 全站路由、卡片/双栏/答题卡/解析 DOM 图谱
│           │   ├── exercise-view.md            # [共享] 卷面、材料组、弹窗与状态识别
│           │   ├── report-reader.md            # [共享] 练习历史、报告与错题读数说明
│           │   ├── solving-playbook.md         # [共享] 行测六模块高分方法论
│           │   ├── worked-examples.md          # [共享] 国考三卷 27 道典型真题精讲
│           │   └── adapters/
│           │       ├── antigravity-webview.md  # [Antigravity] 受限沙箱轮询、5题微批与冻结恢复
│           │       └── chatgpt-codex-windows.md# [ChatGPT/Codex] 直连、MCP 与 --allow-desktop UIA
│           └── scripts/                        # Python 3.10+ 全功能脚本与全部单元测试
├── exams/
│   ├── 2027-guokao-xingce/                     # 国考副省级 / 地市级 / 行政执法原题与解析
│   ├── 2027-zhejiang-xingce/                   # 2027 浙江省考 A / B / C 三卷原题与解析
│   ├── 2027-guangdong-xingce/                  # 2027 广东省考原题与解析（99.0）
│   ├── 2027-tianjin-xingce/                    # 2027 天津市考原题与解析（96.0）
│   ├── 2027-sichuan-xingce/                    # 2027 四川省考原题与解析（97.0）
│   └── 2026-anhui-xingce/                      # 2026 安徽省考原题、解析与 12 张原图
└── records/
    ├── 2027-guokao-xingce-records.md           # Antigravity 国考三卷战绩与工程复盘
    ├── 2027-zhejiang-xingce-records.md         # Antigravity 浙江省考三卷战绩（92.2 / 100 / 100）
    ├── 2027-gd-tj-sc-xingce-records.md         # Antigravity 广东 / 天津 / 四川三卷战绩（99 / 96 / 97）
    ├── 2026-anhui-xingce-record.md             # Antigravity 安徽省考 99.2 战绩与唯一错题复盘
    ├── chatgpt-fenbi-records.md                # ChatGPT 十场成绩核验索引（2027 九场、2026 安徽一场）
    ├── chatgpt-gd-tj-sc-2027.md               # 广东、天津、四川分项成绩与 310 题实选对照
    ├── chatgpt-gd-tj-sc-2027-review.md        # 广东、天津、四川 12 道错题复盘
    ├── chatgpt-zhejiang-2027.md                # 浙江三卷成绩与 345 个实选、粉笔答案
    ├── chatgpt-zhejiang-2027-review.md         # 浙江 8 道错题的跨卷复盘
    ├── chatgpt-answer-drafts.md                # ChatGPT 385 题作答草稿与复盘
    ├── chatgpt-anhui-2026-review.md            # 安徽 98.4 分场次第 83、92 题复盘与图解
    ├── deepseek-fenbi-records.md               # DeepSeek 十卷 84.98 实测、分项与错因结构
    ├── deepseek-answers/                       # DeepSeek 十卷 1175 题作答记录与逐题答案
    ├── anhui-2026-{knowledge,review,reasoning}.md
    └── screenshots/                            # 粉笔官方成绩单与练习历史截图
```
