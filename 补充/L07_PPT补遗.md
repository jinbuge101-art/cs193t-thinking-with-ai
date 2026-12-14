# L07 · PPT 补遗（字幕稿未覆盖的内容）

> 对应 PPT：`_src/slides/L07.pptx`，共 34 页；页码按实际顺序。
> 定位：重点补足图片中的用量账单、精确单位、来源署名及字幕冲突；不重述原稿已有的省钱建议和 key 安全流程。
> 核对材料：PPT 文字层、原始内嵌图片、L07 原字幕及 `notes/L07_Token_能耗_APIKey.md`。下列型号、界面和数值均是课程截图记录，不是对当前产品规格的验证。

## 1. PPT 独有的结构图（转成文字/表格）

### 缓存图的两层表示

第 11 页复用 L01 的句子“The teacher said, Welcome! Please have a”，并排展示 transformer 处理前与处理后。后者通过视觉强调 teacher 等上下文相关 token，说明“teacher”相较“端着饼干或饮料的人”会改变下一词预测；缓存保存可复用的处理结果，避免每次从原始文本重新处理（PPT 第 11 页）。

文字版：相同上下文文本 → 首次计算并写入缓存 → 后续重复输入读取缓存结果。图中“保存 after 版本”是讲师的入门类比，未画出完整层级张量或缓存失效规则，不能把图中的字体权重当成缓存实际存储格式。原稿已解释缓存原理，这里补的是原图如何把 L01 与本讲连起来。

### Pirate Translator 的源码证据关系

原稿已还原泄漏流程，这里只补投影片图片的具体定位：页面输入框与按钮对应源码第 54–70 行（PPT 第 29 页）；`const API_KEY` 定义在第 74 行（PPT 第 31 页）；`fetch` 请求在第 81–104 行，目标是 `https://api.anthropic.com/v1/messages`（PPT 第 30–31 页）。图片可见 key 放在 **headers 的 `x-api-key`**，而 JSON body 放 `model`、`max_tokens` 与 `messages`。这一区分在讲师口语概括中容易丢失。

## 2. PPT 独有的表格与数据

### Claude Code 用量报告原值

以下直接读取第 5 页内嵌原图；第 6–14 页重复同一报告并逐项解释。**保留截图的 k/m、大小写、近似符号和金额精度，不把界面缩写扩写为假定的精确 token 总数。**

| Session 字段 | 截图原值（均为 PPT 第 5 页） |
|---|---|
| Total cost | `$28.88` |
| Total duration (API) | `58m 8s` |
| Total duration (wall) | `5h 57m 0s` |
| Total code changes | `2797 lines added, 498 lines removed` |

| Usage by model（PPT 第 5 页） | input | output | cache read | cache write | 金额 |
|---|---|---|---|---|---|
| `claude-haiku-5-5` | `1.2k` | `19` | `0` | `0` | `$0.0001` |
| `claude-opus-5-5` | `31.0k` | `313.5k` | `84.8m` | `749.3k` | `$28.88` |

| Prompt cache (main) 子字段 | 截图原值（均为 PPT 第 5 页） |
|---|---|
| 请求数 | `255 requests` |
| 缓存占输入 | `99% of input tokens from cache` |
| miss | `no misses` |
| rebuild | `1 expected rebuild (compaction or tool-result clearing)` |
| 状态 | `warm (1h TTL, last activity 56m 53s ago)` |

| 其余区块 | 截图原值（均为 PPT 第 5 页） |
|---|---|
| Plugin skill-listing footprint | `vercel`；`4 skills · ~225 tok/turn`；Total `~225 tok/turn` |
| footprint 说明 | 首轮后为 cached input；`Agents and MCP tools not yet counted.` |
| Current session | `6% used`；`Resets 8:50pm (America/Los_Angeles)` |
| 贡献分析口径 | `Approximate · sessions on this machine only`；`Last 24h · shares overlap` |
| 建议项 | `94% Give "general-purpose" subagents a cheaper model` |
| 建议项 | `76% Start fresh when you switch tasks · run /clear` |
| 建议项 | `17% See what fills your context · run /context` |
| Skills % of usage | `/claude-api 2%`；`/done-for-now 1%` |
| Subagents % of usage | `general-purpose 10%` |

这些百分数属于不同界面区块，且截图明确说明 shares overlap，不能直接相加，也不能把建议前的百分数擅自解释成实施后必定节省的比例。总金额与逐模型金额按各自显示精度抄录，不重算或“纠正”尾数。原稿说 listing 为 225 tokens；图片实际保留近似号，并把它归到 vercel 插件的一组 skills（PPT 第 5、12 页）。

### 资源数字及其来源口径

本表仅补原稿缺少的精确量及出处；已记录的模态倍率不再复制。

| 项目 | 页面原值与口径 | 来源及页码 |
|---|---|---|
| Gemini median text prompt | 2025 年；`0.26 mL water`、`0.24 Wh`、`0.03 g CO2e`；约 `9 seconds of TV` | Google 自报，PPT 第 16 页 |
| 长上下文 | `~2.5 Wh at 10,000 input tokens`；`~40 Wh at 100,000 tokens` | Epoch AI，PPT 第 16 页 |
| 图片与视频资源倍率出处 | MIT Technology Review | PPT 第 16 页，仅署名，未给研究标题或链接 |
| reasoning/thinking 倍率出处 | HuggingFace | PPT 第 16 页，仅署名，未给具体论文或完整测量条件 |

第 33 页的民调数字是 `56% of voters`，来源署名 CNBC exit poll；字幕却是 50%，见冲突表。该页其余选举统计在原稿已有，故不重复抄录。本补遗仅确认投影片怎样写，不把课堂新闻转述当成本次独立调查。

## 3. PPT 上的确切引用与出处

> “Je les gère. Je les compte et je les recompte... C’est difficile. Mais je suis un homme sérieux!”
>
> — The Businessman，Antoine de Saint-Exupéry，*Le Petit Prince*（1943），PPT 第 4 页。

> “Mní wičhóni” (“Water is life”)
>
> — Oceti Šakówiŋ（Seven Council Fires）Water Protectors（2016），Standing Rock Resistance，North Dakota；页面注明为口头宣言与集体理念，PPT 第 15 页。

> “A little chair for the Little, Small, Wee Bear; a middle-sized chair for the Middle Bear; and a great chair for the Great, Huge Bear.”
>
> — Robert Southey，“The Story of the Three Bears”（1837），PPT 第 17 页。

模型大小章节借三把椅子提出匹配任务的隐喻，并没有据此指定一个永远最优的型号。Pirate Translator 的创作署名为 Cynthia Bailey with Claude code（PPT 第 34 页）；该页也是演示资产的可追溯来源。

## 4. 课堂互动设计

第 20 页要求给家教系统的不同代理选择 OpenAI 模型并解释理由。图中角色分为输入护栏、教学回复生成、输出护栏；输入违规时返回预写学习提示，输出过度给出代码则退回重写。原稿已说明职责，PPT 额外明确这是“按每个节点选型”的讨论，而不是为整个系统只选一个大模型。页面没有候选型号表、价格表或公布的唯一答案（PPT 第 19–20 页）。

第 22 页把问题带到公司政策问答：生成与审核都接触 RAG，审核需要核对引用是否相关、解释是否准确。值得保留的原页错误是：题干仍问给“three agents”选型，但图里只有生成和输出护栏两个代理（PPT 第 21–22 页）。不应为了让题干自洽补出第三个代理。两题结合训练的是职责复杂度与模型能力匹配，不是“护栏”这个名称必然对应低价模型。

## 5. 讲师用这些页面讲了什么（补字幕的口语缺漏）

第 12 页在 skill overhead 旁说每轮都会把已纳入的说明带入输入；图片进一步限定其统计为 plugin skill-listing，且尚未计入 Agents 和 MCP tools。这能防止把一个局部 footprint 当成全部上下文成本。第 13–14 页的三个建议也不是该报告的三个独立账单项目，而是基于近时用量作出的诊断提示。

第 30 页源码还显示 `anthropic-dangerous-direct-browser-access` 为 `true`，`max_tokens` 为 `1024`，模型字符串为 `claude-opus-5-5`（PPT 第 30 页）。这些只为精确记录课件示例，不能作为当前 SDK、API 版本或产品可用性的接入指南。第 31 页 key 常量自带 FAKEkeyForClassDemo、NotReal、PirateDemoOnly、DoNotUse 等标记；无须复制整串，也可证明这是演示假值。

## 6. 字幕与 PPT 的冲突点

| 核对项 | 字幕 | PPT 与本补遗口径 |
|---|---|---|
| 单次请求用电单位 | [15:17] `0.24 watts of electricity` | 第 16 页为 `0.24 Wh`，采用 Wh；不能把 W 与 Wh 等同 |
| CNBC 民调 | [45:00] 50% | 第 33 页为 56%，转录 PPT 时采用 56%；统计真实性未在本任务外核验 |
| key 放在哪里 | 页面说明把 key 宽泛说成加到 JSON | 第 30–31 页图片为请求 header `x-api-key`，不是 body 字段 |

碳排放与长上下文能耗数值属于 PPT 补充，字幕没有读出并不构成矛盾。截图对 plugin footprint 使用 `~`、而原稿省略近似号，也在本补遗按原显示恢复。
