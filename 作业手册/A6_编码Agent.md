# A6 · Claude Code and Codex

> 官方原文依据：[assignment6-coding-agents.pdf](../_src/pdf/assignment6-coding-agents.pdf)（4页）
> 原版要求：六选一，让编码 Agent 实际改文件并运行，记录失败/意外和指挥者反思。
> 本版改造：不要求订阅 Claude Code/Codex；用本地免费 Ollama 模型与 Aider 完成网站路线，并说明工具不同。
> 标记约定：【PDF 原文】为忠实转述（非逐字引语）；【课程/官方网页】为补充来源；【改造建议/推断】为本版新增。

## 1. 这份作业在训练什么

【PDF 原文要点】新手建有用网站，熟手探索一个新高级功能；理解从自然语言请求到文件变化、运行结果的过程，并亲自判断/检查一部分。

## 2. 原版完整要求（照着 PDF 逐条列，不许漏）

【PDF 原文逐项对应】

1. Part 1：选一两个最喜欢的方向，用约 10 分钟加入共享项目兴趣 slide deck，填姓名/tutorial/兴趣，可加项目和联系方式；同兴趣者交流，持续更新，加入不意味着承诺组队或题目。**无需提交**。
2. Part 2：用 Claude Code 或 Codex 选一个路线，新手选网站，熟手选未试高级功能，关联真实任务，可与期末有关也可无关。开始前决定要做什么、什么算工作正常。必须接触项目文件并运行作品；只在普通聊天获取代码建议**不是同样体验**。
3. Option 1 网站：个人主页/项目/社团/活动页，实际本地运行，再通过对话修改。
4. Option 2 自定义 skill：可复用流程，含指令及模板/参考/脚本等支撑材料；应用到真实任务。
5. Option 3 专家 subagents：分配代码探索/实现/评审等职责，具体任务，安排分工和信息传递，观察人的指挥角色。
6. Option 4 hooks（原文限 Claude Code）：在特定工作节点自动运行规则，如编辑后校验数据或结束前必查，**演示 hook 真的触发**。
7. Option 5 MCP：构建小 server 接本地集合/数据库等信息或行动，用新工具完成具体任务。
8. Option 6 worktrees（原文 Codex，需 Git 项目）：分开对话拥有独立项目副本，对同功能试不同方法；人检查并选保留路线。
9. Part 2 交工具+具体任务、开场提示、短段说明试了什么/做出或改了什么/观察。
10. Part 3：工作中记录出错/意外，预期与实际分别是什么；若似乎全成功，明确一项**尚未检查**的内容。交 **4–6 句**。
11. Part 4：**4–6 句**至少回应一项：必须自己理解/决定什么，何时像建造者/指挥者，别人依赖前要理解/核验/维护什么。
12. 最终三项：探索记录含工具/任务/开场/尝试改变、失败或意外、反思。Nov 1 周日23:59，Week 7 TA 讨论。


### PDF 原文核对底稿（英文逐页；非额外交付）

以下直接从本地官方作业 PDF 提取；保留原文步骤、示例、链接、可选项与提交措辞，便于对照上面的中文改写。抽取不能表达截图，配置界面请打开原 PDF；这里没有将英文底稿当作中文操作说明。

#### assignment6-coding-agents.pdf


**PDF 第 1 页**

```text
Tutorial & Assignment Week 6 — Claude 
Code and Codex 
Goals: Use a coding agent to build something useful or explore an advanced 
feature! 
Due: Submit the indicated portions on Gradescope by Sunday Nov. 1st at 11:59pm, 
and be ready to discuss with your TA during tutorial in Week 7. 
 
Hi all! We will start by meeting classmates with related project interests, then give you time to build with 
Claude Code or Codex. If you already use these tools, choose an advanced feature you haven’t tried 
before. 
Our tech talk will use Piper’s running app to show how a coding agent moves from a request to changes 
in files and a working result. This week, you will try that process yourself and check one part of what you 
made.  
Assignment outline: 
This document is intended to be started in tutorial and completed for homework if necessary. Work 
through it in the order given. 
●​ Meet classmates with related project interests 
●​ Build a website or apply an advanced feature to a concrete task 
●​ Determine what went wrong 
●​ Submit a short account of your exploration and a reflection 
Part 1: Tutorial group work 
Group Activity 1 — Find your mini squad 
Choose your favorite idea (or two!) and spend about 10 minutes adding yourself to our shared 
project-interest slide deck and meeting people with related interests. The deck is organized by broad 
realms, with an “Other / still exploring” slide if you aren’t sure where to start. 
For example: Piper — running and fitness — interested in making Garmin/Strava data more useful — 
open to chatting!
```

**PDF 第 2 页**

```text
Deck: 
 
CS193 Project Squad Finding
 
Add your name, tutorial and something you’re interested in. You may also add a possible project idea and 
your email or preferred contact information. If you see someone in your tutorial adding to the same idea, 
you’re welcome to go talk to them! 
Keep using the deck after tutorial! You can update your idea or reach out to classmates throughout the 
project. Adding your name expresses interest; it does not commit you to an idea or a group. 
 
Deliverable: You don’t need to submit anything for this portion of the assignment. 
Part 2: Individual AI tool work 
Use Claude Code or Codex to try one of the options below. If you’re new to coding agents, start with the 
website option. If you already use them comfortably, choose an advanced feature that is new to you. 
Apply it to something concrete that you would actually find useful; it can relate to your final project, but 
it doesn’t have to. 
 
Before starting, decide: What do you want to make or do, and what would a working result look like? Use 
the tool to work with project files and run what you make. A regular chat that only gives you suggested 
code is not the same experience. 
Option 1 — Build a website 
Beginner; Claude Code or Codex. Choose something you’d like to have: a personal homepage, a project 
site, or a page for a club or event. Use the tool to build it, try running it locally, and make changes through 
conversation. 
Option 2 — Build a custom skill 
Claude Code or Codex. Create a reusable procedure for a task related to your interests. Include 
instructions and supporting materials, such as a template, reference document, or script, then apply it to a 
real task. For example, make a skill for processing activity exports or preparing files in a format your 
project needs. 
Option 3 — Create specialist subagents 
Claude Code or Codex. Design agents with different responsibilities, such as exploring a codebase, 
implementing a feature, and reviewing changes. Give them a concrete task and figure out how to divide 
the work and pass information between them. Pay attention to your role as the conductor of their work. 
Option 4 — Make a rule executable with hooks 
Claude Code. Configure an action that runs automatically at a particular point in the agent’s work. For 
example, validate generated data after an edit or run a required check when Claude tries to finish. Choose 
a rule that matters for your task and demonstrate the hook running.
```

**PDF 第 3 页**

```text
Option 5 — Give your agent a new tool through MCP 
Claude Code or Codex. Build a small Model Context Protocol (MCP) server that connects the agent to 
information or actions relevant to your project, such as querying a database or searching a local 
collection. Use the new tool to accomplish something concrete. 
Option 6 — Explore parallel approaches with worktrees 
Codex; requires a Git project. Give separate agent conversations their own copies of a project, then have 
them pursue different approaches to the same feature. Act as the conductor: inspect the results and decide 
which approach you want to continue. 
 
Deliverable, all copy and pasted into Gradescope:  
1.​ Name the tool and concrete task you chose. 
2.​ Copy and paste your opening prompt. 
3.​ Write a short paragraph explaining what you tried, what you made or changed, and one thing you 
noticed about how the agent worked.  
Part 3: Non-AI tool work 
What went wrong? 
As you work, keep track of something that went wrong or surprised you. What did you expect, and what 
actually happened? We’ll use these examples next week to guide our work on evaluating AI tools. 
Deliverable, in a 4-6 sentence paragraph copied and pasted into Gradescope:  
1.​ Include a failure, unexpected result, or surprise you found while working with your coding agent. 
If everything seemed to work, identify something you have not yet checked. 
Part 4: Reflection — Building and directing 
Write one short paragraph, approximately 4–6 sentences, responding to at least one of the mini questions 
below about what happened when you began using an agent: 
What did you need to understand or decide yourself while the agent worked? When did you feel like the 
builder, and when did you feel like a conductor directing the work? If someone else began relying on 
what you made, what would you want to understand, check, or maintain before feeling comfortable 
sharing it? 
Deliverable: Copy and paste your reflection into Gradescope.
```

**PDF 第 4 页**

```text
Submission 
You should have three items to submit to Gradescope. Be ready to discuss these with your TA next week: 
1.​ Your exploration account, including your tool, task, and opening prompt. Also include what you 
tried/changed. 
2.​ A failure or unexpected result you saw when working with your agent. 
3.​ Your reflection!
```

## 3. 没有 Stanford 账号怎么做

【改造建议】

| 原版需要 | 免费替代 | 说明 |
|---|---|---|
| Claude Code / Codex 订阅或 API | Ollama 本地模型 + Aider（开源） | 不调用收费 API；受本机内存/速度限制 |
| 原厂高级特性 | 主路径选网站，不要求复现六项 | Aider 的普通多轮不等于 subagents/hooks |
| 共享 slide deck | 本地写兴趣和可交流对象 | 无同伴可录一次作品说明 |
| TA/Gradescope | 本地文件、运行证据、三项记录 | 普通聊天代码只算降级练习 |

## 4. 详细执行步骤

【改造建议：约 90–150 分钟】

1. 主路径只做一个离线活动页：标题、三项活动、按关键词筛选。先写验收：不输入显示全部、输入匹配词显示正确项、无匹配显示“暂无结果”。
2. 免费工具安装入口：Ollama 的公开安装包与 Aider 开源包；无调用费，但需联网下载与足够硬件。装好 Python/Git/Ollama 后，在终端验证版本并执行（模型为示例，可按内存选更小本地模型）：

```powershell
ollama --version
git --version
python --version
ollama pull qwen2.5-coder:3b
python -m pip install aider-chat
New-Item -ItemType Directory -Force A6-demo
Set-Location A6-demo
git init
aider --model ollama_chat/qwen2.5-coder:3b
```

3. Ollama 默认需在本机运行，终端执行 `ollama list` 确认模型存在；若 Aider 模型不可见，先用 `ollama run qwen2.5-coder:3b` 做本地问答确认再退出。下载失败/内存不足则改小模型或暂停，不接入收费 API 兜底。首次 Git 提交如缺身份，在此仓库本地配置 name/email，不改全局身份。
4. 在 Aider 输入：

```text
请在当前项目创建离线可打开的index.html，包含样式和少量原生JavaScript。
这是一个读书会活动页，固定三项活动，提供关键词筛选和无结果提示。
不使用外部CDN、不联网、不加入后台。先说明实现方案，再修改文件。
验收：空关键词显示三项；输入“讨论”只显示含该词活动；无匹配显示“暂无结果”。
完成后说明实际改动、你真正执行了哪些检查，以及还需我验证什么。
```

5. 自己在文件管理器双击 index.html，本地打开；测试三项验收，再要求一次具体改动，例如增加清除按钮，重新验证。保存首次版与改后版或 Git diff、对话、终端、截图。只有文件生成成功还不能写“网站能跑”。
6. 若运行失败，把真实错误完整贴回 Agent，请其解释、修改再检查，保留错误前后证据。若全部成功，选未测项写出来，比如键盘操作或手机宽度，不能编失败。
7. 有经验者可按第2节选其他路线，但必须演示该功能实际工作，不能用说明文代替。免费替代工具不支持就改路线，不声称功能等价。
8. 自写失败段及建造/指挥反思各 4–6 句。

## 5. 交付物清单

【PDF 原版三项】探索记录、失败/意外（或未检查项）、反思。

【本版交付】A6-demo/index.html、会话与 diff/运行截图、exploration.md、failure.md、reflection.md。不要求公网部署，也不需要买域名。

## 6. 自检清单

- [ ] 【PDF】六选一，任务与成功定义具体。
- [ ] 【PDF】Agent 真实接触文件，作品已尝试运行并修改。
- [ ] 【PDF】记录失败/意外，或明确尚未验证项。
- [ ] 【PDF】三类记录齐，失败和反思各 4–6 句。
- [ ] 【本版】本地模型路径、版本及真实运行结果有证据；普通聊天模拟标明。

## 7. 这份作业和 L<N> 的对应

主要 L06（vibe coding、治理、评估）和 L05（Agent、工具与指挥）；后接 A7 的失败案例评估。作业 A6 不是要求全用六类工具。

## 8. 常见坑

【PDF 提醒】建议代码不等于真实 Agent 工作；高级功能要落地具体任务；若一切正常可写尚未检查项。

【推断提醒】3B 模型不保证完成复杂项目，先缩小为单文件。下载/安装成功不等于编码链路可用；文件能打开不等于所有交互正确。本版给的是可执行步骤，未在读者机器实测。
