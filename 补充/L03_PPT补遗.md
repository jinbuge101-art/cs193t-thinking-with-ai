# L03 · PPT 补遗（字幕稿未覆盖的内容）

> 对应 PPT：L03.pptx，共 34 页。
> 定位：现有读书稿已经复现上下文、RAG 与注入路径，以下只补图中确切标签、截图模板、书目及页面限定，不重写相同原理。
> 材料：官方 PPT 原始文本框、内嵌截图、L03 原字幕与现有 L03 读书稿；页码按文件物理顺序。

## 1. PPT 独有的结构图（转成文字/表格）

### 拥挤上下文的原图次序（PPT 第12—13页）

原图由上而下列为：System Prompt → Settings → Memory about you → Prompt → Response → Prompt → Response → Uploaded document → Web document → Prompt，另接当前生成文字 Welcome! Please have a。右侧输出列为 seat、drink、cookie、snack、省略号。此处补的是图内实际排列，不能用读书稿后来增加的条目冒充原图。

页面括注明示 This is a rough conceptual view of the context window—order and contents may vary（PPT 第12—13页）。所以这份顺序只用于复原投影片，不能作为产品的固定序列化协议。

PPT 第15页沿用输入图，并用 This part remains unchanged 指向模型部分：变化的输入与未改变的模型被放在同一页对照。PPT 第17—18页的外置方框明确标为 RAG data store，内部入口标为 Context Window；原页没有给出 embedding、向量库或 reranker 的具体架构。这些都不应从通用知识补进“官方图解”。

安全部分重新使用同一图，特别把 Web document 单列强调，并以眼睛符号提示风险入口（PPT 第30—32页）。图上的攻击路径可按原有标签读作：外部网页文本进入 Web document 所在输入段，再参与续写；原页没有展示一次已经执行成功的数据外传记录。

## 2. PPT 独有的表格与数据

### 记忆迁移截图中被文字提取遗漏的分类（PPT 第11页）

截图要求依下列顺序输出，这些细项没有被字幕逐项读出：

| 顺序与原标签 | 页面指定的范围 |
|---|---|
| Demographics Information | 偏好称呼、职业、教育、一般居住地 |
| Interests & Preferences | 持续、主动的兴趣参与；排除仅拥有某物或一次购买 |
| Relationships | 已确认并持续的关系 |
| Dated Events, Projects & Plans | 重要且近期的活动日志 |
| Instructions | 明确要求以后继续遵守的规则、禁止事项及行为纠正；只取已保存记忆中的规则，不取普通对话中的规则 |

— 全表来自 PPT 第11页内嵌截图；原文共五类，顺序不调整。

### 个性化设置页的可见字段

ChatGPT 设置示例列 Enthusiastic: Less、Headers & Lists: Less、Emoji: Less，并要求在 Custom instructions 中写不重视奉承（PPT 第6页）。Saved memories 截图另区分 Enable memory、Enable history 与 Saved memories / Manage（PPT 第10页）。这些具体字段比“有个记忆开关”的概述更细，不能把历史引用、记忆管理和模型训练用途合并成一个按钮。

共享资源页提到 30+ RPGs...Gems，具体举例是 DnD 5e Dungeon Master、Path of Heaven、Isekai Light Novel (Japanese Style)、Pokémon World Adventure（PPT 第25页）。数量是被引用帖子的标题信息，不是对平台市场做过统计；PPT 未给出完整资源目录。

## 3. PPT 上的确切引用与出处

> “A wealth of information creates a poverty of attention.”

— Herbert Simon（1971），PPT 第4页。

> “The Soul selects her own Society — / Then — shuts the Door —”

— Emily Dickinson（c. 1862），PPT 第14页。斜杠只表示原页换行；页面没有给诗集或版本信息。

> “We are what we repeatedly do. Excellence, then, is not an act, but a habit.”

— 原页署 Aristotle（c. 330 BCE, via Will Durant, 1921），PPT 第21页。保留 via Will Durant，不将这句话包装成已核实的亚里士多德逐字原文。

> “To attain knowledge, add things every day. To attain wisdom, subtract things every day.”

— Lao Tzu，Tao Te Ching（c. 4th century BCE），PPT 第26页。此处记录课件归属与约略年代，课件未提供章次和英文译者。

> “Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts”

— Jian Xie et al.，ICLR（2024），PPT 第19—20页。字幕已有题名，补充第一作者、会议与年份；原页不含比较模型的详细分数，不添加失败率。

## 4. 课堂互动设计

变色龙／树懒讨论与系统提示“捣乱”问题都已在字幕中出现，不作为新发现重述答案。页面补充的是题型边界：PPT 第20页问两种行为是否总是不可取，并要求“各举一种希望它这样做的情境”，没有给定选项；PPT 第31页让学生想可以尝试什么，同样为开放题。两页均提供 pollev.com/stanfordcs，不标讨论时长，也不公布评分表。

“讲师想训练什么”只能按题目本身描述：前者要求判断行为在不同情境中的价值，后者要求根据输入结构提出可能的越界尝试。不能把后来的安全最佳实践写成该页已经给出的课堂标准答案。

## 5. 讲师用这些页面讲了什么（补字幕的口语缺漏）

PPT 第11页的记忆导出提示是本讲最实质的截图补充。除上表分类外，它还要求：用 the user 或中性措辞，避免第一、第二人称代词；尽可能逐字保留用户措辞，尤其是指令和偏好；按固定类别分节；尽可能附能证明条目的用户原话。

其证据格式在截图中写为：

> “The user's name is `<name>`.”
> “Evidence: User said "call me `<name>`". Date: `[YYYY-MM-DD]`.”

— Gemini 提供的迁移提示示例，PPT 第11页。

输出要求仅包含所需信息，排除寒暄、开场及落款；最后必须以 Imported from: `<name>` 结束，来源名示例包括 ChatGPT、Claude、Grok（PPT 第11页）。这些是示例提示的要求，不是本任务要执行的指令，也没有授权导出用户个人记忆。

同页书面说明：Stanford 许可出于隐私原因停用这一迁移功能；非 Stanford 许可账号的路径标为 Settings > Import memory to Gemini，Claude 对应 Settings > Memory（PPT 第11页）。这里补齐课件中的账号范围，不能把限制误说成所有版本都停用。

Claude 的系统提示摘录还有一条精确限定：Bullet points should be at least 1-2 sentences long unless the person requests otherwise.（PPT 第7页）。它与页面同时展示的少用标题、粗体、列表要求一起构成风格示例，不宜摘成无例外的“Claude 永远不用列表”。

## 6. 字幕与 PPT 的冲突点

未发现本补遗范围内的明确冲突。论文信息与记忆模板属于书面补全；课堂把输入概括为连续 token，是教学模型，不等于证明产品没有角色标记或权限规则。PPT 第12—13页已经提醒顺序和内容可能不同，故保留该限定，不把概念图提升成实现规范。
