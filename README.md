# Stanford CS193T「Thinking with AI」自学材料包

> 把一门公开课整理成一整套能学、能练、能查的材料。
> 原课程：[Stanford CS193T: Thinking with AI](https://web.stanford.edu/class/cs193t/)（2026 秋，讲师 Cynthia Bailey）
> 本仓库：第三方学习整理，非官方。**78 份 Markdown / 34.7 万字 / 108 题 / 28 张卡片**

---

## 这是什么

一位自学者用 AI 把 Stanford 这门课**拆成了可执行的教材**：

- 9 讲视频 → 9 份中文读书稿（每份 7-9 千字，带时间戳锚点）
- 再配上官方 PPT 核对 → PPT 补遗 + 逐页深挖（挖出字幕里没有的数字与出处）
- 三讲按性质重写 → 从零图解 / 观点交锋地图 / 判例时间线
- 加课堂截图 → 9 讲图文版（每份 13-15 张）
- 汇总成题库 → 108 题（统一题号/难度/答案折叠）
- 可打印 → L08 执行手册 PDF + 一页纸 + 28 张知识卡片册

**为什么值得看**：这门课的核心主张是——用 AI 应该让你**花更多时间、更费力、挣扎更多**，而不是更少。
本材料包的整理方式本身就是这个主张的示范：把所有能自动化的（提取、核对、排版、体检）自动化，
把必须人来判断的（哪一步该自己走、哪些不能外包）留给人。

---

## 快速开始（30 秒）

| 我想… | 打开 |
|---|---|
| 一页看完所有材料 | **[导航台.html](导航台.html)** ← 带搜索，建议从这里进 |
| 只想知道「用 AI 会不会变傻」 | [手册/L08_执行手册.md](手册/L08_执行手册.md)，读完前两节即可 |
| 系统学完 9 讲 | [学习计划_8周.md](学习计划_8周.md) |
| 刷题检验 | [题库/随机抽题.html](题库/随机抽题.html) |
| 查一个具体概念 | [综合/术语总表.md](综合/术语总表.md)（158 条 + 17 组易混对照） |
| 看全局结构 | [visual/知识图谱.md](visual/知识图谱.md)（5 张 Mermaid 图） |

**先跑这一步**（拿回课堂截图，见下方「关于截图」）：
```bash
python -m pip install pymupdf
python fetch-slides.py
```

---

## 九讲地图

| # | 官方标题 | 中文主题 | 时长 | 读数稿 | 看图文版 |
|---|---|---|---|---|---|
| L1 | Introduction to AI | AI 怎么工作 | 72:42 | [读](notes/L01_LLM与上下文工程.md) | [图](notes_图解/L01_图文版.md) |
| L2 | Core Prompting | 提示词核心技能 | 76:17 | [读](notes/L02_提示词与上下文腐化.md) | [图](notes_图解/L02_图文版.md) |
| L3 | Managing Sources | 记忆、RAG、提示注入 | 63:20 | [读](notes/L03_AI记忆_RAG_提示注入.md) | [图](notes_图解/L03_图文版.md) |
| L4 | Guest Panel | 三位教授座谈 | 71:22 | [读](notes/GP_在研究中使用AI_座谈.md) | [图](notes_图解/L04_图文版.md) |
| L5 | AI Taking Action | Agent、MCP、安全 | 58:53 | [读](notes/L05_Agent_MCP_安全.md) | [图](notes_图解/L05_图文版.md) |
| L6 | Control Your AI | vibe coding、风险、评估 | 69:28 | [读](notes/L06_VibeCoding_风险_评估.md) | [图](notes_图解/L06_图文版.md) |
| L7 | Count the Cost | token、能耗、API key | 49:00 | [读](notes/L07_Token_能耗_APIKey.md) | [图](notes_图解/L07_图文版.md) |
| **L8** | **Staying Sharp** | **保持锋利（核心）** | **60:17** | [读](notes/L08_用AI学习而不废掉脑子.md) | [图](notes_图解/L08_图文版.md) |
| L9 | Standing on Shoulders | AI 与版权 | 77:43 | [读](notes/L09_AI与版权.md) | [图](notes_图解/L09_图文版.md) |

**三条线**：技术（L1→L5→L7）｜使用（L2→L3→L5→L6）｜反思（L4→L6→L8→L9）
**L8 是落点**：前 7 讲都在为它铺垫。

---

## L8 的核心（先给你）

讲师 Cynthia Bailey 的反直觉基准原则：

> "To maximize your learning, your use of AI should make you spend more time on the same task, work harder, and struggle more than you would have otherwise."
>
> **译**：为了最大化你的学习，你使用 AI 应当让你在同一件事上花更多时间、更费力、挣扎更多，而不是更少。
> — L08 [05:24]

配**私人教练**隐喻：好教练不会让你练得更轻松。判断标准：**这是好教练会做的事吗？**

三个必须知道的概念：
1. **Herb Simon**：学习只来自学生自己做了什么、想了什么（引自 *How Learning Works*, Ambrose et al., 2010）
2. **Bloom's taxonomy**：remember → understand → apply → analyze → evaluate → create。经典错判是**看着答案觉得懂了**（停在 understand），考试要的是 apply
3. **productive struggle**：学习时那种卡住、挫败的感觉不是故障，是学习正在发生的信号

三个可执行动作：记**诚实的 AI 依赖日志** / 划**不外包区** / 遵守**披露规范**。

---

## 目录结构

```
cs193t-study/
├── 导航台.html              ★ 单页导航（带搜索，从这里进最好）
├── README.md                你正在读的
├── 材料地图.md               哪份材料什么时候用 + 可信度分级
├── 学习计划_8周.md           按周安排
├── AUDIT_审计报告.md         整理过程与返工记录（诚实版）
├── LICENSE-说明.md          ★ 版权与许可（重要）
├── fetch-slides.py          ★ 取回课堂截图（本仓库不分发）
├── slides.json              官方 Google Slides ID
│
├── notes/          9 份    读书稿（纯文字，主体）
├── notes_图解/     9 份    图文版（同内容 + 课堂截图）
├── 补充/           10 份   PPT 补遗 + 图像 OCR
│   └── 深挖/       9 份    逐页深挖（这页在论证里做什么）
├── 手册/           6 份    四讲深度改写 + 嘉宾背景 + 一页纸速查
├── 作业手册/       10 份   官方 11 份作业的可执行版
├── 题库/           3 份    108 题 + 随机抽题页 + 错题本
├── 综合/           3 份    概念依赖图 / 术语总表 / 课程边界
├── 延伸阅读/       1 份    官方选读书单
├── visual/                知识图谱 + 补讲 9 份 + 28 张 SVG 卡片 + 6 份图解 HTML
├── exercises/      1 份    8 个轻量练习
├── 文案/           1 份    公众号/小红书成稿（可直接发）
```

---

## 关于截图（重要）

本仓库**不包含**课堂截图与幻灯片原件——那是 Stanford 与讲师的作品，
课程站只授权"旁听访问"，未授权"再分发"。

你需要自己取（都是官方公开链接）：
```bash
python -m pip install pymupdf
python fetch-slides.py              # 9 讲，约 292 页，几分钟
python fetch-slides.py --embed      # 把图重新内嵌回 6 份图解 HTML
```
`slides.json` 里是每讲的 Google Slides ID，来自课程官方页面的"Lecture Slides"链接。

详见 [LICENSE-说明.md](LICENSE-说明.md)。

---

## 关于整理工具链

本仓库只发布**学习内容**（笔记、题库、卡片、图谱）。

把这些材料组织出来的那套流水线工具（材料抽取、派工编排、体检脚本）**不在本仓库**，
它是整理方的自用工具，后续会单独打磨成产品。如果你需要，可以联系作者。

这里能给你的替代方案：
- `fetch-slides.py` —— 取回课堂截图（这个是给你的）
- 每份材料末尾的"来源标注" —— 让你知道每个结论出自哪一讲哪一页
- `AUDIT_审计报告.md` —— 整理过程与返工记录，可以照着自己做一遍

## 材料来源与可信度

| 类型 | 来源 | 可信度 |
|---|---|---|
| 官方原文 | 课程视频字幕、官方 PPT、作业 PDF、课程站 | 一级 |
| 本仓库整理 | 读稿、补遗、深挖、手册、题库 | 二级（基于一级的转述，标了时间戳/页码可回查） |
| 个人编排 | 学习计划、练习设计、卡片配色 | 三级（不能当课程原文引用） |

**已知局限**（诚实说明）：
1. 读稿基于 YouTube 自动字幕，人名术语偶有识别错，已修正明显的并保留英文
2. L04 座谈字幕没有说话人标记，所有稿子一律标"（发言人未明确）"，不猜姓名
3. 课程的判例状态、产品功能、价格都会变，录制于 2026 秋
4. 作业手册是改造版，做的时候以官方原文为准

---

## 许可

- 本仓库原创部分：**CC BY 4.0**（署名即可自由使用、改编、商用）
- Stanford 课程材料：版权归 Stanford 与讲师，本仓库不分发
- 详见 [LICENSE-说明.md](LICENSE-说明.md)

## 致谢

感谢 Stanford CS193T 讲师 Cynthia Bailey 与教学团队把整门课公开。
这门课最难得的地方是它**不吹 AI**——它认真讲 AI 的代价，包括对你自己的代价。
