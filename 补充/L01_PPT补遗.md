# L01 · PPT 补遗（字幕稿未覆盖的内容）

> 对应 PPT：L01.pptx，共 52 页。
> 定位：只补字幕及现有读书稿没有完整保留的图中文字、表格单元格、引文出处与冲突；重复的概念解释不重写。页码按 PPT 文件物理顺序，包含隐藏页。
> 核对材料：官方 PPT 原始文本框及内嵌图片、L01 原字幕、L01 读书稿。下列概率是课堂假设示例，不是真实模型评测或投票统计。

## 1. PPT 独有的结构图（转成文字/表格）

### 神经网络图的文字标签与图例（PPT 第20—28页）

现有读书稿已讲过网络机制，这里只复原图上的具体标签：输入框写着 Welcome! Please have a，右端候选列依次为 seat、drink、cookie、snack、省略号（PPT 第20、24页）。原文件第20页自标为构图用隐藏页，不能据此声称课堂另外讲了一段。

| 图中可见标记 | 页面给出的含义 | 页码 |
|---|---|---|
| 圆圈深浅 | 当前输入与节点概念的相关评分 | PPT 第22页 |
| generosity, sharing | 慷慨、分享；本输入的相关程度高 | PPT 第22页 |
| music, entertainment | 音乐、娱乐；本输入的相关程度低 | PPT 第22页 |
| automotive repair, heavy machinery | 汽车修理、重型机械；本输入的相关程度很低 | PPT 第22页 |
| 粗线／细线 | 前层信号对下一节点的权重较大／较小 | PPT 第23页 |
| increasing sophistication (loose trend) | 概念复杂程度增加，但只是宽松趋势 | PPT 第25页 |

图旁的 WARNING 明确限定：概念在训练中出现，并非人工逐个设计；训练后也未必能辨认，即使辨认出来也可能在人的眼中非常不连贯（PPT 第22页）。因此上表是教学图例，不能当成真实模型的节点测绘。

### Attention 图与训练图的页面限定

Attention 对照采用同一句 The teacher said, Welcome! Please have a；无 transformer 的版本把各词排成普通文字，有 transformer 的版本把部分词突出，说明 teacher 相对“拿着饼干或饮料的人”特别重要（PPT 第38—40页）。这套图没有给出 attention 数值矩阵，不能补成定量热力图。

训练／推理总图旁还有文字提取容易忽略的限定：网站 logo 只帮助理解预训练资料的种类，**不构成任何特定模型使用这些网站数据的断言**（PPT 第32页）。这条限定避免把插图误读成数据集清单。

## 2. PPT 独有的表格与数据

只补全口述没有逐项念出的单元格，不重复字幕已经明确说出的商业模型规模数字。

| 给定前缀 | 下一 token | How common | 页码 |
|---|---|---|---|
| Welcome! Please have a | seat／drink／look around／cookie／snack | 60%／30%／5%／3%／2% | PPT 第16—17页 |
| Welcome! Please have | a／some／my | 70%／20%／10% | PPT 第18页 |
| Welcome! Please | have／come／make | 50%／30%／20% | PPT 第19页 |
| Welcome! Please have | a／some／my | 70%／20%／10% | PPT 第19页 |
| Welcome! Please have a | seat／drink／look around／cookie／snack | 70%／20%／10%／3%／2% | PPT 第19页，存在总和错误 |

最后一行忠实保留原页，不应悄悄改成前页的数值。两组相同前缀的表并不一致，详见末节。

任务单特别要求关注的参数量、层数、训练资源和窗口规模，字幕均已有对应说明，故不作为独家发现再展开。定位索引是：参数量见 PPT 第23页，层数见第25页，训练资源见第30页，窗口规模见第42页。其中前两页明确写 is rumored，任何引用都必须保留“传闻”，不能升级为已证实规格。

## 3. PPT 上的确切引用与出处

> “Any sufficiently advanced technology is indistinguishable from magic.”

— Arthur C. Clarke（1968），PPT 第9页。页上未给作品名，不从外部补写。

> “You shall know a word by the company it keeps.”

— J.R. Firth（1957），PPT 第33页。字幕只说二十世纪五十年代，此处补确切标年。

> “60% of the time, it works every time.”

— Anchorman，PPT 第44页。这里的百分比属于电影笑话，不是 AI 成功率；页上未给电影年份或具体角色。

PPT 第38—39页的论文截图还给出完整作者序列：Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Łukasz Kaiser、Illia Polosukhin；题名为 Attention Is All You Need。作者序列来自内嵌图片，不在普通文字提取中；截图这一裁切未显示年份，故不凭常识追加。

电影素材的书目信息也比字幕完整：Short Circuit，导演 John Badham，表演 Ally Sheedy、Tim Blaney，TriStar Pictures（1986），PPT 第30页；The Matrix，导演 Lana Wachowski、Lilly Wachowski，表演 Gloria Foster、Keanu Reeves，Warner Bros.（1999），PPT 第36页。这里只记录出处，不把电影情节作为模型技术证据。

## 4. 课堂互动设计

填空、改变说话场景以及拟人化反思，字幕已经完整覆盖，不再复制整套题。视觉上的补充是三个场景的材料身份：托盘饮料照片、The Matrix 中 Oracle 的场景、Cynthia Bailey 在教室中的照片（PPT 第35—37页；身份与出处另见第52页）。页面没有给这些场景各自的新概率表，因此不能把口述的近似百分比伪装成投票结果。

PPT 第51页将 AI 政策讨论排成三个检查维度：使用程度、特殊情况、执行办法。使用程度从查错字、依据本人提纲生成到全部代写；特殊情况点名 ELLs 和有 dyslexia 等写作障碍的学生；执行包括发现违规、后果与事先警告。字幕已讲相同问题，本节仅保留原页的维度组织，不另造选择题或标准答案。

## 5. 讲师用这些页面讲了什么（补字幕的口语缺漏）

术语替代清单中，PPT 第46页还写了 mirage 与 prediction error；字幕主要展开 confabulation、fact fabrication 与 bull****ting，未逐一读完页面。这两项分别可译作“幻景”和“预测错误”，这里只作为讲师列出的替代用语，不宣布它们已经成为统一术语。

PPT 第22页精确使用 generosity, sharing，补足字幕随口切换成食物、欢迎等概念时容易混掉的原图标签。图例只说明相关性如何用明暗表达，不能据此给节点补上可验证的心理属性。

## 6. 字幕与 PPT 的冲突点

- **cookie 的基准比例**：字幕 [48:33] 回忆为“like a 2%”；PPT 第16—17页写 cookie 3%、snack 2%。引用原始基准表时采用 PPT，口述的场景变化仍只作近似说明。
- **PPT 自身不一致**：PPT 第19页末表合计为105%，而第16—17页同前缀表合计为100%。前者已由原始文本框复核，不能归咎于提取错列。需要合法的示例分布时采用第16—17页，同时保留第19页异常记录，不能拿后者算概率。
- **课程简化并非冲突**：PPT 第16页用“token 通常就是词”，字幕 [14:34] 补充词根和词组情况。这属于口语补充，不据此判定资料相互否定。
