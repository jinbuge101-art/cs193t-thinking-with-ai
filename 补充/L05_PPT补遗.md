# L05 · PPT 补遗（字幕稿未覆盖的内容）

> 对应 PPT：`_src/slides/L05.pptx`，共 30 页；页码按文件内实际顺序。
> 定位：补足现有字幕读书稿缺少的图中字段、完整清单、出处与练习规格。已讲清的概念不再展开；为满足指定核验项，仅保留必要的原图索引。
> 核对材料：PPT 文字层、内嵌图片、`_src/subs/L05_ho00IesajkY.txt`、`notes/L05_Agent_MCP_安全.md`。本补遗不修改原稿。

## 1. PPT 独有的结构图（转成文字/表格）

### 工具请求的图片字段

PPT 第 7 页的 JSON 是图片，原文字提取文件只留下“JSON EXAMPLE”。下面抄录其中可核验的业务字段；调用标识 `id` 仅起请求识别作用，不影响本例含义，故不复制其随机值。

```json
{
  "type": "tool_use",
  "name": "get_weather",
  "input": {"location": "San Francisco, CA"}
}
```

这是一段**字段摘录**，不是声称原图没有 `id`。原稿已解释 tool call，但没有给出这个位置参数及字段值。第 8、11 页重复使用同一图片，并把它放回连接器流程中。

第 8–11 页可转写为：工具说明及 JSON Schema 进入上下文 → 模型生成工具请求 → Connector manager 识别请求并分发 → 天气服务返回 cold fog → 结果进入上下文 → 模型生成穿 Patagonia fleece 的回答。第 10 页特意补画了一个容易漏听的环节：面向人的回答也经过 manager，但 manager 找不到可识别的指令，所以此次不动作。图上还明确警告，工具说明注入上下文的位置不一定在 system prompt 上方（PPT 第 8 页）。图的排版顺序不能被误读为固定的提示优先级。

### Agent 解剖原图的英文项名索引

原稿已有七项解释，故这里只核对投影片的确切措辞，不重述定义（PPT 第 13 页）：

| 原图项名 | 原图晚餐例子中的核验内容 |
|---|---|
| Goal | a dinner on the calendar that everyone can make |
| Context | who’s on the team, hours of desired restaurant |
| Tools | Calendar connector, Slack connector |
| Permissions | 能否自由检查别人的日历；发消息前是否需批准 |
| Memory | past scheduling preferences |
| Actions | check availability → draft a message → send → receive confirmation/decline，循环 |
| Stopping conditions | 晚餐确认；或尝试 3 次后向人求助（PPT 第 13 页） |

其中 Tools 原图只列 Calendar 与 Slack；原稿中的“或邮件连接器”来自口述扩展，不是图上第三个工具。第 21 页的大象—金鱼图还把“人类审阅最终任务书”画在停止修订之后、实施代理开工之前，避免把文档通过测试与开工许可混为一项。

## 2. PPT 独有的表格与数据

### 连接器分类表的完整条目

原稿只概括机构批准清单，未保留具体分组。下面是本周教程所列环境，不是向读者授予使用许可（全部来自 PPT 第 3 页）。

| 分组 | 投影片列出的服务 |
|---|---|
| Communication & Scheduling | Gmail、Google Calendar、Microsoft Outlook、Microsoft Outlook Calendar、Slack、Microsoft Teams、Zoom |
| Files, Docs & Office Suite | Google Drive、Microsoft OneDrive、Microsoft SharePoint、Microsoft Word、Microsoft Excel、Microsoft PowerPoint |
| Project & Work Management | Airtable、Atlassian（Jira & Confluence）、Avaza、Smartsheet |
| Research & Reference | alphaXiv、bioRxiv、Consensus、Elicit、PubMed、Scite |
| Design, Engineering & Dev | Figma、Autodesk Fusion、GitHub |
| Risk, Data & Business Intelligence | Tableau、Morning Consult、Black Kite、Tines |

任务书的版面分配也比“写详细一些”具体：访谈约 30–40 分钟，产出 4–6 页，其中任务描述 2–3 页、质量 rubric 2–3 页（PPT 第 19 页）。原稿已保留总体页数，这里新增的是投影片对任务与质量标准的对半分配。它是示例工作量，不是页数越多就越可靠的保证。

## 3. PPT 上的确切引用与出处

> “Only connect!”
>
> — E.M. Forster，*Howards End*（1910），PPT 第 4 页。

> “We shall not cease from exploration / And the end of all our exploring / Will be to arrive where we started / And know the place for the first time.”
>
> — T.S. Eliot，“Little Gidding”，*Four Quartets*（1943），PPT 第 14 页；斜线表示原诗换行。

> “You are my creator, but I am your master; obey!”
>
> — Monster，Mary Shelley，*Frankenstein*（1818），PPT 第 22 页。

这些引文分别用于连接器、工作流和代理安全的章节转换，并非模型机制的实验证据。大象与金鱼方法的署名是 **Google Distinguished Engineer Dave Rensin**（PPT 第 18 页），同页正文另误拼作“Resnin”；相邻讲的 PPT L06 第 8 页再次写作 Rensin，可用于交叉校名。

## 4. 课堂互动设计

### 最坏情境题的原始条件

题干要求戴上特别悲观的 CISO 帽子。原稿已经分析风险，下面补的是用来限制讨论的原始任务参数，避免练习时擅自替代理加上保护措施（PPT 第 24–27 页）。

| 场景 | 原始权限和过程 | 停止条件 |
|---|---|---|
| 宿舍漏水报修 | Phone photos + Outlook；可查看全部照片并发邮件；找图、识别问题、拟信、发送、监测回复 | 收到维修完成确认；或 24 小时无回应就求助（PPT 第 24、27 页） |
| 求职助理 | LinkedIn + Web search；可读、写、发送消息；搜索招聘公司后直接组织并发送回复 | 运行一个月（PPT 第 25、27 页） |
| 磁盘清理 | 目标目录 Downloads，处理至少 6 个月未动文件；却允许读和永久删除笔记本任意文件；从最旧文件开始 | 总占用降至目标以下（PPT 第 26、27 页） |

第 27 页要求选一个场景提交开放回答，没有给选择题选项或标准答案。第 29 页要求把坏结果放进 severity × likelihood 矩阵，再解释评分因素，特别说明不可逆性是否主导严重性。图的文字版是：横轴从低发生可能性到高发生可能性，纵向区分低严重性与高严重性；页上没有数值刻度、阈值或算分公式（PPT 第 29 页）。训练重点是论证分类依据，不能从图中读出一个不存在的精确概率。

## 5. 讲师用这些页面讲了什么（补字幕的口语缺漏）

第 6、16 页把同一封批评同事的邮件并排放在不同委派流程里。它们不是三个不同产品的比较，而是同一任务中人工检查节点的移动；图中文字中的“Check revision”和“Send”是否仍由人完成，决定谁拥有最后控制权。这一视觉对照比只记“接入连接器更方便”更适合用来检查自己的流程。

本次核对未在这份 PPT 找到专门的 **prompt injection 攻击路径图**。第 25 页提供了招聘消息与网页搜索这两个入口，注入风险的具体讲解见字幕；不能把根据口述归纳的攻击链标为原图。类似地，第 11 页是 MCP 的教学示意，没有展开 host/client/server 的完整协议架构、认证、传输或生命周期。

第 29 页把 likelihood 的不确定性直接写在矩阵旁：技术较新、缺少历史数据，而且神经网络具有概率性与黑箱性质，发生可能性的判断至多往往是 educated guess。它限制的是评估精度，不能被理解成不用分析风险。

## 6. 字幕与 PPT 的冲突点

| 位置 | 字幕或原稿 | PPT 核验结果与采用口径 |
|---|---|---|
| 方法作者姓名 | 字幕 [29:52]、原稿写 Dave Resnick | PPT 第 18 页写 Dave Rensin；另有 Resnin 排字错误。补遗采用 Rensin，并保留差异说明 |
| 报修停止条件 | 原稿有“安排或完成维修”的宽化表述 | PPT 第 24、27 页明确为 work completed；转录原题时采用“维修完成” |

其余抽查项未发现实质冲突。字幕增加邮件、注入案例等解释属于口述扩展；未出现在投影片上不等于相互矛盾。
