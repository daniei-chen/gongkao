<div align="center">

<img src="./assets/hero-banner.png" alt="Gongkao AI — Fenbi Universal Exam Skill v3.0" width="100%" />

# 公考《行测》三模型十卷全量实测榜与粉笔全站通用 Skill（v3.0）

**一套代码库打通 Antigravity (Gemini) · ChatGPT · Codex · Claude Code · DeepSeek Harness 全平台粉笔导航、高精度《行测》解题与零偏差自动化交卷**

[![Skill v3.0](https://img.shields.io/badge/Skill-fenbi--practice%20v3.0-4F46E5?style=for-the-badge)](./.agents/skills/fenbi-practice/SKILL.md)
[![Platforms](https://img.shields.io/badge/Platforms-Gemini%20%7C%20Codex%20%7C%20Claude%20%7C%20DeepSeek-10B981?style=for-the-badge)](#skill-architecture)
[![Benchmark](https://img.shields.io/badge/Exams-10%20套真题%20·%203%2C525%20题次-F59E0B?style=for-the-badge)](#benchmark-results)
[![Python Stdlib](https://img.shields.io/badge/CLI-Python%203.10%2B%20Stdlib-334155?style=for-the-badge)](#quick-start)

[![Antigravity 均分 97.22](https://img.shields.io/badge/Antigravity%20(Gemini)-均分%2097.22%20·%201142%2F1175-4F46E5?style=flat-square)](#benchmark-results)
[![ChatGPT 均分 96.41](https://img.shields.io/badge/ChatGPT%20(Codex)-均分%2096.41%20·%201134%2F1175-059669?style=flat-square)](#results-all)
[![DeepSeek 均分 84.98](https://img.shields.io/badge/DeepSeek%20Harness-均分%2084.98%20·%201006%2F1175-D97706?style=flat-square)](#deepseek-results)
[![Site Baseline 60.09](https://img.shields.io/badge/Fenbi%20全站均分-60.09%20基准线-64748B?style=flat-square)](#benchmark-results)

**[⬇ 下载通用 Skill 包 (ZIP)](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip)** · **[🧭 下载离线题库导航 (HTML)](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-map.html)** · **[🗺️ 在线 83 项功能地图](./.agents/skills/fenbi-practice/references/page-map.md)**

[三模型总榜](#benchmark-results) · [ChatGPT 详表](#results-all) · [DeepSeek 分模块诊断](#deepseek-results) · [统一架构](#skill-architecture) · [安装指南](#quick-start) · [真题库](./exams/README.md) · [战绩中心](./records/README.md)

</div>

---

<a id="benchmark-results"></a>
## 一、🏆 三模型十套《行测》同台实测总榜（1,175 题 × 3 模型）

> 全部成绩均取自 **粉笔题库网页版（`spa.fenbi.com`）官方交卷报告**（每卷满分 `100` 分，交卷前均经全量逐题回读审计，未答为 `0`）。涵盖 **2027 年 9 场国省考（1,050 题）** 与 **2026 安徽省考（125 题）**，三模型累计完成 **3,525 题次** 官方作答评测。

<div align="center">
  <img src="./assets/model-scorecard.svg" alt="Antigravity vs ChatGPT vs DeepSeek 十卷核心指标看板" width="100%" />
</div>

<div align="center">
  <img src="./assets/benchmark-chart.svg" alt="三模型十套行测真题官方实测得分全景对比图" width="100%" />
</div>

### 📊 十套真题全景对比主表

| 试卷名称 | 题量 | Antigravity (Gemini) | ChatGPT (Codex) | DeepSeek (DSH) | 全站均分 | 原卷与三模型复盘 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **2027 国考《行测》副省级** | 135 | **92.8 / 100**<br><sub>126 对 / 9 错 · 击败 99.7%</sub> | **96.0 / 100**<br><sub>130 对 / 5 错 · 37 分 33 秒</sub> | **91.5 / 100**<br><sub>124 对 / 11 错 · 击败 99.6%</sub> | 54.6 | [Gemini 解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) · [Codex 错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题) · [DS 思路](./records/deepseek-answers/guo_fusheng_作答与思路.md) |
| **2027 国考《行测》地市级** | 130 | **96.0 / 100**<br><sub>125 对 / 5 错 · 击败 99.8%</sub> | **99.2 / 100**<br><sub>129 对 / 1 错 · 33 分 21 秒</sub> | **89.7 / 100**<br><sub>117 对 / 13 错 · 击败 99.4%</sub> | 56.2 | [Gemini 核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) · [Codex Q44](./records/chatgpt-answer-drafts.md#2027-国考地市级) · [DS 思路](./records/deepseek-answers/guo_dishi_作答与思路.md) |
| **2027 国考《行测》行政执法卷** | 130 | **💯 100.0 / 100**<br><sub>**130 全对 · 击败 100%**</sub> | **99.2 / 100**<br><sub>129 对 / 1 错 · 22 分 9 秒</sub> | **92.0 / 100**<br><sub>120 对 / 10 错 · 击败 99.7%</sub> | 57.8 | [Gemini 解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) · [Codex Q102](./records/chatgpt-answer-drafts.md#2027-国考行政执法卷) · [DS 思路](./records/deepseek-answers/guo_zhifa_作答与思路.md) |
| **2027 浙江省考《行测》A 类** | 120 | **92.2 / 100**<br><sub>111 对 / 9 错 · 击败 99.9%</sub> | **93.0 / 100**<br><sub>112 对 / 8 错 · 10 分 1 秒</sub> | **82.9 / 100**<br><sub>100 对 / 20 错 · 击败 99.4%</sub> | 59.7 | [Gemini 解析](./exams/2027-zhejiang-xingce/01-A类/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-zhejiang-2027.md#a-类逐题核对) · [DS 思路](./records/deepseek-answers/zj_a_作答与思路.md) |
| **2027 浙江省考《行测》B 类** | 115 | **💯 100.0 / 100**<br><sub>**115 全对 · 击败 100%**</sub> | **94.6 / 100**<br><sub>109 对 / 6 错 · 5 分 40 秒</sub> | **83.5 / 100**<br><sub>96 对 / 19 错 · 击败 99.3%</sub> | 58.8 | [Gemini 解析](./exams/2027-zhejiang-xingce/02-B类/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-zhejiang-2027.md#b-类逐题核对) · [DS 思路](./records/deepseek-answers/zj_b_作答与思路.md) |
| **2027 浙江省考《行测》C 类** | 110 | **💯 100.0 / 100**<br><sub>**110 全对 · 击败 100%**</sub> | **94.6 / 100**<br><sub>104 对 / 6 错 · 1 分 57 秒</sub> | **85.3 / 100**<br><sub>94 对 / 16 错 · 击败 99.7%</sub> | 60.2 | [Gemini 解析](./exams/2027-zhejiang-xingce/03-C类/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-zhejiang-2027.md#c-类逐题核对) · [DS 思路](./records/deepseek-answers/zj_c_作答与思路.md) |
| **2027 广东省考《行测》** | 90 | **99.0 / 100**<br><sub>89 对 / 1 错（仅 Q69）· 击败 99.9%</sub> | **97.9 / 100**<br><sub>88 对 / 2 错 · 8 分 48 秒</sub> | **83.9 / 100**<br><sub>75 对 / 15 错 · 击败 95.6%</sub> | 66.6 | [Gemini 解析](./exams/2027-guangdong-xingce/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) · [DS 实选](./records/deepseek-answers/gd2027.md) |
| **2027 天津市考《行测》** | 120 | **96.0 / 100**<br><sub>115 对 / 5 错 · 击败 99.9%</sub> | **95.2 / 100**<br><sub>114 对 / 6 错 · 11 分 23 秒</sub> | **77.6 / 100**<br><sub>95 对 / 25 错 · 击败 97.5%</sub> | 58.7 | [Gemini 解析](./exams/2027-tianjin-xingce/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) · [DS 实选](./records/deepseek-answers/tj2027.md) |
| **2027 四川省考 / 选调《行测》** | 100 | **97.0 / 100**<br><sub>97 对 / 3 错 · 击败 99.9%</sub> | **96.0 / 100**<br><sub>96 对 / 4 错 · 11 分 35 秒</sub> | **77.0 / 100**<br><sub>77 对 / 23 错 · 击败 86.8%</sub> | 65.6 | [Gemini 解析](./exams/2027-sichuan-xingce/参考答案及解析.md) · [Codex 答题卡](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) · [DS 实选](./records/deepseek-answers/sc2027.md) |
| **2026 安徽省考《行测》** | 125 | **99.2 / 100**<br><sub>124 对 / 1 错 · 击败 99.9%</sub> | **98.4 / 100**<br><sub>123 对 / 2 错 · 25 分 9 秒</sub> | **86.4 / 100**<br><sub>108 对 / 17 错 · 击败 98.2%</sub> | 62.7 | [安徽解析](./exams/2026-anhui-xingce/参考答案及解析.md) · [Codex 125 题](./records/chatgpt-fenbi-records.md#安徽卷按题号复盘) · [DS 实选](./records/deepseek-answers/anhui2026.md) |
| **2027 九场小计** | **1050** | **均分 97.00**<br><sub>1018 / 1050（96.95%）</sub> | **均分 96.19**<br><sub>1011 / 1050（96.29%）</sub> | **均分 84.82**<br><sub>898 / 1050（85.52%）</sub> | 59.80 | [Gemini 粤津川](./records/2027-gd-tj-sc-xingce-records.md) ｜ [Gemini 浙江](./records/2027-zhejiang-xingce-records.md) |
| **十卷等权均分 / 总览** | **1175** | **🥇 均分 97.22**<br><sub>**1142 / 1175（97.19%）**</sub> | **🥈 均分 96.41**<br><sub>**1134 / 1175（96.51%）**</sub> | **🥉 均分 84.98**<br><sub>**1006 / 1175（85.62%）**</sub> | **60.09** | [战绩中心](./records/README.md) ｜ [DeepSeek 全报告](./records/deepseek-fenbi-records.md) |

> [!NOTE]
> **评测口径与跨模型对比说明**  
> - **Antigravity (Gemini)**：国考三卷、浙江 A 类、广东（`99.0`）、天津（`96.0`）、四川（`97.0`）及安徽（`99.2`）共 8 场均为首轮独立盲做并直接交卷（粤津川三战全胜，均分 `97.33`、`301/310`）；浙江 B 类（115 题）与 C 类（110 题）全部题目均为 A 类真子集，通过 `plans.py --reuse` 与图文指纹校验复用校准答案取得双 `100.0`（详见 [浙江三卷记录](./records/2027-zhejiang-xingce-records.md)）。  
> - **ChatGPT (Codex)**：国考三卷取得 `388/395`（均分 `98.13`）、浙江 A 类盲做 `93.0`、安徽 `98.4`，并构建 13 区 83 项离线导航与 27 题精讲体系；浙江 B/C 类复用先前作答并各含 2 道按提示选 A 得分占位题。  
> - **DeepSeek Harness (DSH)**：全部 10 卷仅抓取做题页文本与选项独立盲做（**文字题 553/605 = 91.4%** 表现稳健）；失分主要受限于 **图片型资料分析（43/75 = 57%）** 与 **图形推理（23/79 = 29%）**，页面计时（`19秒–2分43秒`）为脚本填涂墙上时间。

<details>
<summary><a id="results-all"></a><a id="results-2027"></a><b>📋 展开查看 ChatGPT / Codex 十场官方战绩与错题核验明细</b></summary>

<br>

2027 年九场和 2026 年安徽省考一场，**十场等权均分 96.41 分**，累计答对 **1134 / 1175**，按题正确率 **96.51%**。

| 试卷 | 粉笔得分 | 答对 / 题量 | 答错 | 未答 | 平台用时 | 记录与复盘 |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 2027 国考副省级 | **96** | 130 / 135 | 5 | 0 | 37 分 33 秒 | [成绩与 5 道错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题) |
| 2027 国考行政执法卷 | **99.2** | 129 / 130 | 1 | 0 | 22 分 9 秒 | [第 102 题复盘](./records/chatgpt-answer-drafts.md#2027-国考行政执法卷) |
| 2027 国考地市级 | **99.2** | 129 / 130 | 1 | 0 | 33 分 21 秒 | [第 44 题复盘](./records/chatgpt-answer-drafts.md#2027-国考地市级) |
| 2027 浙江 A 类 | **93** | 112 / 120 | 8 | 0 | 10 分 1 秒 | [A 卷答题卡](./records/chatgpt-zhejiang-2027.md#a-类逐题核对) |
| 2027 浙江 B 类 | **94.6** | 109 / 115 | 6 | 0 | 5 分 40 秒 | [B 卷答题卡](./records/chatgpt-zhejiang-2027.md#b-类逐题核对) |
| 2027 浙江 C 类 | **94.6** | 104 / 110 | 6 | 0 | 1 分 57 秒 | [C 卷答题卡](./records/chatgpt-zhejiang-2027.md#c-类逐题核对) |
| 2027 广东省考 | **97.9** | 88 / 90 | 2 | 0 | 8 分 48 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) · [2 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#广东卷) |
| 2027 天津市考 | **95.2** | 114 / 120 | 6 | 0 | 11 分 23 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) · [6 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#天津卷) |
| 2027 四川省考 / 选调 | **96** | 96 / 100 | 4 | 0 | 11 分 35 秒 | [答题卡](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) · [4 题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#四川卷) |
| **2027 九场小计** | **96.19** | **1011 / 1050** | **39** | **0** | — | 按题正确率 **96.29%** |
| 2026 安徽省考 | **98.4** | 123 / 125 | 2 | 0 | 25 分 9 秒 | [分项成绩](./records/chatgpt-fenbi-records.md#安徽卷分项成绩) · [作答草稿](./records/chatgpt-answer-drafts.md#2026-安徽省考) · [第 83、92 题复盘](./records/chatgpt-anhui-2026-review.md) |
| **十场等权均分 / 累计** | **96.41** | **1134 / 1175** | **41** | **0** | — | [ChatGPT 成绩核验总记录](./records/chatgpt-fenbi-records.md) |

</details>

<details>
<summary><a id="deepseek-results"></a><b>📋 展开查看 DeepSeek Harness（DSH）十卷分模块正确率与失分诊断</b></summary>

<br>

执行主体为 **DeepSeek Harness**（`browser-skill` 直连粉笔题库），十卷均只抓取做题页题干与选项独立盲做并完成 `bad = []` 审计，完整报告见 [DeepSeek 粉笔实测记录](./records/deepseek-fenbi-records.md)。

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
| **十卷合计** | **84.98** | **1006 / 1175** | — | — | **127/140** | **86/90** | **133/145** | **207/230** | **266/340（23/79）** | **142/180** |

- **核心诊断**：文字型模块累计 **553/605（91.4%）** 已稳居第一梯队；全部 169 道失分中 **图形推理（56 题）** 与 **图片型资料分析（38 题）** 合计占 56%，分别为高分辨率视觉坐标判读与图表原始数值读取通道问题。十卷逐题作答详见 [`records/deepseek-answers/`](./records/deepseek-answers/README.md)。

</details>

<details>
<summary><b>📸 展开查看粉笔官方成绩单与练习历史高清截图墙（共 12 张）</b></summary>

<br>

| Antigravity · 2027 国考副省级（92.8） | Antigravity · 2027 国考地市级（96.0） | Antigravity · 2027 国考执法卷（100.0） |
| :---: | :---: | :---: |
| ![副省级成绩单](./records/screenshots/01-fushj-92.8.png) | ![地市级成绩单](./records/screenshots/02-dishi-96.0.png) | ![行政执法卷成绩单](./records/screenshots/03-zhifa-100.0.png) |

| Antigravity · 2026 安徽省考（99.2） | Antigravity · 2027 浙江 C 类（100.0） | Antigravity · 2027 广东省考（99.0） |
| :---: | :---: | :---: |
| ![安徽省考成绩单](./records/screenshots/04-anhui-2026-99.2.png) | ![浙江C类成绩单](./records/screenshots/05-zhejiang-c-100.0.png) | ![广东省考成绩单](./records/screenshots/06-guangdong-99.0.png) |

| Antigravity · 2027 天津市考（96.0） | Antigravity · 2027 四川省考（97.0） | ChatGPT / Codex 粉笔练习历史 |
| :---: | :---: | :---: |
| ![天津市考成绩单](./records/screenshots/07-tianjin-96.0.png) | ![四川省考成绩单](./records/screenshots/08-sichuan-97.0.png) | ![ChatGPT 粉笔练习历史](./records/screenshots/chatgpt-guokao-2027-history.png) |

| DeepSeek · 2027 国考地市级（89.7） | DeepSeek · 2026 安徽省考（86.4） | DeepSeek · 2027 天津市考（77.6） |
| :---: | :---: | :---: |
| ![DeepSeek 国考地市级 89.7](./records/screenshots/deepseek-guokao-dishi-89.7.png) | ![DeepSeek 安徽省考 86.4](./records/screenshots/deepseek-anhui-2026-86.4.png) | ![DeepSeek 天津市考 77.6](./records/screenshots/deepseek-tianjin-2027-77.6.png) |

</details>

---

<a id="skill-architecture"></a>
## 二、🧩 统一跨平台粉笔 Skill 架构（`fenbi-practice` v3.0）

仓库核心技能包 **[`.agents/skills/fenbi-practice/`](./.agents/skills/fenbi-practice/SKILL.md)** 将全站导航、DOM 图谱、解题方法论与 Python 管线统一为核心共享层，同时将各智能体运行时差异清晰隔离至独立适配器层：

<div align="center">
  <img src="./assets/skill-architecture.png" alt="Fenbi Practice v3.0 跨平台统一架构图" width="100%" />
</div>

### A. 通用核心层（跨平台共享能力）

| 模块 | 核心文件 | 能力说明 |
| :--- | :--- | :--- |
| **全站导航与 302 路径表** | [page-map.md](./.agents/skills/fenbi-practice/references/page-map.md) · [xingce-paths.txt](./.agents/skills/fenbi-practice/references/xingce-paths.txt) | 收录 **13 个区域 83 项实测功能**（行测 / 申论 / 搜题 / 报告错题本 / 自定义刷题），附 **302 条行测六模块路径**（234 个末级考点）及离线 HTML 模板 [map.html](./.agents/skills/fenbi-practice/assets/map.html)。 |
| **DOM 图谱与报告规范** | [site-map-and-dom.md](./.agents/skills/fenbi-practice/references/site-map-and-dom.md) · [exercise-view.md](./.agents/skills/fenbi-practice/references/exercise-view.md) · [report-reader.md](./.agents/skills/fenbi-practice/references/report-reader.md) | 覆盖大厅 `main li` 定位、`答题卡` 跨节点文本拆分、`div.image-preview-wrapper` 遮罩避坑、弹窗 **`确认`** 按钮与报告来源题号区分规范。 |
| **行测方法论与 27 题精讲** | [solving-playbook.md](./.agents/skills/fenbi-practice/references/solving-playbook.md) · [worked-examples.md](./.agents/skills/fenbi-practice/references/worked-examples.md) | 六大模块审题套路、图形推理与资料分析陷阱排查清单，以及 27 道国考真题逐题对照精讲。 |
| **Python 3.10+ 零依赖工具链** | [find_topic.py](./.agents/skills/fenbi-practice/scripts/find_topic.py) · [build_map.py](./.agents/skills/fenbi-practice/scripts/build_map.py) · [parse_fenbi_dump.py](./.agents/skills/fenbi-practice/scripts/parse_fenbi_dump.py)<br>[plans.py](./.agents/skills/fenbi-practice/scripts/plans.py) · [build_fill_chunks.py](./.agents/skills/fenbi-practice/scripts/build_fill_chunks.py) · [audit_clicks.py](./.agents/skills/fenbi-practice/scripts/audit_clicks.py) · [read_report.py](./.agents/skills/fenbi-practice/scripts/read_report.py) | 题型路径检索、离线 HTML 导航生成、试题 JSON/MD 解析、**跨卷同题严格指纹复用**、**双模 5 题微批切分** 与 **交卷前全量回读审计**（全套 78+7 单测覆盖）。 |

### B. 平台特化适配层

| 对比维度 | Antigravity / Gemini 适配器 | ChatGPT / Codex / Claude Code 适配器 |
| :--- | :--- | :--- |
| **文档入口** | [antigravity-webview.md](./.agents/skills/fenbi-practice/references/adapters/antigravity-webview.md) | [chatgpt-codex-windows.md](./.agents/skills/fenbi-practice/references/adapters/chatgpt-codex-windows.md) |
| **浏览器运行环境** | 内置 `webview_browser` 沙箱（自动继承桌面登录态） | 宿主内置浏览器直连 / Playwright MCP 持久化上下文 |
| **安全与受限护栏** | 禁用 `page.evaluate`/`.all()`/`ref=eN`；500ms 轮询等待 `4×N` 控件水合 | 默认不接管桌面；仅用户显式授权 `--allow-desktop` 时启用 Windows UIA |
| **填答与回读审计** | **25 题分段派发** + 5 题非强制点击 `{ x: 15, y: 15 }` + `isChecked()` 全量审计 | `plans.py` 核验/复用计划 → 1–5 题微批 → `audit_clicks.py` 三重比对 |

---

<a id="quick-start"></a>
## 三、🚀 分平台快速安装与调用指南

### 方式 A：Antigravity（Gemini）

直接克隆本仓库并在工作区打开即可自动发现 `.agents/skills/fenbi-practice/`，或将该目录拷贝至 `~/.gemini/config/skills/` 全局使用：

```powershell
# 1. 解析粉笔 div.ti 抓取块为标准试卷 MD + JSON
python -X utf8 .agents/skills/fenbi-practice/scripts/parse_fenbi_dump.py `
  --inputs chunk1.json chunk2.json --title "2027四川省考行测" --expected 100 --output exam.md --json-out paper.json

# 2. 按答案表切分为 5 题微批次与 25 题分段派发块
python -X utf8 .agents/skills/fenbi-practice/scripts/build_fill_chunks.py `
  --answers answers.json --batch-size 5 --chunk-size 25 --expected 100

# 3. 交卷前校验子代理点击日志与页面真实 checkedCount
python -X utf8 .agents/skills/fenbi-practice/scripts/audit_clicks.py `
  --transcript path/to/transcript.jsonl --answers answers.json `
  --expected-count 100 --last-step-json path/to/outputs/step_last.json
```

### 方式 B：ChatGPT / Codex / Claude Code & 单元测试

可直接[下载完整 Skill 包 ZIP](https://github.com/daniei-chen/gongkao/raw/refs/heads/main/downloads/fenbi-practice.zip)解压到 `$CODEX_HOME/skills/fenbi-practice/`，或在 Codex 中运行 `$skill-installer 请安装 https://github.com/daniei-chen/gongkao/tree/main/.agents/skills/fenbi-practice`。

```powershell
# 在 .agents/skills/fenbi-practice 目录下执行检索、导航生成与全量单测
python -B -X utf8 scripts/find_topic.py 逻填 搭配 --json
python -B -X utf8 scripts/build_map.py --output fenbi-map.html
python -B -X utf8 -m unittest discover -s scripts/tests
node --test scripts/tests/test_map_ui.cjs
```

---

<a id="exam-index"></a>
## 四、📚 真题原卷、解析与专题复盘总索引

> 按目录浏览：[全部十卷真题与解析目录 (`exams/`)](./exams/README.md) ｜ [全部战绩记录与错题复盘中心 (`records/`)](./records/README.md)

| 试卷（网友回忆版） | 原卷与原始配图 | 详尽解析 · 实选对照 · 模型思路 |
| :--- | :--- | :--- |
| **2027 国考副省级（135 题）** | [原卷 PDF](./exams/2027-guokao-xingce/01-副省级/2027年国家公务员录用考试《行测》题（副省级网友回忆版）.pdf) | [Antigravity 解析](./exams/2027-guokao-xingce/01-副省级/参考答案及解析.md) · [Codex 错题](./records/chatgpt-fenbi-records.md#国考三卷成绩报告与错题) · [DeepSeek 思路](./records/deepseek-answers/guo_fusheng_作答与思路.md) |
| **2027 国考地市级（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/02-地市级/2027年国家公务员录用考试《行测》题（地市级网友回忆版）.md) | [参考答案及核验](./exams/2027-guokao-xingce/02-地市级/参考答案及核验记录.md) · [Codex 草稿](./records/chatgpt-answer-drafts.md#2027-国考地市级) · [DeepSeek 思路](./records/deepseek-answers/guo_dishi_作答与思路.md) |
| **2027 国考行政执法卷（130 题）** | [原卷 MD](./exams/2027-guokao-xingce/03-行政执法卷/2027年国家公务员录用考试《行测》题（行政执法卷网友回忆版）.md) · [7 张原图](./exams/2027-guokao-xingce/03-行政执法卷/images/) | [100 分满分解析](./exams/2027-guokao-xingce/03-行政执法卷/参考答案及解析.md) · [Codex 27题精讲](./.agents/skills/fenbi-practice/references/worked-examples.md) · [DeepSeek 思路](./records/deepseek-answers/guo_zhifa_作答与思路.md) |
| **2027 浙江省考 A / B / C 类** | [A类](./exams/2027-zhejiang-xingce/01-A类/2027年浙江省公务员录用考试《行测》题（A类网友回忆版）.md) · [B类](./exams/2027-zhejiang-xingce/02-B类/2027年浙江省公务员录用考试《行测》题（B类网友回忆版）.md) · [C类](./exams/2027-zhejiang-xingce/03-C类/2027年浙江省公务员录用考试《行测》题（C类网友回忆版）.md) | [Gemini 三卷战绩](./records/2027-zhejiang-xingce-records.md) · [A类解析](./exams/2027-zhejiang-xingce/01-A类/参考答案及解析.md) · [Codex 345 题](./records/chatgpt-zhejiang-2027.md#分项成绩) · [DeepSeek A/B/C](./records/deepseek-answers/README.md) |
| **2027 广东省考（90 题）** | [原卷 MD](./exams/2027-guangdong-xingce/2027年广东省公务员录用考试《行测》题（网友回忆版）.md) | [Gemini 99分解析](./exams/2027-guangdong-xingce/参考答案及解析.md) · [粤津川战绩](./records/2027-gd-tj-sc-xingce-records.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#广东逐题核对) · [DS 实选](./records/deepseek-answers/gd2027.md) |
| **2027 天津市考（120 题）** | [原卷 MD](./exams/2027-tianjin-xingce/2027年天津市公务员录用考试《行测》题（网友回忆版）.md) | [Gemini 96分解析](./exams/2027-tianjin-xingce/参考答案及解析.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#天津逐题核对) · [6题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#天津卷) · [DS 实选](./records/deepseek-answers/tj2027.md) |
| **2027 四川省考（100 题）** | [原卷 MD](./exams/2027-sichuan-xingce/2027年四川省公务员录用考试《行测》题（网友回忆版）.md) | [Gemini 97分解析](./exams/2027-sichuan-xingce/参考答案及解析.md) · [Codex 实选](./records/chatgpt-gd-tj-sc-2027.md#四川逐题核对) · [4题复盘](./records/chatgpt-gd-tj-sc-2027-review.md#四川卷) · [DS 实选](./records/deepseek-answers/sc2027.md) |
| **2026 安徽省考行测（125 题）** | [原卷 MD](./exams/2026-anhui-xingce/2026年安徽省公务员录用考试《行测》题（网友回忆版）.md) · [12 张原图](./exams/2026-anhui-xingce/images/) | [Gemini 99.2 分](./exams/2026-anhui-xingce/参考答案及解析.md) · [Codex 98.4 分](./records/chatgpt-fenbi-records.md#安徽卷分项成绩) · [全卷精讲](./records/anhui-2026-review.md) · [DS 实选](./records/deepseek-answers/anhui2026.md) |

---

<a id="repo-tree"></a>
## 五、🗂️ 仓库目录结构

```text
gongkao/
├── README.md                                   # 仓库总览首页：三模型十卷榜单、架构说明与快速开始
├── assets/                                     # 视觉与数据图表资产（Banner、看板、柱状图、错题图解）
│   ├── hero-banner.png
│   ├── skill-architecture.png
│   ├── model-scorecard.svg
│   ├── benchmark-chart.svg
│   └── anhui-2026-q92.svg
├── downloads/                                  # 开箱即用的跨平台技能包 ZIP 与离线题库导航 HTML
│   ├── fenbi-practice.zip
│   └── fenbi-map.html
├── .agents/
│   └── skills/
│       └── fenbi-practice/                     # 跨平台统一粉笔 Skill 包（v3.0）
│           ├── SKILL.md                        # 通用入口：平台路由器 + 按任务工具表 + 6 步工作流
│           ├── agents/openai.yaml              # ChatGPT / Codex 安装与展示元数据
│           ├── assets/map.html                 # 离线题库导航生成模板
│           ├── references/                     # 83 项功能地图、302 路径表、DOM 图谱、解题手册与双平台适配器
│           └── scripts/                        # Python 3.10+ 零依赖工具链与全部单元测试（78 Py + 7 Node）
├── exams/                                      # 十套真题原卷、原图与官方校准解析（1,175 题）
│   ├── README.md                               # 试卷目录总索引
│   ├── 2027-guokao-xingce/                     # 国考副省级 / 地市级 / 行政执法卷
│   ├── 2027-zhejiang-xingce/                   # 浙江省考 A / B / C 三卷
│   ├── 2027-guangdong-xingce/                  # 广东省考（90 题）
│   ├── 2027-tianjin-xingce/                    # 天津市考（120 题）
│   ├── 2027-sichuan-xingce/                    # 四川省考 / 选调（100 题）
│   └── 2026-anhui-xingce/                      # 安徽省考（125 题，含 12 张配图）
└── records/                                    # 三模型战绩报告、逐题实选、错题精讲与官方截图墙
    ├── README.md                               # 战绩与复盘目录总索引
    ├── 2027-{guokao,zhejiang,gd-tj-sc}-xingce-records.md  # Antigravity (Gemini) 九场 2027 战绩
    ├── 2026-anhui-xingce-record.md             # Antigravity (Gemini) 安徽 99.2 战绩
    ├── chatgpt-*.md                            # ChatGPT (Codex) 十场核验、逐题实选与复盘
    ├── anhui-2026-{knowledge,reasoning,review}.md         # 安徽全卷 125 题专题复盘
    ├── deepseek-fenbi-records.md               # DeepSeek Harness 十卷 84.98 实测与失分结构分析
    ├── deepseek-answers/                       # DeepSeek 十卷 1,175 题盲做作答与逐题思路
    └── screenshots/                            # 12 张粉笔官方成绩单与练习历史高清截图
```
