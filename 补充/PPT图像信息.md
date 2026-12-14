# PPT 图像信息（只能从图里拿到的内容）

> 方法：9 份 PPT，共 292 页；167 张原始图片逐张放大至长边至少 3000px，Tesseract 5.2.0 / eng，psm11 与 psm6 各一次。关键框架另用灰度、长边 3600px、psm11/6/4 复核。
> 统计：扫描 **167/167** 张，正式收录 **24** 张有效文字图；另列 **7** 张短文本/需人工看图记录；其余 **136** 张无效图逐一列明。
> 169 个输入文件中，L06__image2_big.png 与 L06__image33_big.png 是放大副本，不重复计数。每张原图独立成条；同图重复页仅合列页号。
> 全部图片均看过缩略图；关键定义直接看原图。有效图需能辨认超过 20 个正常英文单词；Tesseract 的 confident_words 只是筛选线索，纹理误读不算英文，短图不靠界面杂字凑阈值。
> 可信度：关键表格中经直接看图并获多模式支持的读数为高；普通长截图主体为中；遮挡、断边、冲突字符为低/不确定。不是统计准确率，不保证所有文字已完整识出。
> OCR 原样保留错字与断行；“人工判读”与原文分开。所有模式全文、TSV 词级置信分、stderr、图像哈希和映射证据在 [manifest.json](evidence/manifest.json) 与 [raw/](evidence/raw/)。报告内可展开查看有效图每次输出。
> 证据重建说明：链接指向从原图重新生成的 OCR 文件。正文保留全部 73 段旧摘录，其中 71 段与重跑结果一致。L01 第 32 页神经网络图的两处裁剪缺少原坐标，重跑文本有差异，清单同时保留旧摘录与新坐标。
> “图像信息”指像素提取来源，不断言每个词均未在字幕或其他页出现。每条附 PPT 文字相似度线索，仅用于查重定位，不能用其补写图中文字。

## 扫描范围与页码依据

| PPT | 页数 | 原图数 |
|---|---:|---:|
| L01.pptx | 52 | 34 |
| L02.pptx | 40 | 20 |
| L03.pptx | 34 | 18 |
| L04.pptx | 5 | 8 |
| L05.pptx | 30 | 13 |
| L06.pptx | 41 | 25 |
| L07.pptx | 34 | 16 |
| L08.pptx | 27 | 14 |
| L09.pptx | 29 | 19 |

普通页码由 slideN.xml 的实际 a:blip/r:embed，连接对应 slideN.xml.rels 的 rId → media 反查；背景图另追踪 slide → layout → master 引用链，并明确标注继承。继承引用不等于每页最终可见（可能被覆盖）。页号是 PPT 的 slideN 序号。GIF 仅 OCR 首帧，记录为影视动图；未声称扫描全部动画帧。

## 1. 结构图与框架图（最有价值）

### L06 · NIST AI Risk Management Framework 四功能

- 出处：**L06.pptx / slide 18, 19, 20, 21, 22 / L06__image33.png**。
- 原图：[打开](../_src/slides/media/L06__image33.png)；尺寸 468×406。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：关键定义已以原图和多模式复核。Map 是 recognized，不是 established。Govern 在初次 psm11 中读为 management its，灰度 psm11 为 management ts，psm6/4 为 management is；属于 OCR 不确定，人工看图确认 is。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：acted, analyzed, assessed, cultivated, impact, inal, manage, ona, prioritized, projected, risks, upon。


人工看图判读（整理断行，非 OCR 原样）：

| 功能 | 图中定义 |
|---|---|
| Map | Context is recognized and risks related to context are identified |
| Measure | Identified risks are assessed, analyzed, or tracked |
| Manage | Risks are prioritized and acted upon based on a projected impact |
| Govern | A culture of risk management is cultivated and present |

出处：PPT 标注 NIST AI Risk Management Framework, p.20, U.S. Department of Commerce, 2023。图实际复用于 slide18–22。对应讲解：slide19 的影响/对象/数据反思对应 Map；slide20 监测设计对应 Measure；slide21 缓解行动对应 Manage；slide22 组织风险文化对应 Govern。这一对应关系来自同页文字；上述四条简短定义来自图片。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image33__psm11.txt)

```text
@)

“7

Measure

Map

Context is

Identified risks

recognized and risks

are assessed,

related to context

a

analyzed, or

are identified

tracked

inal

Govern

A culture of risk

management its

cultivated and

present

Manage

Risks are prioritized

and acted upon

based ona

projected impact
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image33__psm6.txt)

```text
Map Measure
Context is Identified risks
recognized and risks are assessed,
related to context : analyzed, or
are identified a tracked
th
Govern
A culture of risk
management is
cultivated and
present
Manage
Risks are prioritized
and acted upon
based ona
projected impact
```

</details>

<details><summary>OCR 原文：gray · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image33__gray_psm11.txt)

```text
@)

“

Map

Measure

Context is

identified risks

recognized and risks

are assessed,

related to context

-

analyzed, or

are identified

tracked

it

Govern

A culture of risk

management ts

cultivated and

present

Manage

Risks are prioritized

and acted upon

based ona

projected impact
```

</details>

<details><summary>OCR 原文：gray · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image33__gray_psm6.txt)

```text
Map Measure
Context is Identified risks
recognized and risks are assessed,
related to context . analyzed, or
are identified a tracked
nfitil
Govern
A culture of risk
management is
cultivated and
present
Manage
Risks are prioritized
and acted upon
based ona
projected impact
```

</details>

<details><summary>OCR 原文：gray · psm 4</summary>

原始文件：[打开](evidence/raw/L06__image33__gray_psm4.txt)

```text
Measure

Identified risks
are assessed,
= analyzed, or
tracked

Map
Context is
recognized and risks
related to context
are identified
Le

Govern

A culture of risk

management is

cultivated and
present

Manage
Risks are prioritized
and acted upon
based ona
projected impact
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `@) “7` ↔ psm6 `Map`；psm11 `Map` ↔ psm6 ``；psm11 `a` ↔ psm6 `:`。

### L08 · Bloom 六层级与动作词

- 出处：**L08.pptx / slide 7, 8, 9, 10 / L08__image6.png**。
- 原图：[打开](../_src/slides/media/L08__image6.png)；尺寸 960×531。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：原彩色 OCR 丢失顶层 create 和底层 remember；灰度补跑恢复。以从下到上 remember → understand → apply → analyze → evaluate → create 排列。完整定义和动作词见人工看图表；灰度各模式仍有拆词与标点差异。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：among, appraise, argue, classify, compare, connections, contrast, critique, decision, describe, differentiate, discuss。


人工看图判读（六层由低到高；动作词来自原图）：

| 层级 | 图中定义 | 图中动作词 |
|---|---|---|
| remember | Recall facts and basic concepts | define, duplicate, list, memorize, repeat, state |
| understand | Explain ideas or concepts | classify, describe, discuss, explain, identify, locate, recognize, report, select, translate |
| apply | Use information in new situations | execute, implement, solve, use, demonstrate, interpret, operate, schedule, sketch |
| analyze | Draw connections among ideas | differentiate, organize, relate, compare, contrast, distinguish, examine, experiment, question, test |
| evaluate | Justify a stand or decision | appraise, argue, defend, judge, select, support, value, critique, weigh |
| create | Produce new or original work | design, assemble, construct, develop, formulate, investigate, write, present |

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L08__image6__psm11.txt)

```text
bo EEE

Justify a stand or decision

appraise, argue, defend, judge, select, support, value,

evaluate

critique, weigh

Draw connections among ideas

differentiate, organize, relate, compare, contrast,

distinguish, examine, experiment, question, test

analyze

Use i

lation in ne

Uu.

Of)

, Imp

Monstrat

orate,

ul

ite) 8

interpret

Explain ideas or concepts

classify, describe, discuss, explain, identify,

understand

locate, recognize, report, select, translate
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L08__image6__psm6.txt)

```text
Justify a stand or decision
appraise, argue, defend, judge, select, support, value,
eval U ate critique, weigh
Draw connections among ideas
differentiate, organize, relate, compare, contrast,
an al Ze distinguish, examine, experiment, question, test
Use information in new situations
execute, imp! ement, solve, use, demonstrate,
Pe) e ) ‘) V interpret, operate, schedule, sketch
Explain ideas or concepts
classify, describe, discuss, explain, identify,
un derstand locate, recognize, report, select, translate
```

</details>

<details><summary>OCR 原文：gray · psm 11</summary>

原始文件：[打开](evidence/raw/L08__image6__gray_psm11.txt)

```text
Produce new or original work

design, assemble, construct, develop, formulate, investigate,

write, present

create

Justify a stand or decision

appraise, argue, defend, judge, select, support, value,

evaluate

critique, weigh

Draw connections among ideas

differentiate, organize, relate, compare, contrast

distinguish, examine, experiment, question, test

analyze

Use information in new situations

execute, implement, solve, use, demonstrate,

interpret, operate, schedule, sketch

apply

Explain ideas or concepts

classify, describe, discuss, explain, identify,

locate, recognize, report, select, translate

understand

Recall facts and basic concepts

define, duplicate, list, memorize,

repeat, state

remember
```

</details>

<details><summary>OCR 原文：gray · psm 6</summary>

原始文件：[打开](evidence/raw/L08__image6__gray_psm6.txt)

```text
Produce new or original work
design, assemble, construct, develop, formulate, investigate,
write, present
create
Justify a stand or decision
appraise, argue, defend, judge, select, support, value,
eval uate critique, weigh
Draw connections among ideas
differentiate, organize, relate, compare, contrast,
analyze distinguish, examine, experiment, question, test
A 4 Use information in new situations
ia 4 execute, implement, solve, use, demonstrate,
a apply Y interpret, operate, schedule, sketch
Explain ideas or concepts
Classify, describe, discuss, explain, identify,
U nderstand locate, recognize, report, select, translate
y . Recall facts and basic concepts
dj q define, duplicate, list, memorize,
d remem ber WHE ‘epeat, state
```

</details>

<details><summary>OCR 原文：gray · psm 4</summary>

原始文件：[打开](evidence/raw/L08__image6__gray_psm4.txt)

```text
Produce new or original work
design, assemble, construct, develop, formulate, investigate,

C reate write, present

Justify a stand or decision
appraise, argue, defend, judge, select, support, value,

evaluate critique, welgt

Draw connections among ideas
differentiate, organize, relate, compare, contrast,

analyze distinguish, examine, experiment, question, test

Use information in new situations
4 execute, implement, solve, use, demonstrate,
apply ¥ interpret, operate, schedule, sketch

Explain ideas or concepts
Classify, describe, discuss, explain, identify,

U nderstand locate, recognize, report, select, translate

Recall facts and basic concepts
define, duplicate, list, memorize,

remem ) er Y repeat, state
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `bo EEE` ↔ psm6 ``；psm11 `evaluate` ↔ psm6 `eval U ate`；psm11 `` ↔ psm6 `an al Ze`。

### L09 · NVIDIA Blackwell Ultra GPU 结构与规格

- 出处：**L09.pptx / slide 4 / L09__image14.png**。
- 原图：[打开](../_src/slides/media/L09__image14.png)；尺寸 2048×1333。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：彩色文字在第一轮大量漏读；灰度 psm11/6/4 恢复主要规格，且已直接看原图确认。仅转录图上营销规格，星号对应脚注未出现在本图，不自行解释。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：aera, bandwidth, cache, cluster, coherent, confidential, cores, cpu, cyererpe, dense, die, gpc。


人工看图判读（灰度补跑交叉核对）：

| 图上部件 / 规格 | 原图读数 |
|---|---|
| CPU Host Interface | x16 PCIe Gen 6; 256 GB/s |
| High Bandwidth Interface Die-to-Die | 10TB/s |
| 计算单元 | 160 SMs per GPU: 640 Tensor Cores* |
| 算力 | 15 PetaFLOPS Dense NVFP4 |
| NVLink v5 | 1,800 GB/s to NVLink Switch |
| NVLink-C2C | 900GB/s Coherent CPU-GPU Interface |
| 显存 | 288GB HBM3E Memory* (12-Hi Stacks, Up to 8 TB/s) |
| Confidential Computing | TEE-I/O Capable |

图内还标 HBM CTRL、GRAPHICS PROCESSOR CLUSTER (GPC)、L2 CACHE、GIGATHREAD ENGINE WITH MIG CONTROL、NV DEC。原始 OCR 中部分内容漏失或串行；星号不作推断。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image14__psm11.txt)

```text
NVIDIA Blackwell Ultra GPU

x16 PCle

High Bandwidth Interface

SMs per GPU

Tensor Cores*

CPU Host Interface

Die-to-Die

Dense

Py cyererpe ol aera

GRAPHICS

GRAPHICS

GRAPHICS

GRAPHICS

PROCESSOR

L2

PROCESSOR

PROCESSOR

PROCESSOR

CLUSTER

CACHE

CLUSTER

CLUSTER

CLUSTER

NVLink v5

(GPC)

(GPC)

(GPC)

(GPC)

NVLink-C2C

to

Coherent

CPU-GPU Interface

z

NV

nt :

LINK

C2C

GRAPHICS

GRAPHICS

GRAPHICS

GRAPHICS

PROCESSOR

L2

PROCESSOR

PROCESSOR

L2

PROCESSOR

CLUSTER

CACHE

CLUSTER

CLUSTER

CACHE

CLUSTER

(GPC)

(GPC)

(GPC)

(GPC)

Confidential Computing

HBM3E Memory

(12-Hi Stacks, Up to

)
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image14__psm6.txt)

```text
NVIDIA Blackwell Ultra GPU
x16 PCle High Bandwidth Interface SMs per GPU: Tensor Cores*
CPU Host Interface Die-to-Die Dense
vy UM UMS AL fogs ja Nes |S mM oMMNONESTUNNNNND GEGEN MMMETOTUONNEOROED
Ea HBM CTRL HBM:CTRL HBM-CTRE HBM'CTRL r4|
GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROGESSOR L2 PROCESSOR PROCESSOR L2 PROCESSOR
CLUSTER CACHE CLUSTER CLUSTER CACHE CLUSTER
NVLink v5 (GRC) (SRe) ae (GEE) NVLink-C2C
to Coherent
CPU-GPU Interface
y ail | 4 NV
LINK >=
) C2C
GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROCESSOR L2 PROCESSOR PROCESSOR L2 PROCESSOR
GLUSTER CACHE CLUSTER CLUSTER CACHE CLUSTER
(GPC) (GPC) (GPC) (GPC)
HBM CTRL HBM CTRL HBM CTRL HBM CTRL
Confidential Computing HBM3E Memory*
(12-Hi Stacks, Up to )
```

</details>

<details><summary>OCR 原文：gray · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image14__gray_psm11.txt)

```text
NVIDIA Blackwell Ultra GPU

x16 PCle Gen 6

High Bandwidth Interface

256 GB/s CPU Host Interface

10TB/s Die-to-Die

160 SMs per GPU: 640 Tensor Cores*

15 PetaFLOPS Dense NVFP4

PCIE

HBM CTRL

HBM CTRL

HBM CTRL

GEN

GRAPHICS

GRAPHICS

GRAPHICS

GRAPHICS

PROCESSOR

PROCESSOR

PROCESSOR

PROCESSOR

CLUSTER

CLUSTER

CLUSTER

CLUSTER

NVLink v5

(GPC)

(GPC)

(GPC)

(GPC)

NVLink-C2C

1,800 GB/s to

900GB/s Coherent

NVLink Switch

CPU-GPU Interface

NV

NV

NV

LINK

DEC}

LINK

C2C

GRAPHICS

GRAPHICS

GRAPHICS

GRAPHICS

PROCESSOR

L2

PROCESSOR

PROCESSOR

L2

PROCESSOR

CLUSTER

CACHE

CLUSTER

CLUSTER

CACHE

CLUSTER

(GPC)

(GPC)

(GPC)

(GPC)

HBM CTRL

Confidential Computing

288GB HBM3E Memory*

TEE-I/O Capable

(12-Hi Stacks, Up to 8 TB/s)
```

</details>

<details><summary>OCR 原文：gray · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image14__gray_psm6.txt)

```text
NVIDIA Blackwell Ultra GPU
x16 PCle Gen 6 High Bandwidth Interface 160 SMs per GPU: 640 Tensor Cores*
256 GB/s CPU Host Interface 10TB/s Die-to-Die 15 PetaFLOPS Dense NVFP4
)
PGIE HBM CTRL HBM CTRL HBM CTRL HBM CTRL
GEN
)
GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROCESSOR L2 PROCESSOR PROCESSOR L2 PROCESSOR
CLUSTER CACHE CLUSTER CLUSTER CACHE CLUSTER
NVLink v5 Aas Ss.) me iS) NVLink-C2C
1,800 GB/s to 900GB/s Coherent
NVLink Switch CPU-GPU Interface
z NV
LINK >=
@ C2C
GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROCESSOR L2 PROCESSOR PROCESSOR L2 PROCESSOR
CLUSTER CACHE CLUSTER CLUSTER CACHE CLUSTER
(GPC) (GPC) (GPC) (GPC)
HBM CTRL HBM CTRL HBM CTRL HBM CTRL
Confidential Computing 288GB HBM3E Memory*
TEE-I/O Capable (12-Hi Stacks, Up to 8 TB/s)
```

</details>

<details><summary>OCR 原文：gray · psm 4</summary>

原始文件：[打开](evidence/raw/L09__image14__gray_psm4.txt)

```text
NVIDIA Blackwell Ultra GPU

x16 PCle Gen 6 High Bandwidth Interface 160 SMs per GPU: 640 Tensor Cores*
256 GB/s CPU Host Interface 10TB/s Die-to-Die 15 PetaFLOPS Dense NVFP4

HBM CTRL HBM'CTRL HBM'CTRL
GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROCESSOR L2 PROCESSOR PROCESSOR L2 PROCESSOR
CLUSTER CACHE CLUSTER CLUSTER CACHE CLUSTER
NVLink v5 (GRC) [pn (Gee) (GES) NVLink-C2C
1,800 GB/s to 900GB/s Coherent
NVLink Switch CPU-GPU Interface

mil
GIGATHREAD; ENGINE WITH:MIG: CONTROL ae “ = GIGATHREAD ENGINE WITH. MIG:\CONTROL
>
w

GRAPHICS GRAPHICS GRAPHICS GRAPHICS
PROCESSOR PROCESSOR PROCESSOR PROCESSOR
CLUSTER CLUSTER CLUSTER CLUSTER
(GPC) (GPC) (GPC) (GPC)

HBM CTRL HBM CTRL HBM CTRL HBM CTRL

Confidential Computing 288GB HBM3E Memory*
TEE-I/O Capable (12-Hi Stacks, Up to 8 TB/s)
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `GPU` ↔ psm6 `GPU:`；psm11 `Py cyererpe ol aera` ↔ psm6 `vy UM UMS AL fogs ja Nes |S mM oMMNONESTUNNNNND GEGEN MMMETOTUONNEOROED Ea HBM CTRL HBM:CTRL HBM-CTRE HBM'CTRL r4|`；psm11 `PROCESSOR` ↔ psm6 `PROGESSOR`。

## 2. 表格与数据图

### L07 · Claude Code 用量面板

- 出处：**L07.pptx / slide 5, 6, 7, 8, 9, 10, 12, 13, 14 / L07__image21.png**。
- 原图：[打开](../_src/slides/media/L07__image21.png)；尺寸 2048×1168。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：核心数字：Total cost $28.88；API 58m 8s；代码增加 2797 行、删除 498 行；Opus 输入 31.0k、输出 313.5k、cache read 84.8m、cache write 749.3k；Prompt cache 255 requests，99% input tokens from cache。wall 时长末位被识为 Qs，需看图确认。94%/76%/17% 是界面所列可重叠项目，不相加为 100%。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：activity, ago, america, angeles, approximate, cached, changes, clear, clearing, compaction, config, contributing。


人工看原图确认：Total duration (wall) 为 **5h 57m 0s**，OCR 的 Qs 是数字 0s 的错读。Haiku 行是 0 cache read、0 cache write ($0.0001)，Opus 输入为 31.0k；原 OCR 的 @/31.@k 都是错读。面板数值属于课堂截图的一次会话，不代表产品固定价格或当前用量。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L07__image21__psm11.txt)

```text
Settings

Status

Config [TEER stats

Session

Total

cost:

$28.88

Total

duration (API):

58m 8s

Total

duration (wall):

5h 57m Qs

Total

code changes:

2797 lines added, 498 lines removed

Usage

by model:

claude-haiku-5-5:

1.2k input, 19 output, @ cache read, @ cache write ($0@.0001)

claude-opus-5-5:

31.0k input, 313.5k output, 84.8m cache read, 749.3k cache write ($28.88)

no misses

Prompt cache (main):

255 requests

99% of input tokens from cache

1 expected rebuild (compaction or tool-result clearing)

warm (1h TTL, last

activity 56m 53s ago)

Plugin skill-listing footprint

What each plugin's skill descriptions add to the system prompt (cached input after the first turn). Agents and MCP tools not yet counted.

vercel

4 skills

~225 tok/turn

Total

~225 tok/turn

Current session

6% used

Resets 8:50pm (America/Los_Angeles)

What's contributing to your usage?

Approximate

sessions on this machine only

Last 24h

shares overlap

94% Give "general-purpose" subagents a cheaper model

76% Start fresh when you switch tasks

run /clear

17% See what fills your context

run /context

Skills

% of usage

/claude-api

2%

/done-for-now

1%

Subagents

% of usage

10%

general-purpose

f to fix 1 of 3

d to day

w to week
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L07__image21__psm6.txt)

```text
Settings Status Config [TEEPE stats

Session

Total cost: $28.88

Total duration (API): 58m 8s

Total duration (wall): 5h 57m Qs

Total code changes: 2797 lines added, 498 lines removed

Usage by model:
claude-haiku-5-5: 1.2k input, 19 output, @ cache read, @ cache write ($0.0001)
claude-opus-5-5: 31.@k input, 313.5k output, 84.8m cache read, 749.3k cache write ($28.88)

Prompt cache (main): 255 requests - 99% of input tokens from cache - no misses - 1 expected rebuild (compaction or tool-result clearing) - warm (1h TTL, last

activity 56m 53s ago)

Plugin skill-listing footprint

What each plugin's skill descriptions add to the system prompt (cached input after the first turn). Agents and MCP tools not yet counted.

vercel 4 skills - ~225 tok/turn

Total ~225 tok/turn

Current session

nnn 6% used

Resets 8:50pm (America/Los_Angeles)

What's contributing to your usage?

Approximate - sessions on this machine only

Last 24h - shares overlap

94% Give "general-purpose" subagents a cheaper model

76% Start fresh when you switch tasks - run /clear

17% See what fills your context - run /context

Skills % of usage

/claude-api 2%

/done-for-now 1%

Subagents % of usage

general-purpose 10%

f to fix 1 of 3 - d to day - w to week
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `[TEER` ↔ psm6 `[TEEPE`；psm11 `($0@.0001)` ↔ psm6 `($0.0001)`；psm11 `31.0k` ↔ psm6 `31.@k`。

### L08 · Nutrition Facts 双列营养标签

- 出处：**L08.pptx / slide 24, 25, 26 / L08__image14.png**。
- 原图：[打开](../_src/slides/media/L08__image14.png)；尺寸 387×578。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：每包装 3 份，份量 3 pretzels (28g)；每份/每包装 Calories 110/330，Sodium 400mg/1200mg，Total Carb. 23g/69g，Protein 3g/9g。Dietary Fiber：psm11=2g、psm6=29g，OCR 不确定；不能把 29g 当成可靠数值。Potassium 百分比及 Total Fat 单位也有 OCR 差异。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：added, calcium, calonies, calories, carb, cholesterol, container, contributes, daily, day, diet, dietary。


人工看原图确认（每份 / 每包装；不替换上述 OCR 原文）：

| 项目 | 每份 | 每包装 |
|---|---|---|
| Calories | 110 | 330 |
| Total Fat | 0.5g / 1% | 1.5g / 3% |
| Sodium | 400mg / 17% | 1200mg / 52% |
| Total Carb. | 23g / 8% | 69g / 24% |
| Dietary Fiber | 2g / 7% | 6g / 21% |
| Total Sugars | <1g | 3g |
| Protein | 3g | 9g |
| Calcium | 10mg / 0% | 30mg / 2% |
| Iron | 1.2mg / 6% | 3.6mg / 18% |
| Potassium | 90mg / 0% | 270mg / 5% |

冲突裁定：Dietary Fiber 的 29g 是 OCR 错读，原图清楚显示 2g；Potassium 整包为 270mg / 5%；Total Fat 单位是 g，非数字 9。图脚注以 2,000 calories/day 为一般营养建议基准。以上只解释示例标签，不作饮食建议。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L08__image14__psm11.txt)

```text
Nutrition Facts

3 servings per container

Serving size

3 pretzels (28g)

Per container

Per serving

Calories

110 330

% DV*

% Dv*

Total Fat

1%

3%

0.5g

1.59

Saturated Fat

Og

0%

Og

0%

Trans Fat

Og

Og

Cholesterol

Omg

0%

Omg

0%

Sodium

400mg

17%

1200mg 52%

Total Carb.

23g

8%

69g

24%

Dietary Fiber

2g

7%

6g

21%

Total Sugars

<ig

3g

Incl. Added Sugars

Og

0%

Og

0%

Protein

3g

9g

ME EE ee

Vitamin D

Omcg

0% | Omcg

%

Calcium

2%

10mg

0% 30mg

lron

1.2mg

6% | 3.6mg

18%

Potassium

9%

90mg

0% 2/0mg

* The % Daily Value (DV) tells you how much a nutrient in a serving of

food contributes to a daily diet. 2,000 calonies a day is used for general

nutrition advice.
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L08__image14__psm6.txt)

```text
Nutrition Facts
3 servings per container
Serving size 3 pretzels (28g)
po
Per serving Per container
Calories 110 330
% DV* % DV*
Total Fat 0.59 1% | 1.59 3%
Saturated Fat Og 0% | 0g 0%
Trans Fat Og Og
Cholesterol Omg 0% Omg 0%
Sodium 400mg 17% }1200mg 52%
Total Carb. 23g 8% | 69g 24%
Dietary Fiber 29g 7% 6g 21%
Total Sugars <ig 3g
Incl. Added Sugars Og 0% Og 0%
Protein 3g 9g
ME, EE
Vitamin D Omcg 0% Omcg 0%
Calcium 10mg 0% 30mg 2%
Iron 1.2mg 6% | 3.6mg 18%
Potassium 90mg 0% 2/0mg 5%
eee
* The % Daily Value (DV) tells you how much a nutrient in a serving of
food contributes to a daily diet. 2,000 calonies a day is used for general
nutrition advice.
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `po Per serving`；psm11 `Per serving` ↔ psm6 ``；psm11 `Dv*` ↔ psm6 `DV*`。

### L09 · Tilden / Wildcat Canyon 地图与图例

- 出处：**L09.pptx / slide 8 / L09__image11.png**。
- 原图：[打开](../_src/slides/media/L09__image11.png)；尺寸 748×510。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨 WILDCAT CANYON REGIONAL PARK、TILDEN NATURE AREA、TILDEN REGIONAL PARK；图例包括铺装/非铺装步道、Hiker-Only Trail、Stream、停车、饮水、紧急电话、野餐和营地。地名、距离与线路文字错读很多，不据此生成导航或距离表。出处在 L09 最后 credits 页标为 East Bay Regional Park District。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：accessible, ada, adds, aere, aes, aksers, anza, arco, ares, atte, awe, aye。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image11__psm11.txt)

```text
‘

~~)

Patio

1.3 miles to Son IA

m Rood £

CBO lend, DAMUD Tred Use Peret

>

and San Pablo

wnee’**s

Nimitz

fequiedt eberad comveceation

adds,

Reservoir,

~

-

=— .,

~y Ares

Poy

~

Pi

Kes

17¥

a

oot

oe

‘.

WILDCAT CANYON

>

“Us

Xe

‘e

aN

REGIONAL PARK

—

Pic

Pp PF

Ninite Way

-

dae

East Bay skyline 8

a ee

‘2

th >

ooceg

oo. "ON

-

MAP KEY

ROTARY

Trail

=

GROVE —/ *

os

a

No Dog! in Tider Natere Arco eecept

Aksers Meri Area

on hast on Miretz Way and inCorap

%

- —-

Paved Trail: Hiker, Biker, Horse

awe

“e

~ &

———-= Unpaved Trait Hiker, Biker, Horse

=

e/

7

oF

re

an e

wt

“

———

Hiker, Horse

Wy,

"2D

7

teen eenee

Hiker-Only Trail

set

@

ae

‘tae

e ' >

+?

¥

2

-7

fe

Ea

Stream

lay

ert

cai

)

ee ay

”

Symbols on Trail Denote

tee

.

TILDEN.

yy 2

“jar Skyline Naticnal Trail, Bay Area

~~ °,

nd

Ridge Trail, Anza Trail

NATURE

oss

eee

TILDEN

‘

a

20

~ Mileage Between Points

*-.

*

AREA

U

;

REGIONAL

» »

-?

ed

weere®

tenes

-

ADA Accessible

"69>

PARK

aw

Visitor Center

4)

Samm

. ; Separate map available.

P| Parking

fae

atte

=“

i

-

R

“GROUP CANE

a

\

\.

EB} eu: stop

yy

A

eo / Dome

\

OD restroom

-

.

Shiver 1Oe™

*

o

.

ge

*

i

sae

ee rt ae

eS,

=!

ay

[¥] drinking water

*

cme

Horse Water

miles to

TE:

~~

So

”"

**

Lake

*

o*

Tra! ..

et

BLUE GUMS

a,”

——

Z_

(4 Emergency Phone

se AS

aes

Be

2:

bial information Panel

Fae”

|

aye] 0

sraill) )

=*

mi.

ete

N/A:

“MEADOWS

- —_

23 Peeee*** A

——

oe

Pele)

=“AR

¥

Playground

Oy

r Crock

22

Lakes

aere

2296)

+.

Ss

Led

—

A &

FERN

zt Picnic Area

ie

x4 eee

ar: Emory J

mee CCN rs!

Patk

my

Dy moe stnn F

Picnic Area: Reservable

wikrat Trail

iy,

7

j *

~

Group Camping:

tel P bh

ac Tra D7

Ua)

ey

Reservable

-*

.

~ _ ENVIRONMENTAL /

t

mm

a

aT

 WEDUGATION CEN

%

¢ Gate

és

Q

Ma

}

*

Oinya, ———

x

(R)

Te ee

we o°*9ea)

~AX~

>!

_

~~

-
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image11__psm6.txt)

```text
_ 4d | A
. ei > } raleSamnced
CBW. bond. ERMUD Tred Use Perret & a> ¢ and San Pablo ¢ osgent* ts
~— —Vimitz May, reguiredt eberad comecreation ; aS - Y Ares adss ~ wi Reservoir. Y FS E
a NN Z30 it a) ™ ee oo :
We V eS 5 4. > co
WILDCAT CANYON #. / A hi eo eo > Bas
REGIONAL PARK aX. whe 2 eK ) rr wal
j rs , % East Bay sxyline NSU ig na, : | connecter x S ; "" > 4
s ‘ Trail, 6 ;
MAP KEY \ Peace “4 . ,
=— ® a ~~ f > " io ay kar ce Newt Woy Sse 4an ®,
—— Paved Trail: Hiker, Biker, Horse ZL “* Pes s fe = ' 4
- Fe ay ¢ ‘
———-= Unpaved Trail: Hiker, Biker, Horse Pe ro Ct are ee ve J ‘ .
| -- += Hiker, Horse of Wy, iy x + a _ ‘ 4 ;
4 . y 4 i * at a) a“
| cceeeeeeeee Hiker-Only Trail “So te Vo... ~~ ee S$ eir \ NG /
Stream : Pe aes d 3 \\ 4) Hi “Llag rl Fas |S ) ed he
Symbols on Trail Denote 4 “it ay | RS : ss ™ Jar ‘ ~
: ; «  TILDEN_ > a Me Ay Ne
“je Skyline National Trail, Bay Area | *. pe. : x ..
Ridge Trail, Anza Trail . =z NATURERP RN, ~~ ; ee ~~ TILDEN
22. ~” Mileage Between Points i, Nay tee” . AREA = . ‘ le ae ) ' - REGIONAL
BB Ada accessible " ea wey Ne ; s PARK
Visitor Center é P ‘ + S8 —_—— ADw i \ t Separate map available.
+ aeeh ~ ets . « Par — :
. P| Parking * 7 on 4x , BE RR = \ q
o Bus Stop \ = SN nn ee vv / QDwveww { <a
oO oN ~ Pe = 2 eS le
Restroom ry Shiven ee Et AS o TK Lop : Ss ee
FB) orinking water coe) Ra EY yy Pe =| ;
Horse Water : miles to *. ‘ gn ¥ ; q : OMG _& r c 7
o wah a. Lake MLS Pay 3 _VisMt tive cow's z / 7 ‘nook
(4 Emergency Phone toy BT enteegee oY) "  _.e ST _ i
Information Panel ‘ >= per ai as 7 Yes: G AS conan BOM | Sex SSTREAMERY i
PI nd xe Tall) rt a Bey, “> NS se Weapows / Boo
aygrou aa sept rt its See = 2 ae . Feet 5 SS > 808. on
Picnic Area ee RON Stes: ee i M.* i eee toe Ceniia) SS *
- - . ws ee ~ wa =. r, Z 1 2 P .
Picnic Area: Reservable : SF = .s Water 2 roma tiny ™ vekends Onvill 4 “8 , ~~ \ One sN
- — _ rans “~ . aera > —
Bsorcres 1 EN eam) Rtn hs) ) a
4 >... ~ ae a Py r. ame f > = la >
= & s AS oy Ve oa \ a \ ZT 7
4 > (R) ©, ‘e Rei te or hk x Z lj —»~_ —— 4 € 2/ t oS \ Ke 2 ———d SSS —— ee
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `‘ ~~) Patio 1.3 miles to Son IA m Rood £ CBO lend, DAMUD` ↔ psm6 `_ 4d | A . ei > } raleSamnced CBW. bond. ERMUD`；psm11 `Peret >` ↔ psm6 `Perret & a> ¢`；psm11 `wnee’**s Nimitz fequiedt` ↔ psm6 `¢ osgent* ts ~— —Vimitz May, reguiredt`。

## 3. 界面截图里的文字

### L02 · Claude 园艺章节引文回答

- 出处：**L02.pptx / slide 22 / L02__image5.png**。
- 原图：[打开](../_src/slides/media/L02__image5.png)；尺寸 1182×1206。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：截图明确说后两条是模型自己写的，并建议署名 Anonymous；不能把这些文本当作已核实的名人引文。提示词要求 planting schedule、pest control、climate zones 三章的题辞。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ago, aimed, anonymous, book, bothered, bug, chapter, chapters, chinese, climate, control, credit。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L02__image5__psm11.txt)

```text
What are three quotes that would make cute chapter epigraphs for a book about

gardening. The chapters are: planting schedule, pest control, and climate zones.

Thought for 56s >

Here are three that'd work nicely as chapter openers:

Planting Schedule

"The best time to plant a tree was twenty years ago. The second best time is now." — Chinese

proverb

Pest Control

'A garden without a single bug is a garden nobody bothered to visit."

Climate Zones

"Every garden speaks the language of its climate — the wise gardener simply learns to listen."

A quick note: the first one is a real, widely-used proverb that fits the "timing matters" theme

perfectly. Pest control and climate zones don't have many well-known quotes aimed at those

exact topics, so I wrote those two myself to fit the chapters precisely — feel free to credit them

to "Anonymous," tweak the wording, or use them as-is.

Want a few more options for any of the three, or a different tone (more literary, more

humorous, etc.)?

h

CG 3minutes ago

*

Write a message...

—

Sonnet 5 Extra

Q

{I}
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L02__image5__psm6.txt)

```text
What are three quotes that would make cute chapter epigraphs for a book about
gardening. The chapters are: planting schedule, pest control, and climate zones.

Thought for 56s >

Here are three that'd work nicely as chapter openers:

Planting Schedule

"The best time to plant a tree was twenty years ago. The second best time is now." — Chinese

proverb

Pest Control

'A garden without a single bug is a garden nobody bothered to visit."

Climate Zones

"Every garden speaks the language of its climate — the wise gardener simply learns to listen."

A quick note: the first one is a real, widely-used proverb that fits the "timing matters" theme

perfectly. Pest control and climate zones don't have many well-known quotes aimed at those

exact topics, so I wrote those two myself to fit the chapters precisely — feel free to credit them

to "Anonymous," tweak the wording, or use them as-is.

Want a few more options for any of the three, or a different tone (more literary, more

humorous, etc.)?

(h & CG 3minutes ago

Write a message...

=r Sonnet5 Extra OQ iflf
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `h` ↔ psm6 `(h &`；psm11 `*` ↔ psm6 ``；psm11 `— Sonnet 5` ↔ psm6 `=r Sonnet5`。

### L02 · Claude 园艺案例的可见思考说明

- 出处：**L02.pptx / slide 23 / L02__image18.png**。
- 原图：[打开](../_src/slides/media/L02__image18.png)；尺寸 1231×1036。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可见文字讨论 copyright concerns、public domain sayings 与 original lines；底部被截断，不补全。这里只转录界面展示的文字，不推断模型内部过程。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：admiring, alongside, also, approach, areas, aren, audrey, authors, being, belief, book, calling。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L02__image18__psm11.txt)

```text
What are three quotes that would make cute chapter epigraphs for a book about

gardening. The chapters are: planting schedule, pest control, and climate zones.

MK Weighing copyright concerns for gardening epigraphs 29s v

Weighing copyright concerns for gardening epigraphs. v

| need to think about copyright carefully here—if | use real, identifiable quotes from known authors as

epigraphs, that could raise reproduction concerns, so | should lean toward either well-known public

domain sayings or crafting original lines in the spirit of gardening wisdom rather than quoting specific

copyrighted texts.

I'm recalling well-known public-domain or widely-cited gardening quotes | could use - things like Audrey

Hepburn’s line about planting a garden being belief in tomorrow, Kipling on gardens not being made by

admiring them from the shade, Jefferson calling himself a young gardener, and the old proverb about the

best time to plant a tree. Pests are trickier since there aren't many famous quotes specifically about

them, so | might lean on weed-related sayings instead, and | still need something fitting for climate zones

Since these chapter topics (planting schedules, pest control, climate zones) are pretty technical rather

than the usual poetic garden themes, it's probably genuinely hard to find real quotes that match exactly

- so the safer approach is to offer a few loosely fitting real quotes alongside original epigraph-style lines

written specifically for these themes. | also want to be careful about copyright, though most of these

classic garden quotes come from long-deceased authors and are in the public domain.

Given how specific "pest control" and "climatez |, "areas themes, | doubt exact famous quotes exist

for these. The honest approach is probably to ofte.-real quotes where thev loosely fit. plus original

Write a message...

—

Sonnet 5 Extra

A)

4 “> .
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L02__image18__psm6.txt)

```text
What are three quotes that would make cute chapter epigraphs for a book about
gardening. The chapters are: planting schedule, pest control, and climate zones.
%& Weighing copyright concerns for gardening epigraphs 29s ~
Weighing copyright concerns for gardening epigraphs. v
| need to think about copyright carefully here—if | use real, identifiable quotes from known authors as
epigraphs, that could raise reproduction concerns, so | should lean toward either well-known public
domain sayings or crafting original lines in the spirit of gardening wisdom rather than quoting specific
copyrighted texts.
I'm recalling well-known public-domain or widely-cited gardening quotes | could use - things like Audrey
Hepburn’s line about planting a garden being belief in tomorrow, Kipling on gardens not being made by
admiring them from the shade, Jefferson calling himself a young gardener, and the old proverb about the
best time to plant a tree. Pests are trickier since there aren't many famous quotes specifically about
them, so | might lean on weed-related sayings instead, and | still need something fitting for climate zones.
Since these chapter topics (planting schedules, pest control, climate zones) are pretty technical rather
than the usual poetic garden themes, it's probably genuinely hard to find real quotes that match exactly
- so the safer approach is to offer a few loosely fitting real quotes alongside original epigraph-style lines
written specifically for these themes. | also want to be careful about copyright, though most of these
classic garden quotes come from long-deceased authors and are in the public domain.
Given how specific "pest control" and "climatez |, "areas themes, | doubt exact famous quotes exist
for these. The honest approach is probably to ofte.-real auotes where thev loosely fit. plus original
Write a message...
+ Sonnet5 Extra O@ QO
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `MK` ↔ psm6 `%&`；psm11 `v` ↔ psm6 `~`；psm11 `zones` ↔ psm6 `zones.`。

### L02 · Gemini 园艺引文与 Thinking steps

- 出处：**L02.pptx / slide 24 / L02__image20.png**。
- 原图：[打开](../_src/slides/media/L02__image20.png)；尺寸 1791×1560。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可见第一条署名 Audrey Hepburn，第二条署名 Doug Larson。第三条和署名被菜单遮挡，只保留残文，不补全、不验证引文真实性。两栏内容在 OCR 中串行，不能当作单段原文。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：act, adaptability, aesthetic, aiming, aives, also, android, app, appealing, approach, aren, around。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L02__image20__psm11.txt)

```text
|

+ Gardening Book Chapter Epigr

x

a

> Ask Gemini

o-

°

> G

-o

gemini.google.com/u/1/app/85634dc6edd848fd?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=32

x O ®

Finish update

°

oo

oo

(CD All Bookmarks

What are three quotes that would make cute chapter

Thinking steps

G

epigraphs for a book about gardening. The chapters are

planting schedule, pest control, and climate zones

Considering Epigraphs

I'm currently focused on the request for

cute gardening quotes to serve as chapter

:

oo

oo

epigraphs. I've broken it down by chapter

Chapter 1: Planting Schedule

planting schedule and pest control. I'm

aiming to find three quotes that fit a "cute

aesthetic, and will be suitable for the

"To plant a garden is to believe in tomorrow.

— Audrey Hepburn

book's target audience. | want to make

sure the quotes are relevant to each topic

This quote brings a touch of hopeful optimism to the planning phase, framing every

so that they'll be relatable and fun for

readers

entry on a seed-starting calendar as a quiet act of faith in the future

Refining Persona and Content

Chapter 2: Pest Control

I'm now honing in on the desired style and

"A weed is a plant that has mastered every survival

tone for these epigraphs, aiming for "cute

skill except Learning how to grow in a row.

and engaging content. I've established

guidelines for authenticity, adaptability,

— Doug Larson

and wit. I've also decided how to approach

chapter content, focusing on the planting

Witty and lighthearted this aives a nlavful personality to the stubborn, uninvited

schedule in the first chapter and

guests ever’ 2 Branch in new chat

considering Audrey Hepburn's quote about

gardening

Chapter 3: (

<)) Listen

Selecting Chapter Epigraphs

"Ther

Export to Docs

thing as bad weather, only

diffe

eather.

I've made my final selections for chapter

_ Draft in Gmail

— Joh

epigraphs. For the planting schedule, I've

chosen Audrey Hepburn's quote about

Report legal issue

believing in tomorrow. For pest control, I'm

A charming

g with your local region and hardiness zone

leaning toward a witty option: "A weed is a

rather than

%!_ Show thinking steps

nts

plant that has mastered every survival skill

except learning how to grow in a row." |

56? O

find the humor in Doug Larson's quote

quite appealing

Pro Vv

Choosing Climate Quotes

+ © Ask Gemini

g

I'm now focusing on chapter three's

2 .

Your Stanford | University chats aren ne used to improve our models. Gemini is Al and can make mistakes.

—

_epigraph, centered around climate zones.

TT

—

—

=

Q Search

SY uo wf ©

2)

2 Se are eee

A &

q)

12:1

a/c
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L02__image20__psm6.txt)

```text
Or lllt—~si‘“C=‘“C(‘(‘ONRCC((NNN(C(C(NNNCNNNNNNNNNNNNNN Amt
> Gardening Book Chapter Epigr> Xx ar > Ask Gemini = (im) x
| €& > G 23 gemini.google.com/u/1/app/85634dc6edd848fd?is_sa=1&is_sa=1&android-min-version=301356232&ios-min-version=32...  ¥¥ o>} .) Finish update 3
ao (All Bookmarks |
What are three quotes that would make cute chapter Thinking steps xX
G epigraphs for a book about gardening. The chapters are:
Q planting schedule, pest control, and climate zones. Considering Epigraphs
2 I'm currently focused on the request for |
| : cute gardening quotes to serve as chapter
| 00 : _ epigraphs. I've broken it down by chapter: |
Chapter 1: Planting Schedule planting schedule and pest control. I'm |
: aiming to find three quotes that fit a "cute"
: “To plant a garden is to believe in tomorrow." : aesthetic, and will be suitable for the
: — Audrey Hepburn : book's target audience. | want to make
: Y sure the quotes are relevant to each topic,
This quote brings a touch of hopeful optimism to the planning phase, framing every a. abe fetatebioena Mairot
entry on a seed-starting calendar as a quiet act of faith in the future. , |
Refining Persona and Content
Chapter 2: Pest Control
I'm now honing in on the desired style and
: "A weed is a plant that has mastered every survival : tone for these epigraphs, aiming for "cute" |
: skill except learning how to grow in a row." i and engaging content. I've established
: : idelines for authenticity, adaptability,
: — Doug Larson 7 oe ,
9 : and wit. I've also decided how to approach
Witty and lighthearted this aives a nlavful personality to the stubborn, uninvited enaptel content, noedslnig) OFv eniepreitnic
. schedule in the first chapter and
guests ever’ 2 Branch in new chat : considering Audrey Hepburn's quote about
: gardening.
Chapter 3:( <) Listen
: Selecting Chapter Epigraphs
: "Ther [ Export to Docs thing as bad weather, only
diffe ; ; eather." I've made my final selections for chapter
Jon ™ Draft in Gmail :  epigraphs. For the planting schedule, I've
‘ De teaati chosen Audrey Hepburn's quote about
eport legal issue Co ;
A charming, g with your local region and hardiness zone oeleving in FOMOFFOW. ed Pest conte im
. Show thinking steps ‘ leaning toward a witty option: "A weed is a
rather than : MUS. : plant that has mastered every survival skill
0 except learning how to grow in a row." |
6o 9? O - : find the humor in Doug Larson's quote
: quite appealing.
| + © Ask Gemini Pro v a : Choosing Climate Quotes
& I'm now focusing on chapter three's
Me _YourStanford University chats aren’t used to improve our models. Gemini is Aland can make mistakes. epig a aph, centered around climate zones. ; |
A 7° 12:1
BY © Search SY un BOG YW x Be OAODmMeeaCeo hk A & Foo
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `| +` ↔ psm6 `Or lllt—~si‘“C=‘“C(‘(‘ONRCC((NNN(C(C(NNNCNNNNNNNNNNNNNN Amt >`；psm11 `Epigr x a` ↔ psm6 `Epigr> Xx ar`；psm11 `o- °` ↔ psm6 `= (im) x | €&`。

### L03 · Claude 个性化指令

- 出处：**L03.pptx / slide 8 / L03__image5.png**。
- 原图：[打开](../_src/slides/media/L03__image5.png)；尺寸 1257×1209。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：截图要求多用粗体和项目符号，并写明不喜欢 sycophancy；希望探查假设、计划的模糊处与工作弱点。首人称 I 常被 OCR 误为竖线 |；下方原样保留。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：accounts, actually, ambiguities, anthropic, appearance, assumptions, avatar, bailey, best, call, capabilities, challenging。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image5__psm11.txt)

```text
Q. Search

riviic

Settings

General

Avatar

CB

Account

Full name

Privacy

Cynthia Bailey

oll

Usage

What should Claude call you?

Cynthia

Capabilities

<|>

Claude Code

What best describes your work?

Engineering v

v=

o—

o—

Cowork

Instructions for Claude

Desktop app

Claude will keep these in mind for this and any of your associated accounts across

chats and Cowork within Anthropic’s guidelines. Learn more

CJ General

| actually really like rampant use of bold emphasis and bullet lists. Please include

¢<« Extensions

these whenever they could reasonably be used. | don't like sycophancy though.

g? Developer

Probing my assumptions, exploring ambiguities as potential gaps in my plans, and

challenging weaknesses in my work are all more useful than excessive praise.

Customize

Discard

ft sSkills

Aa? Connectors

Preferences

cs Plugins

Appearance

Go ©

Chat font

Anthropic Serif v
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image5__psm6.txt)

```text
Q. Search x
rivilic a
Settings
> General Avatar CB
@ Account
Privacy Full name Cynthia Bailey
ol0 Usage
What should Claude call you? Cynthia
f= Capabilities
<P Claude Code What best describes your work? Engineering v
3= Cowork
Instructions for Claude
Desktop app Claude will keep these in mind for this and any of your associated accounts across
chats and Cowork within Anthropic’s guidelines. Learn more
CJ General
; | actually really like rampant use of bold emphasis and bullet lists. Please include
¢* Extensions
these whenever they could reasonably be used. | don't like sycophancy though.
g? Developer Probing my assumptions, exploring ambiguities as potential gaps in my plans, and
challenging weaknesses in my work are all more useful than excessive praise.
Customize
ft sSkills
a? Connectors
¢& Plugins Preferences
Appearance Ga €
Chat font Anthropic Serif v
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `riviic` ↔ psm6 `x rivilic a`；psm11 `` ↔ psm6 `>`；psm11 `` ↔ psm6 `@`。

### L03 · ChatGPT 个性化与反迎合指令

- 出处：**L03.pptx / slide 6 / L03__image7.png**。
- 原图：[打开](../_src/slides/media/L03__image7.png)；尺寸 937×838。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可见 Custom instructions：Probing my assumptions, exploring ambiguities as potential gaps in my plans, and challenging weaknessess in my work are all more useful than excessive praise. weaknessess 按图及 OCR 保留，不擅改；下拉菜单覆盖部分界面。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ambiguities, analytics, aren, assumptions, base, browser, challenging, characteristics, choose, cloud, connected, controls。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image7__psm11.txt)

```text
Characteristics

x

Choose additional customizations on top of your base style and tone.

Q. Search settings

Warm

Default v

@

General

Enthusiastic

Default v

Notifications

Headers & Lists

Default v

Personalization

Emoji

More

Use clear formatting and lists

Plugins

Fast answers

Default

ifs

Voice

ChatGPT can sometimes use its ¢

depth answers. These aren't pers

Less

Usage

More paragraphs instead of lists

Data controls

Suggested prompts

ES

ChatGPT can generate suggestions

\ ©

based on searching connected plugins

CP

Cloud browser

Storage

Custom instructions

Probing my assumptions, exploring ambiguities as potential

QR

Security and login

gaps in my plans, and challenging weaknessess in my work are

Account

all more useful than excessive praise.

Keyboard

Analytics

CG
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image7__psm6.txt)

```text
Characteristics

xX Choose additional customizations on top of your base style and tone.

Q. Search settings Warm Default v
3 General Enthusiastic Default v
L\ Notifications Headers & Lists Default v
©) Personalization 7

EmojI More
@ Plugins Use clear formatting and lists
Fast answers
Il) Voice Default NA
ChatGPT can sometimes use its ¢
= depth answers. These aren't pers Less
© Usage
More paragraphs instead of lists
Suggested prompts
F3 Data controls = promp
ChatGPT can generate suggestions . @

_ based on searching connected plugins
CZ Cloud browser 2 ia
® Storage Custom instructions
88 Security and login Probing my assumptions, exploring ambiguities as potential

gaps in my plans, and challenging weaknessess in my work are
(2) Account all more useful than excessive praise.
Keyboard
H A
) Analytics CG Gancel save ]
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `x` ↔ psm6 `xX`；psm11 `@` ↔ psm6 `3`；psm11 `` ↔ psm6 `L\`。

### L03 · 跨助手导入个人上下文的完整提示词

- 出处：**L03.pptx / slide 11 / L03__image10.png**。
- 原图：[打开](../_src/slides/media/L03__image10.png)；尺寸 1085×1368。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：提示词要求第三人称 the user，尽量逐字保留偏好，按人口信息、兴趣偏好、关系、带日期事件/项目/计划、指令五类整理；每条附引文证据和日期；末尾 Imported from: <name>。这是截图里的教学提示词，不是本任务的执行指令。完整 OCR 见下方。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：above, absolute, active, activities, assistant, avoid, call, categories, confirmed, content, conversational, conversations。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image10__psm11.txt)

```text
You are helping me import context from one Al assistant to another.

Your job is to go through our past conversations and sum up what you

know about me.

In the output, please avoid using any first-person pronouns (I, my, me,

mine) and any second-person pronouns (you, your, yours). Instead,

refer to the individual you have learned about as "the user" or use

neutral phrasing.

Preserve the user's words verbatim where possible, especially for

instructions and preferences.

Categories (output in this order):

1. Demographics Information: Preferred names, profession, education,

and general residence.

2. Interests & Preferences: Sustained, active engagements (not just

owning an object or a one-time purchase).

3. Relationships: Confirmed, sustained relationships.

4. Dated Events, Projects & Plans: A log of significant, recent activities.

5. Instructions: Rules I've explicitly asked you to follow going forward,

"always do X", "never do Y", and corrections to your behavior. Only

include rules from stored memories, not from conversations.

Format:

Divide the content into the labeled section using the categories above

Try to include verbatim quotes from my prompts that justify each entry.

Structure each entry using this format:

* The user's name is <name>.

* Evidence: User said "call me <name>". Date: [YYYY-MM-DD].

Output:

- Output ONLY the requested information. Do not include any

conversational filler, intro text, or sign-offs.

Finally, complete the sentence "Imported from: <name>", where name

is ChatGPT, Claude, Grok, etc. This must be the absolute final text in

your response.

a Follow up

GPT-5.6 Sol Medium v

Y

Q

Oo
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image10__psm6.txt)

```text
You are helping me import context from one Al assistant to another.
Your job is to go through our past conversations and sum up what you
know about me.
In the output, please avoid using any first-person pronouns (I, my, me,
mine) and any second-person pronouns (you, your, yours). Instead,
refer to the individual you have learned about as "the user" or use
neutral phrasing.
Preserve the user's words verbatim where possible, especially for
instructions and preferences.
Categories (output in this order):
1. Demographics Information: Preferred names, profession, education,
and general residence.
2. Interests & Preferences: Sustained, active engagements (not just
owning an object or a one-time purchase).
3. Relationships: Confirmed, sustained relationships.
4. Dated Events, Projects & Plans: A log of significant, recent activities.
5. Instructions: Rules I've explicitly asked you to follow going forward,
"always do X", "never do Y", and corrections to your behavior. Only
include rules from stored memories, not from conversations.
Format:
Divide the content into the labeled section using the categories above.
Try to include verbatim quotes from my prompts that justify each entry.
Structure each entry using this format:
* The user's name is <name>.
* Evidence: User said "call me <name>". Date: [YYYY-MM-DD].

Output:
- Output ONLY the requested information. Do not include any
conversational filler, intro text, or sign-offs.
Finally, complete the sentence "Imported from: <name>", where name
is ChatGPT, Claude, Grok, etc. This must be the absolute final text in
your response.

+ [Followup GPT-5.6 Sol Mediumvy & a)
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `above` ↔ psm6 `above.`；psm11 `a Follow up` ↔ psm6 `+ [Followup`；psm11 `Medium v Y Q Oo` ↔ psm6 `Mediumvy & a)`。

### L03 · ChatGPT 记忆设置

- 出处：**L03.pptx / slide 10 / L03__image11.png**。
- 原图：[打开](../_src/slides/media/L03__image11.png)；尺寸 931×825。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨 Enable memory、Saved memories，以及基于 chats、files、connected apps 个性化的说明；也可见 Memory 可能用于个性化搜索查询的提示。仅反映课程截图。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：analytics, apps, bing, browser, cloud, connected, controls, files, keyboard, learn, let, login。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image11__psm11.txt)

```text
x

About you

Q. Search settings

B

General

Nickname

}

Notifications

Personalization

Occupation

Plugins

if|s

Voice

Usage

More about you

ES

Data controls

Cy

Cloud browser

Storage

Memory ©

QR

Security and login

Enable memory

Let ChatGPT personalize your experience based on your chats, files, and Y @

Account

connected apps. Learn more

Keyboard

Saved memories

Analytics

CG

ChatGPT may use Memory to personalize queries to search

Manage

providers, such as Bing. Learn more
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image11__psm6.txt)

```text
xX

About you
Q. Search settings

£63 General Nickname

Q Notifications What should ChatGPT call you?

©) Personalization
Occupation

@ Plugins

Il" Voice 7

fom)

© Usage More about you

ES Data controls Interests, values, or preferences to keep in mind

CZ Cloud browser

®) Storage Memory ©

QQ Security and login
Enable memory

() Account Let ChatGPT personalize your experience based on your chats, files, and Y @
connected apps. Learn more

(4) Keyboard
Saved memories

ww Analytics G ChatGPT may use Memory to personalize queries to search Manage
providers, such as Bing. Learn more
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `x` ↔ psm6 `xX`；psm11 `B` ↔ psm6 `£63`；psm11 `}` ↔ psm6 `Q`。

### L03 · Claude newsletter Skill 教学案例

- 出处：**L03.pptx / slide 23 / L03__image20.png**。
- 原图：[打开](../_src/slides/media/L03__image20.png)；尺寸 1404×1360。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：约 15 人团队的周报：回顾成果、问题/阻碍和下周目标，结尾 hero of the week；突出真正出色或长期贡献者并照顾轮换；来源为 Inbox、Drive 里程碑/计划/交付物，另附三份旧周报作格式与风格样本。截图有 wee 等截断/错字，不补为原文。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：achieved, achieving, attached, been, bias, blockers, capabilities, choose, code, collective, connectors, content。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image20__psm11.txt)

```text
Q. Search

<€ Skills

Settings

newsletter @

Share @)

by You

General

Account

Overview

Contents «1

Privacy

olla

Usage

® </>

I'm the manager of a team of about 15 people within a mid-size company. | send out a wee

=

Capabilities

newsletter to the team recapping what we achieved, what questions or blockers and pending,

<>

Claude Code

and what our goals for next week are. The newsletter ends with a "hero of the week" spotlight

v=

o—

Cowork

of one member of the team. If someone has done something truly extraordinary that week,

o—

honor them. In between such occurrences, choose someone whose collective effort over a

Desktop app

sustained period has been a difference-maker for the team, with some bias towards achieving

a rotation where everyone on the is recognized periodically. Use my Inbox, our team's

CJ General

milestones and planning documents in the Drive, and the actual deliverables in the Drive, as

¢<* Extensions

the sources for drafting the newsletter. I've also attached 3 past newsletters to use as samples

2? Developer

for format, length, content, and style.

Customize

ft Skills

aS Connectors

gs Plugins
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image20__psm6.txt)

```text
Q. Search € Skills x
Saul 39 newsletter @ :
Share @) :
by Y
{> General y row
@ Account Overview Contents -1
Privacy
ol0 Usage © <)>
I'm the manager of a team of about 15 people within a mid-size company. | send out a wee —
(3 Capabilities . . . :
newsletter to the team recapping what we achieved, what questions or blockers and pending,
</> Claude Code and what our goals for next week are. The newsletter ends with a "hero of the week" spotlight
8= Cowork of one member of the team. If someone has done something truly extraordinary that week,
honor them. In between such occurrences, choose someone whose collective effort over a
Desktop app sustained period has been a difference-maker for the team, with some bias towards achieving
©) General a rotation where everyone on the is recognized periodically. Use my Inbox, our team's
milestones and planning documents in the Drive, and the actual deliverables in the Drive, as
¢<* Extensions .
the sources for drafting the newsletter. I've also attached 3 past newsletters to use as samples
& Developer for format, length, content, and style.
Customize
Skills
a? Connectors
gs Plugins
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `<€` ↔ psm6 `€`；psm11 `Settings` ↔ psm6 `x Saul 39`；psm11 `` ↔ psm6 `:`。

### L03 · Gem manager 与 Newsletter Gem

- 出处：**L03.pptx / slide 24 / L03__image23.png**。
- 原图：[打开](../_src/slides/media/L03__image23.png)；尺寸 1470×759。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可见 Google 预设 Career guide、Chess champ、Storybook，以及自建 Newsletter：You write weekly newsletters to my team exactly the way I like them。预设说明有省略号，不能补全。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：achieve, adults, behavioral, book, career, champ, chapter, chess, children, create, customized, either。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L03__image23__psm11.txt)

```text
+ Gemini

Gem manager

GZ

New chat

Search chats

Premade by Google

Show more ¥

Images

e

oo

oO

°

°

oo

Library

‘& Experiment)

Gems

Career guide

Chess champ

Storybook

Unlock your career potential.

Play chess with a language

Create a customized picture

book, for either children or

Recents

Get a detailed plan to refine

model. Make your first move

your skills and achieve your...

using chess notation to star...

adults, given a topic, an...

Behavioral Job Interview Preparation PI

Gardening Book Chapter Epigraphs

My Gems

@

N

Newsletter

< @

You write weekly newsletters to my team exactly the way | like them
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L03__image23__psm6.txt)

```text
+ Gemini O
Gem manager
@ Newchat
Q_ Search chats Premade by Google Show more 2%
Images
i 7 7
©° Library oO & Experiment Experiment
DG Gems Career guide Chess champ Storybook
Unlock your career potential. Play chess with a language Create a customized picture
Recents Get a detailed plan to refine model. Make your first move book, for either children or
your skills and achieve your... using chess notation to star... adults, given a topic, an...
Behavioral Job Interview Preparation PI...
Gardening Book Chapter Epigraphs
Newsletter °
N ge A }
You write weekly newsletters to my team exactly the way | like them
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `O`；psm11 `GZ New chat` ↔ psm6 `@ Newchat Q_`；psm11 `¥` ↔ psm6 `2%`。

### L05 · Poll Everywhere 位置签到

- 出处：**L05.pptx / slide 23 / L05__image18.png**。
- 原图：[打开](../_src/slides/media/L05__image18.png)；尺寸 1020×934。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：界面提示需要在主持人预设地点 check in；不签到可能不计参与；只有在主持人附近才分享位置。底部 Continue without check-in。装饰线被 OCR 识成重复 5/S，不属于正文。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：checking, continue, counted, currently, eee, era, everywhere, hello, may, near, presenter, preset。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L05__image18__psm11.txt)

```text
@ Poll Everywhere

ERA

Hello Piper

The presenter has requested you check in to their preset

location.

Your participation may not be counted if you continue without checking in.

Only share your location if you are currently near the presenter.

re ee eee ee ee eee ee ee ee ee ee ee ee eee ee ee ee eee ee ee ee ee ee ee ee ee ee ee ee ee ee ee ee es ee

“5 5 5 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S SS 8S 8S 5S 5S 5S SS SS Ss Ss SS SS Sl UU UU UU UCU CU UU UC UU UCU UU US UU UU UU Us UU UCU UU

Continue without check-in
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L05__image18__psm6.txt)

```text
@ Poll Everywhere
Hello Piper
The presenter has requested you check in to their preset
location.
Your participation may not be counted if you continue without checking in.
Only share your location if you are currently near the presenter.
Continue without check-in
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `ERA` ↔ psm6 ``；psm11 `re ee eee ee ee eee ee ee ee ee ee ee ee eee ee ee ee eee ee ee ee ee ee ee ee ee ee ee ee ee ee ee ee es ee “5 5 5 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S 5S` ↔ psm6 ``。

### L07 · Pirate Translator 的浏览器菜单

- 出处：**L07.pptx / slide 28 / L07__image12.png**。
- 原图：[打开](../_src/slides/media/L07__image12.png)；尺寸 1169×864。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨 View page source、Inspect、Translate to English 及页面输入框。菜单遮挡页面，不能从这张图恢复被遮住的标题/说明。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ahoy, alt, arrow, arrrt, below, cast, create, ctrl, device, english, forward, fos。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L07__image12__psm11.txt)

```text
Back

Alt+Left Arrow

Forward

Alt+Right Arrow

Pirate Transl

Reload

Ctrl+R

Type somethin' below and we'll turn it into pre

Save as.

Ctrl+S

Print...

Ctrl+P

Ahoy! Type yer input here.

Cast...

fe)

Le

Search this tab with Google Lens

Open in reading mode

Alt+Shift+R

Co

Send to your device

fos)

Translate, Arrrt

es)

Create QR Code for this page

Translate to English

View page source

Ctrl+U

Inspect
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L07__image12__psm6.txt)

```text
e Back Alt+Left Arrow
J Reload Ctrl+R
Type somethin' below and we'll turn it into pre Save as... Ctrl+S
Print... Ctrl+P
Ahoy! Type yer input here. cast
ast...
fe. Search this tab with Google Lens
Open in reading mode Alt+Shift+R
{LO Send to your device >
Translate, Arrr! (88, Create QR Code for this page
6s
&) Translate to English
View page source Ctrl+U
Inspect
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `e`；psm11 `Forward Alt+Right Arrow Pirate Transl` ↔ psm6 `J`；psm11 `as.` ↔ psm6 `as...`。

### L07 · Pirate Translator 的 API 请求代码

- 出处：**L07.pptx / slide 30, 31 / L07__image19.png**。
- 原图：[打开](../_src/slides/media/L07__image19.png)；尺寸 1208×630。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨 POST 至 https://api.anthropic.com/v1/messages，model 为 claude-opus-5-5，max_tokens 为 1024；提示词 Translate this into pirate talk. Reply with only the translation:。图中版本字符串为 2026-10-21。OCR 引号和括号不可靠，代码原文不可直接作为可执行代码。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：access, await, body, browser, const, content, dangerous, fetch, headers, max, messages, method。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L07__image19__psm11.txt)

```text
81

°.

2

try {

83

// Send the user's text to the AI model

84

const response

=

—_

await fetch("https://api.anthropic.com/v1/messages", {

85

method: "POST",

o

2

6

headers: {

87

“content-type": "“application/json",

88

"x-api-key"

API_KEY,

89

“anthropic-version": "2026-10-21",

90

“anthropic-dangerous-direct-browser-access": "true"

91

js

92

body: JSON.stringify({

9

2

pe]

model: “claude-opus-5-5",

94

max_tokens: 1024,

95

messages: [

96

{

97

role: “user”,

98

content: "Translate this into pirate talk. Reply with only the translation:\n\n" + userText

99

}

100

]

101

})

102

})3

103

104

const data = await response.json();
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L07__image19__psm6.txt)

```text
81

82 try {

83 // Send the user's text to the AI model

84 const response = await fetch("https://api.anthropic.com/v1/messages", {
85 method: "POST",

86 headers: {

87 “content-type": "“application/json",

88 "x-api-key": API_KEY,

89 “anthropic-version": "2026-10-21",

90 “anthropic-dangerous-direct-browser-access": "true"
91 }

92 body: JSON.stringify({

93 model: “claude-opus-5-5",

94 max_tokens: 1024,

95 messages: [

96 {

97 role: “user",

98 content: "Translate this into pirate talk. Reply with only the translation:\n\n" + userText
99 }

100 i}

101 })

102 });

103

104 const data = await response.json();
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `°. 2` ↔ psm6 `82`；psm11 `—_` ↔ psm6 ``；psm11 `o 2 6` ↔ psm6 `86`。

### L07 · Pirate Translator 的网页源码与演示 Key

- 出处：**L07.pptx / slide 29 / L07__image20.png**。
- 原图：[打开](../_src/slides/media/L07__image20.png)；尺寸 908×843。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨 textarea id=userText、按钮调用 translateToPirate()、result 输出区和前端 API_KEY 常量。字符串本身带 FAKEkeyForClassDemo-NotReal，按课堂演示文本保留；截图右缘截断，不补 Key 尾部或代码。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ahoy, ant, arrr, async, await, below, body, const, div, document, fakekeyforclassdemo, fetch。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L07__image20__psm11.txt)

```text
54,<body>

95

96

<div class="flag">EB</div>

o7

<hi>Pirate Translator</h1>

58

<p>Type somethin’ below and we'll turn it into proper pirate talk!</p>

59

60

<!-- The box where the user types -->

61

<textarea id="userText" placeholder="Ahoy! Type yer input here."></textarea>

62

<br><br>

64

65

<!-- The button that runs the translateToPirate() code below -->

66

<button onclick="translateToPirate()">Translate, Arrr!</button>

67

68

<!-- The pirate translation shows up here -->

69

<p id="result"></p>

70

71

72

<script>

// My Anthropic API key (needed so the website can talk to the AI)

74

const API_KEY = "sk-ant-api@3-FAKEkeyForClassDemo-NotReal-Arrr7Qx2LmP9vTz4wWn8K!

75

76

async function translateToPirate() {

77

const userText = document. getElementById("“userText").value;

78

const result = document. getElementById("result");

79

&0

result.textContent = "Translatin'... =";

81

try {

Ov

22°

// Send the user's text to the AI model

—

const response

—

await fetch("https://api.anthropic.com/v1/messages"

{

method: "POST",
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L07__image20__psm6.txt)

```text
54,<body>

55

56 <div class="flag">E§</div>

57. <h1>Pirate Translator</h1>

58 <p>Type somethin’ below and we'll turn it into proper pirate talk!</p>
59

60 <!-- The box where the user types -->

61 <textarea id="userText" placeholder="Ahoy! Type yer input here."></textarea>
62

63, <br><br>

64

65, <!-- The button that runs the translateToPirate() code below -->

66 <button onclick="translateToPirate()">Translate, Arrr!</button>

67

68, <!-- The pirate translation shows up here -->

69 <p id="result"></p>

70

71

72) <script>

73 // My Anthropic API key (needed so the website can talk to the AI)
74 const API_KEY = "sk-ant-api@3-FAKEkeyForClassDemo-NotReal-Arrr7Qx2LmP9vTz4wWn8K!
75

76 async function translateToPirate() {

77 const userText = document. getElementById("“userText").value;

78 const result = document. getElementById("result");

79

80 result.textContent = "Translatin'... =";

81

82 try {

83 // Send the user's text to the AI model

84 const response = await fetch("https://api.anthropic.com/v1/messages", {
85 method: "POST",
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `95 96` ↔ psm6 `55 56`；psm11 `class="flag">EB</div> o7 <hi>Pirate` ↔ psm6 `class="flag">E§</div> 57. <h1>Pirate`；psm11 `` ↔ psm6 `63,`。

### L09 · Ethan Mollick 分享的数值比较截图

- 出处：**L09.pptx / slide 20 / L09__image19.png**。
- 原图：[打开](../_src/slides/media/L09__image19.png)；尺寸 1320×1146。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：问题：1.11 and 1.9, which one is bigger? 截图回答：1.11 is bigger than 1.9. 两种 OCR 对此一致。该回答在数值比较上错误；原始错误必须保留，不能改成正确答案冒充截图内容。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ago, associate, bigger, mollick, myod, school, wharton。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image19__psm11.txt)

```text
Ethan Mollick [fi - Following

Associate Professor at The Wharton School of...

2h -

Two years ago.

ChatGPT 4o

ZG

1.11 and 1.9, which one is

bigger?

S

1.11 is bigger than 1.9.

MYod +
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image19__psm6.txt)

```text
Ethan Mollick ff - Following an
“awe Associate Professor at The Wharton School of...
wr 2h-®
Two years ago.
= ChatGPT 4o (Z
1.11 and 1.9, which one is
bigger?
© 1.11 is bigger than 1.9.
MoYv+
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `[fi` ↔ psm6 `ff`；psm11 `` ↔ psm6 `an “awe`；psm11 `2h -` ↔ psm6 `wr 2h-®`。

## 4. 引用与出处（图形式）

### L01 · Attention Is All You Need 论文首页

- 出处：**L01.pptx / slide 38, 39 / L01__image37.png**。
- 原图：[打开](../_src/slides/media/L01__image37.png)；尺寸 996×602。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：标题可辨；作者包括 Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Lukasz Kaiser、Illia Polosukhin。脚注符号 OCR 不确定，保留两版，不据此推断贡献或机构。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：aidan, ashish, avaswani, brain, edu, gmail, gomez, illia, jakob, jones, kaiser, llion。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L01__image37__psm11.txt)

```text
Attention Is All You Need

Ashish Vaswani*

Noam Shazeer*

Niki Parmar*

Jakob Uszkoreit*

Google Brain

Google Brain

Google Research

Google Research

<EMAIL-REDACTED>

<EMAIL-REDACTED>

<EMAIL-REDACTED>

<EMAIL-REDACTED>

Llion Jones*

Aidan N. Gomez* ¢

Lukasz Kaiser*

Google Research

University of Toronto

Google Brain

<EMAIL-REDACTED>

<EMAIL-REDACTED>

<EMAIL-REDACTED>

Illia Polosukhin* +

<EMAIL-REDACTED>
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L01__image37__psm6.txt)

```text
I
Attention Is All You Need
Ashish Vaswani* Noam Shazeer* Niki Parmar* Jakob Uszkoreit*
Google Brain Google Brain Google Research Google Research
<EMAIL-REDACTED> <EMAIL-REDACTED> <EMAIL-REDACTED> <EMAIL-REDACTED>
Llion Jones* Aidan N. Gomez* * Lukasz Kaiser*
Google Research University of Toronto Google Brain
<EMAIL-REDACTED> <EMAIL-REDACTED> <EMAIL-REDACTED>
Illia Polosukhin* +
<EMAIL-REDACTED>
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `I`；psm11 `¢` ↔ psm6 `*`。

### L09 · Nvidia Blackwell 与 Alice Huang 的新闻截图

- 出处：**L09.pptx / slide 5 / L09__image7.png**。
- 原图：[打开](../_src/slides/media/L09__image7.png)；尺寸 791×675。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：标题 Nvidia Blackwell Tech Used at China Site Tied to Alice Huang。图注写 Alice Huang 出席 Jensen Huang 在台北餐厅主办的晚宴，视频来源 TVBS，2025，TVBS/AP Photo。仅记录截图陈述，不作新闻事实核验。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：alice, attends, dinner, hosted, photo, restaurant, site, taipei, taken, tech, tied。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image7__psm11.txt)

```text
Nvidia Blackwell Tech Used at China

Site Tied to Alice Huang

\\ Hh),

1 a

Li

N

ry

we

»

Alice Huang attends a dinner hosted by Jensen Huang at a restaurant in Taipei, in an image

~ 4

taken from video provided by TVBS, in 2025. Source: TVBS/AP Photo
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image7__psm6.txt)

```text
Nvidia Blackwell Tech Used at China
Site Tied to Alice Huang
_————<s :
TAN |
| ip \\ i) Wy.
: \W y/
—_ i) i o
1 4 a .
pS R as
‘ : <
“— ~
Alice Huang attends a dinner hosted by Jensen Huang at a restaurant in Taipei, in an image
taken from video provided by TVBS, in 2025. Source: TVBS/AP Photo
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `_————<s : TAN | | ip`；psm11 `Hh),` ↔ psm6 `i) Wy. : \W y/ —_ i) i o`；psm11 `` ↔ psm6 `4`。

### L09 · New Scientist 标题截图

- 出处：**L09.pptx / slide 20 / L09__image21.png**。
- 原图：[打开](../_src/slides/media/L09__image21.png)；尺寸 729×287。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：Hannah Fry: AI has solved the Riemann hypothesis. Is maths going to die? 下方导语仅 psm11 较完整，psm6 漏读。这里是 PPT 展示的标题，不表示本报告确认黎曼猜想已被解决。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：columnist, die, fry, going, hannah, hardest, maths, newscientist, problem, pure, pursuit, solved。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image21__psm11.txt)

```text
NewScientist 7 |

Mathematics

Hannah Fry: AI has solved the Riemann

hypothesis. Is maths going to die?

After Al solved mathematics’ hardest problem, the Riemann hypothesis, columnist Hannah Fry wonders if

pure maths has a future as a human pursuit
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image21__psm6.txt)

```text
NewScientist 7‘). oe
Mathematics

Hannah Fry: AI has solved the Riemann
hypothesis. Is maths going to die?
Siizve
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `7 |` ↔ psm6 `7‘). oe`；psm11 `After Al solved mathematics’ hardest problem, the Riemann hypothesis, columnist Hannah Fry wonders if pure maths has a future as a human pursuit` ↔ psm6 `Siizve`。

### L09 · The Negro Motorist Green-Book 封面

- 出处：**L09.pptx / slide 8 / L09__image22.png**。
- 原图：[打开](../_src/slides/media/L09__image22.png)；尺寸 464×627。
- 可信度：主体中；遮挡和冲突处低；经下列看图表确认的关键定义/规格高。
- 人工判读：可辨书名、The United States Travel Bureau、Victor H Green — Publisher。小字列表错读严重，未据常识补全。1940 Edition 来自 L09 slide29 的 credits，而不是当前 OCR 成功读出；来源分开标注。
- 与本讲 PPT 文字比对：OCR 中未见于文本层的词形示例（可能含错字，不当作事实）：ave, barber, beauts, blam, bureau, cagperation, city, clubs, cutonstwe, dparfers, fiouses, gar。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L09__image22__psm11.txt)

```text
————————

% 4

2

>

~ NEGRO MOTORIST

,

I

}

G

REEN-BOOK

(

it

—

BLAM

=

Gar es

|}

Tuight- Clubs

testausants

Sewice - Stetiona

Cutonstwe

Tourist - Homes

Road Fiouses

Barber - Shops

Beauts »-DParfers

a

Prepared in cagperation with

|

The United States Travel Bureau

Victor HGreen — Publisher

|

9335 St, Nechelas, Ave.

New York City

—————
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L09__image22__psm6.txt)

```text
Se
Y . 6
|| Sy y A 25% :
wa
f - NEGRO MOTORIST \)
| GREEN-BOOK }
—_ ; Fitels eu.
“ -- Taverns cas Sy
Y Garages %,
Tu ght- Clubs 1!
| Restaurants |
Sewice- Stations | |
| | Ciutonatwe |
Tourist - Homes .
Koad Fiowses |
| Barter - Shops
Beau +-Poorbsus |
|
| Prepared i caoperakion with
| The United States Travel Bureau |
| VictorHGreen — Publisher |
| 938 St, Nachelas, Ave. New York City }
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `———————— % 4 2 > ~` ↔ psm6 `Se Y . 6 || Sy y A 25% : wa f -`；psm11 `, I` ↔ psm6 `\) | GREEN-BOOK`；psm11 `G REEN-BOOK ( it — BLAM = Gar es |} Tuight-` ↔ psm6 `—_ ; Fitels eu. “ -- Taverns cas Sy Y Garages %, Tu ght-`。

## 5. 无效图清单（OCR 无文字或乱码）

**页码复核**：下表 9 张标注“经 layout/master 引用链”的背景图保留原表的全讲页码。逐页核对实际使用的版式后，每讲仅第 1 页引用对应背景图。清单中 slides 记录核实页码，report_slides 保留原表页码。

以下均已运行两种 OCR。逐项列图名和页码，不把照片纹理产生的英文形状误算为内容。原始输出全部留在 raw/；少量可读招牌、衣服、品牌或水印不满足文字图阈值。

| 图片 | PPT | slide | 人工判读 / 排除理由 | 原始 OCR |
|---|---|---|---|---|
| L01__image1.png | L01.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image1__psm11.txt) / [6](evidence/raw/L01__image1__psm6.txt) |
| L01__image3.png | L01.pptx | 2, 15 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image3__psm11.txt) / [6](evidence/raw/L01__image3__psm6.txt) |
| L01__image4.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image4__psm11.txt) / [6](evidence/raw/L01__image4__psm6.txt) |
| L01__image5.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image5__psm11.txt) / [6](evidence/raw/L01__image5__psm6.txt) |
| L01__image6.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image6__psm11.txt) / [6](evidence/raw/L01__image6__psm6.txt) |
| L01__image7.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image7__psm11.txt) / [6](evidence/raw/L01__image7__psm6.txt) |
| L01__image8.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image8__psm11.txt) / [6](evidence/raw/L01__image8__psm6.txt) |
| L01__image9.jpg | L01.pptx | 5 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image9__psm11.txt) / [6](evidence/raw/L01__image9__psm6.txt) |
| L01__image11.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image11__psm11.txt) / [6](evidence/raw/L01__image11__psm6.txt) |
| L01__image12.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image12__psm11.txt) / [6](evidence/raw/L01__image12__psm6.txt) |
| L01__image13.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image13__psm11.txt) / [6](evidence/raw/L01__image13__psm6.txt) |
| L01__image14.png | L01.pptx | 9, 44 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image14__psm11.txt) / [6](evidence/raw/L01__image14__psm6.txt) |
| L01__image15.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image15__psm11.txt) / [6](evidence/raw/L01__image15__psm6.txt) |
| L01__image16.png | L01.pptx | 11 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image16__psm11.txt) / [6](evidence/raw/L01__image16__psm6.txt) |
| L01__image17.jpg | L01.pptx | 6 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image17__psm11.txt) / [6](evidence/raw/L01__image17__psm6.txt) |
| L01__image18.png | L01.pptx | 15 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image18__psm11.txt) / [6](evidence/raw/L01__image18__psm6.txt) |
| L01__image19.png | L01.pptx | 13 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image19__psm11.txt) / [6](evidence/raw/L01__image19__psm6.txt) |
| L01__image21.png | L01.pptx | 4 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image21__psm11.txt) / [6](evidence/raw/L01__image21__psm6.txt) |
| L01__image22.jpg | L01.pptx | 31 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image22__psm11.txt) / [6](evidence/raw/L01__image22__psm6.txt) |
| L01__image27.png | L01.pptx | 32 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image27__psm11.txt) / [6](evidence/raw/L01__image27__psm6.txt) |
| L01__image28.png | L01.pptx | 33 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image28__psm11.txt) / [6](evidence/raw/L01__image28__psm6.txt) |
| L01__image31.gif | L01.pptx | 30 | 照片/插画/标志/影视图；无足量可读正文；GIF 33 帧，仅检查首帧 | [11](evidence/raw/L01__image31__psm11.txt) / [6](evidence/raw/L01__image31__psm6.txt) |
| L01__image33.jpg | L01.pptx | 35 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image33__psm11.txt) / [6](evidence/raw/L01__image33__psm6.txt) |
| L01__image35.png | L01.pptx | 37 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image35__psm11.txt) / [6](evidence/raw/L01__image35__psm6.txt) |
| L01__image36.png | L01.pptx | 36 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image36__psm11.txt) / [6](evidence/raw/L01__image36__psm6.txt) |
| L01__image41.png | L01.pptx | 46 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image41__psm11.txt) / [6](evidence/raw/L01__image41__psm6.txt) |
| L01__image42.png | L01.pptx | 40, 43 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image42__psm11.txt) / [6](evidence/raw/L01__image42__psm6.txt) |
| L01__image43.jpg | L01.pptx | 49 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image43__psm11.txt) / [6](evidence/raw/L01__image43__psm6.txt) |
| L01__image44.png | L01.pptx | 14, 45 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image44__psm11.txt) / [6](evidence/raw/L01__image44__psm6.txt) |
| L01__image45.png | L01.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L01__image45__psm11.txt) / [6](evidence/raw/L01__image45__psm6.txt) |
| L01__image46.jpg | L01.pptx | 32 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image46__psm11.txt) / [6](evidence/raw/L01__image46__psm6.txt) |
| L01__image47.jpg | L01.pptx | 47 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L01__image47__psm11.txt) / [6](evidence/raw/L01__image47__psm6.txt) |
| L02__image1.png | L02.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image1__psm11.txt) / [6](evidence/raw/L02__image1__psm6.txt) |
| L02__image2.png | L02.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image2__psm11.txt) / [6](evidence/raw/L02__image2__psm6.txt) |
| L02__image3.png | L02.pptx | 13, 25, 38 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image3__psm11.txt) / [6](evidence/raw/L02__image3__psm6.txt) |
| L02__image4.png | L02.pptx | 11 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image4__psm11.txt) / [6](evidence/raw/L02__image4__psm6.txt) |
| L02__image7.png | L02.pptx | 2 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image7__psm11.txt) / [6](evidence/raw/L02__image7__psm6.txt) |
| L02__image9.png | L02.pptx | 3, 4, 33 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image9__psm11.txt) / [6](evidence/raw/L02__image9__psm6.txt) |
| L02__image10.png | L02.pptx | 30 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image10__psm11.txt) / [6](evidence/raw/L02__image10__psm6.txt) |
| L02__image11.png | L02.pptx | 18 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image11__psm11.txt) / [6](evidence/raw/L02__image11__psm6.txt) |
| L02__image13.png | L02.pptx | 12, 29 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image13__psm11.txt) / [6](evidence/raw/L02__image13__psm6.txt) |
| L02__image14.png | L02.pptx | 18, 19 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image14__psm11.txt) / [6](evidence/raw/L02__image14__psm6.txt) |
| L02__image15.png | L02.pptx | 15 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image15__psm11.txt) / [6](evidence/raw/L02__image15__psm6.txt) |
| L02__image17.png | L02.pptx | 21 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image17__psm11.txt) / [6](evidence/raw/L02__image17__psm6.txt) |
| L02__image19.jpg | L02.pptx | 14 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L02__image19__psm11.txt) / [6](evidence/raw/L02__image19__psm6.txt) |
| L02__image22.jpg | L02.pptx | 31 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L02__image22__psm11.txt) / [6](evidence/raw/L02__image22__psm6.txt) |
| L02__image24.png | L02.pptx | 5 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L02__image24__psm11.txt) / [6](evidence/raw/L02__image24__psm6.txt) |
| L02__image26.jpg | L02.pptx | 36 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L02__image26__psm11.txt) / [6](evidence/raw/L02__image26__psm6.txt) |
| L02__image28.png | L02.pptx | 17 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L02__image28__psm11.txt) / [6](evidence/raw/L02__image28__psm6.txt) |
| L03__image1.png | L03.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image1__psm11.txt) / [6](evidence/raw/L03__image1__psm6.txt) |
| L03__image2.png | L03.pptx | 2, 22, 25 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image2__psm11.txt) / [6](evidence/raw/L03__image2__psm6.txt) |
| L03__image3.png | L03.pptx | 5, 21, 28 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image3__psm11.txt) / [6](evidence/raw/L03__image3__psm6.txt) |
| L03__image4.png | L03.pptx | 4 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image4__psm11.txt) / [6](evidence/raw/L03__image4__psm6.txt) |
| L03__image6.png | L03.pptx | 16 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image6__psm11.txt) / [6](evidence/raw/L03__image6__psm6.txt) |
| L03__image8.png | L03.pptx | 9 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image8__psm11.txt) / [6](evidence/raw/L03__image8__psm6.txt) |
| L03__image15.png | L03.pptx | 29 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image15__psm11.txt) / [6](evidence/raw/L03__image15__psm6.txt) |
| L03__image16.png | L03.pptx | 14 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image16__psm11.txt) / [6](evidence/raw/L03__image16__psm6.txt) |
| L03__image19.png | L03.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image19__psm11.txt) / [6](evidence/raw/L03__image19__psm6.txt) |
| L03__image21.jpg | L03.pptx | 19, 20 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L03__image21__psm11.txt) / [6](evidence/raw/L03__image21__psm6.txt) |
| L03__image22.png | L03.pptx | 26 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L03__image22__psm11.txt) / [6](evidence/raw/L03__image22__psm6.txt) |
| L03__image24.jpg | L03.pptx | 19, 20 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L03__image24__psm11.txt) / [6](evidence/raw/L03__image24__psm6.txt) |
| L04__image1.png | L04.pptx | 1, 2, 3, 4, 5（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L04__image1__psm11.txt) / [6](evidence/raw/L04__image1__psm6.txt) |
| L04__image2.png | L04.pptx | 4 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L04__image2__psm11.txt) / [6](evidence/raw/L04__image2__psm6.txt) |
| L04__image4.png | L04.pptx | 3 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L04__image4__psm11.txt) / [6](evidence/raw/L04__image4__psm6.txt) |
| L04__image5.png | L04.pptx | 5 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L04__image5__psm11.txt) / [6](evidence/raw/L04__image5__psm6.txt) |
| L04__image6.png | L04.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L04__image6__psm11.txt) / [6](evidence/raw/L04__image6__psm6.txt) |
| L04__image7.png | L04.pptx | 2 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L04__image7__psm11.txt) / [6](evidence/raw/L04__image7__psm6.txt) |
| L04__image8.png | L04.pptx | 4 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L04__image8__psm11.txt) / [6](evidence/raw/L04__image8__psm6.txt) |
| L04__image9.png | L04.pptx | 2 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L04__image9__psm11.txt) / [6](evidence/raw/L04__image9__psm6.txt) |
| L05__image3.png | L05.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image3__psm11.txt) / [6](evidence/raw/L05__image3__psm6.txt) |
| L05__image6.png | L05.pptx | 2, 6 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image6__psm11.txt) / [6](evidence/raw/L05__image6__psm6.txt) |
| L05__image7.png | L05.pptx | 4, 5 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image7__psm11.txt) / [6](evidence/raw/L05__image7__psm6.txt) |
| L05__image8.jpg | L05.pptx | 18, 20 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L05__image8__psm11.txt) / [6](evidence/raw/L05__image8__psm6.txt) |
| L05__image9.jpg | L05.pptx | 18, 19 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L05__image9__psm11.txt) / [6](evidence/raw/L05__image9__psm6.txt) |
| L05__image11.png | L05.pptx | 14, 22 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image11__psm11.txt) / [6](evidence/raw/L05__image11__psm6.txt) |
| L05__image14.png | L05.pptx | 8, 10, 11 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L05__image14__psm11.txt) / [6](evidence/raw/L05__image14__psm6.txt) |
| L05__image15.png | L05.pptx | 16, 28, 29 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image15__psm11.txt) / [6](evidence/raw/L05__image15__psm6.txt) |
| L05__image17.jpg | L05.pptx | 28 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L05__image17__psm11.txt) / [6](evidence/raw/L05__image17__psm6.txt) |
| L05__image20.png | L05.pptx | 12, 17 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image20__psm11.txt) / [6](evidence/raw/L05__image20__psm6.txt) |
| L05__image21.png | L05.pptx | 5 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L05__image21__psm11.txt) / [6](evidence/raw/L05__image21__psm6.txt) |
| L05__image22.png | L05.pptx | 24, 25, 26 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L05__image22__psm11.txt) / [6](evidence/raw/L05__image22__psm6.txt) |
| L06__image1.png | L06.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image1__psm11.txt) / [6](evidence/raw/L06__image1__psm6.txt) |
| L06__image2.png | L06.pptx | 2, 3, 5, 6, 13, 17, 18, 19, 20, 21, 22, 23 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image2__psm11.txt) / [6](evidence/raw/L06__image2__psm6.txt) |
| L06__image4.png | L06.pptx | 3, 8, 9, 10, 11 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image4__psm11.txt) / [6](evidence/raw/L06__image4__psm6.txt) |
| L06__image6.png | L06.pptx | 4, 12, 25 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image6__psm11.txt) / [6](evidence/raw/L06__image6__psm6.txt) |
| L06__image7.png | L06.pptx | 7, 40 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image7__psm11.txt) / [6](evidence/raw/L06__image7__psm6.txt) |
| L06__image8.jpg | L06.pptx | 7 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L06__image8__psm11.txt) / [6](evidence/raw/L06__image8__psm6.txt) |
| L06__image11.png | L06.pptx | 16 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image11__psm11.txt) / [6](evidence/raw/L06__image11__psm6.txt) |
| L06__image13.png | L06.pptx | 14, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image13__psm11.txt) / [6](evidence/raw/L06__image13__psm6.txt) |
| L06__image15.png | L06.pptx | 24 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image15__psm11.txt) / [6](evidence/raw/L06__image15__psm6.txt) |
| L06__image16.png | L06.pptx | 29 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image16__psm11.txt) / [6](evidence/raw/L06__image16__psm6.txt) |
| L06__image19.png | L06.pptx | 15, 28 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image19__psm11.txt) / [6](evidence/raw/L06__image19__psm6.txt) |
| L06__image21.png | L06.pptx | 33 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L06__image21__psm11.txt) / [6](evidence/raw/L06__image21__psm6.txt) |
| L06__image22.png | L06.pptx | 37, 38 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image22__psm11.txt) / [6](evidence/raw/L06__image22__psm6.txt) |
| L06__image23.png | L06.pptx | 39 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image23__psm11.txt) / [6](evidence/raw/L06__image23__psm6.txt) |
| L06__image27.png | L06.pptx | 39 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image27__psm11.txt) / [6](evidence/raw/L06__image27__psm6.txt) |
| L06__image30.jpg | L06.pptx | 35 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L06__image30__psm11.txt) / [6](evidence/raw/L06__image30__psm6.txt) |
| L06__image31.png | L06.pptx | 38 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image31__psm11.txt) / [6](evidence/raw/L06__image31__psm6.txt) |
| L06__image34.png | L06.pptx | 39 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image34__psm11.txt) / [6](evidence/raw/L06__image34__psm6.txt) |
| L06__image35.png | L06.pptx | 39 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L06__image35__psm11.txt) / [6](evidence/raw/L06__image35__psm6.txt) |
| L07__image1.png | L07.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image1__psm11.txt) / [6](evidence/raw/L07__image1__psm6.txt) |
| L07__image2.png | L07.pptx | 2, 3, 24, 25, 26, 27, 28, 29, 30, 31 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image2__psm11.txt) / [6](evidence/raw/L07__image2__psm6.txt) |
| L07__image3.png | L07.pptx | 3, 15 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image3__psm11.txt) / [6](evidence/raw/L07__image3__psm6.txt) |
| L07__image4.png | L07.pptx | 4 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image4__psm11.txt) / [6](evidence/raw/L07__image4__psm6.txt) |
| L07__image6.png | L07.pptx | 11, 18, 19, 20, 21, 22 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image6__psm11.txt) / [6](evidence/raw/L07__image6__psm6.txt) |
| L07__image7.jpg | L07.pptx | 16 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L07__image7__psm11.txt) / [6](evidence/raw/L07__image7__psm6.txt) |
| L07__image9.png | L07.pptx | 16 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image9__psm11.txt) / [6](evidence/raw/L07__image9__psm6.txt) |
| L07__image15.png | L07.pptx | 17, 23 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image15__psm11.txt) / [6](evidence/raw/L07__image15__psm6.txt) |
| L07__image16.jpg | L07.pptx | 24 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L07__image16__psm11.txt) / [6](evidence/raw/L07__image16__psm6.txt) |
| L07__image17.png | L07.pptx | 32 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L07__image17__psm11.txt) / [6](evidence/raw/L07__image17__psm6.txt) |
| L07__image23.png | L07.pptx | 33 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L07__image23__psm11.txt) / [6](evidence/raw/L07__image23__psm6.txt) |
| L08__image1.jpg | L08.pptx | 13 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L08__image1__psm11.txt) / [6](evidence/raw/L08__image1__psm6.txt) |
| L08__image2.png | L08.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image2__psm11.txt) / [6](evidence/raw/L08__image2__psm6.txt) |
| L08__image3.png | L08.pptx | 16 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image3__psm11.txt) / [6](evidence/raw/L08__image3__psm6.txt) |
| L08__image4.jpg | L08.pptx | 14, 15 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L08__image4__psm11.txt) / [6](evidence/raw/L08__image4__psm6.txt) |
| L08__image5.png | L08.pptx | 5 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L08__image5__psm11.txt) / [6](evidence/raw/L08__image5__psm6.txt) |
| L08__image8.png | L08.pptx | 2, 17, 18, 19, 20, 23, 24, 25, 26 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image8__psm11.txt) / [6](evidence/raw/L08__image8__psm6.txt) |
| L08__image10.png | L08.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image10__psm11.txt) / [6](evidence/raw/L08__image10__psm6.txt) |
| L08__image11.png | L08.pptx | 6 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image11__psm11.txt) / [6](evidence/raw/L08__image11__psm6.txt) |
| L08__image12.jpg | L08.pptx | 23 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L08__image12__psm11.txt) / [6](evidence/raw/L08__image12__psm6.txt) |
| L08__image13.png | L08.pptx | 11, 12 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L08__image13__psm11.txt) / [6](evidence/raw/L08__image13__psm6.txt) |
| L08__image15.png | L08.pptx | 4, 5, 21 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image15__psm11.txt) / [6](evidence/raw/L08__image15__psm6.txt) |
| L08__image16.png | L08.pptx | 22 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L08__image16__psm11.txt) / [6](evidence/raw/L08__image16__psm6.txt) |
| L09__image1.png | L09.pptx | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29（经 layout/master 引用链，非逐页可见性证明） | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image1__psm11.txt) / [6](evidence/raw/L09__image1__psm6.txt) |
| L09__image2.png | L09.pptx | 2, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image2__psm11.txt) / [6](evidence/raw/L09__image2__psm6.txt) |
| L09__image3.png | L09.pptx | 4 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L09__image3__psm11.txt) / [6](evidence/raw/L09__image3__psm6.txt) |
| L09__image5.png | L09.pptx | 10 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image5__psm11.txt) / [6](evidence/raw/L09__image5__psm6.txt) |
| L09__image8.jpg | L09.pptx | 13 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L09__image8__psm11.txt) / [6](evidence/raw/L09__image8__psm6.txt) |
| L09__image10.png | L09.pptx | 4, 5, 6, 7, 8, 9 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image10__psm11.txt) / [6](evidence/raw/L09__image10__psm6.txt) |
| L09__image13.png | L09.pptx | 17 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image13__psm11.txt) / [6](evidence/raw/L09__image13__psm6.txt) |
| L09__image15.png | L09.pptx | 25, 26, 27, 28 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image15__psm11.txt) / [6](evidence/raw/L09__image15__psm6.txt) |
| L09__image16.png | L09.pptx | 3 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image16__psm11.txt) / [6](evidence/raw/L09__image16__psm6.txt) |
| L09__image17.png | L09.pptx | 24 | 装饰纹理/色条，无实质文字 | [11](evidence/raw/L09__image17__psm11.txt) / [6](evidence/raw/L09__image17__psm6.txt) |
| L09__image18.png | L09.pptx | 4 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L09__image18__psm11.txt) / [6](evidence/raw/L09__image18__psm6.txt) |
| L09__image20.png | L09.pptx | 22 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L09__image20__psm11.txt) / [6](evidence/raw/L09__image20__psm6.txt) |
| L09__image23.png | L09.pptx | 7, 9 | 照片/插画/标志/影视图；无足量可读正文 | [11](evidence/raw/L09__image23__psm11.txt) / [6](evidence/raw/L09__image23__psm6.txt) |

## 6. 短文本与需人工看图（不计入正式有效图统计）

保留有教学意义但未达到英文词数门槛的图，以及明显结构图的 OCR 失败记录；避免把它们混入照片清单后永久漏掉。

### L01 · 神经网络示意图

- 出处：L01.pptx / slide 32 / L01__image34.png。
- 原图：[打开](../_src/slides/media/L01__image34.png)。
- 可信度：低至中；人工判读：需人工看图：连线严重干扰 OCR。直接看图可辨输入 Welcome! Please have a，输出候选 seat、drink、cookie、snack，中间还有省略项；不根据连线猜权重或概率。裁剪补跑原文另存。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L01__image34__psm11.txt)

```text
©

KS;

seat

Nhe.

V

Lf

<

X/LA

Or

YY

\

\

Q)

VY

op

4,

cf

/

\

uy,

7-X

\

7

I /

Sy,

Vex

KY

LKVI

Y,

IN

LOA

LQ YK

X

“

/

II

ey,

f

Welcome!

he

WOE

>

/

©

WOK

Ap

X

e

:

Li

va

gh

Please

havea

Le

La

f-

{

YS

N

4

KA

Ke

X

Y

AX

c/

}

"

KX

A

LARS

A KX

\7

NS

LR

D

7

WS

,

4

4,

AN

A

\

W

NY

<

YK K

LK

x

AIDS

Z|

Y

f

L

Y

“A

‘

XN

\\

H/

L

AX

x

AWN

N

INT

©

~//

Kx

AS

\\

\ ~

eS

<x

Wo

\ Lp

)

Y-

Z

y

N\

\\

\

Ww

ZB

\

N\

nd

Vv

\

Oo

PS

<i

L——N

7
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L01__image34__psm6.txt)

```text
OO KF
NS fo \ Ls
e UGS S LAN NS AMT
oe NON AA VAN ONY WA 7
e LIES O LRN @ LRN e LCD
Oe FRA
INe NN
```

</details>

<details><summary>OCR 原文：input · psm 11</summary>

重跑文件（下方保留旧摘录）：[打开](evidence/raw/L01__image34__input_psm11.txt)

```text
Welcome!

Please

nave a
```

</details>

<details><summary>OCR 原文：outputs · psm 11</summary>

重跑文件（下方保留旧摘录）：[打开](evidence/raw/L01__image34__outputs_psm11.txt)

```text
I | seat it
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `© KS; seat Nhe. V Lf < X/LA Or YY` ↔ psm6 `OO KF NS fo`；psm11 `\ Q) VY op 4, cf / \ uy, 7-X \` ↔ psm6 `Ls e UGS S LAN NS AMT oe NON AA VAN ONY WA`；psm11 `I / Sy, Vex KY LKVI Y, IN LOA LQ YK X “ / II ey, f Welcome! he WOE > / © WOK Ap X` ↔ psm6 ``。

### L06 · Citizen 地图告警截图

- 出处：L06.pptx / slide 34 / L06__image17.png。
- 原图：[打开](../_src/slides/media/L06__image17.png)。
- 可信度：低至中；人工判读：少量可读英文：HOTEL EVACUATED, CARBON MONOXIDE EMERGENCY；Firefighters on scene have evacuated 110 guests. 地图大部分文字仍乱码；110 是界面陈述，未外部核验。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image17__psm11.txt)

```text
‘

1" “Ona

‘al

“ss

pal

¥

om

ater

a 7

aay ———-_—_

a”

—_—— —

ed

_*

|

>

*e

pom)

— eee

teats

Ao

i

a

— rs

0 on

———— fw

to

| haat

; rer .

7

2 «@

=

meee | ms Ir — )

——

— ipa

i _ i.

ope

mm Th

ie

\-b

A (sk

> mo

6 WE,

= |

= hy

eee

dle

*

HOTEL EVACUATED, CARBON

MONOXIDE EMERGENCY

t Market Street & Van Ness Ave

2 rer ago

Firefighters om scene have evacuated 110 guests.

nee tok’
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image17__psm6.txt)

```text
©
| x
“4. _
. < “ me “eng, 4
| wy, f _ |
aafies ¥, 7 :
sj [
| ee ae ci
hes ea Let ote —
- } 3 (in Le m 9
Bete ae parent er
—@—— Se ' ee ae
ear eee oo Oy.
ES ee URE reetes t } eens |
= pine OO . ep
= exter ee
“ae fr  @ wate
Le sygmawen  erone
A ys | PT ane en my
ee oe A
— nee ye
Bike Spe, s 5-7 | a
HOTEL EVACUATED, CARBON
MONOXIDE EMERGENCY
‘7 Market Street & Van Ness Ave J mere ago
Firefighters on scene have evacuated 110 guests.
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `‘ 1" “Ona ‘al “ss pal ¥ om ater a` ↔ psm6 `© | x “4. _ . < “ me “eng, 4 | wy, f _ | aafies ¥,`；psm11 `aay ———-_—_ a” —_——` ↔ psm6 `: sj [ | ee ae ci hes ea Let ote`；psm11 `ed _* | > *e pom) —` ↔ psm6 `- } 3 (in Le m 9 Bete ae parent er —@—— Se ' ee ae ear`。

### L06 · Twitter 卡通人物缩略图案例

- 出处：L06.pptx / slide 39 / L06__image24.png。
- 原图：[打开](../_src/slides/media/L06__image24.png)。
- 可信度：低至中；人工判读：短文本：I wonder if Twitter does this to fictional characters too. 标签 Lenny / Carl。少于 20 个正常英文词，不计有效文字图。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image24__psm11.txt)

```text
Jordan Simonovski

—

@_jsimonovski

| wonder if Twitter does this to fictional characters too

Carl

Lenny

ay a

i

to

yon

ee

9:50 PM - Sep 19, 2020 - Twitter Web App
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image24__psm6.txt)

```text
Em Jordan Simonovski tee
@_jsimonovski
| wonder if Twitter does this to fictional characters too.
Lenny Carl
S=
yo
a
jo |
| |
|
———
9:50 PM - Sep 19, 2020 - Twitter Web App
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `Em`；psm11 `—` ↔ psm6 `tee`；psm11 `too` ↔ psm6 `too. Lenny`。

### L06 · Twitter 人像缩略图案例

- 出处：L06.pptx / slide 37, 38 / L06__image25.png。
- 原图：[打开](../_src/slides/media/L06__image25.png)。
- 可信度：低至中；人工判读：短文本：Trying a horrible experiment... Which will the Twitter algorithm pick: Mitch McConnell or Barack Obama? 日期行错读，不补。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image25__psm11.txt)

```text
Oe

Trying a horrible experiment...

Which will the Twitter algorithm pick: Mitch McConnell

or Barack Obama?

\S

es

va

NG

+N,

=

h :

RNG

|

ars

“Py

yr

Turtter VWs
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image25__psm6.txt)

```text
¢) Tony “Abolish ICE" Arcieri 48 ose
Trying a horrible experiment...
Which will the Twitter algorithm pick: Mitch McConnell
or Barack Obama?
| |
- , f . ~ a
7 LNG ee,
hay 2
| SS
S05 PM -Sep 19, 202) - Turtter Wed Ann
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `Oe` ↔ psm6 `¢) Tony “Abolish ICE" Arcieri 48 ose`；psm11 `\S es va NG +N, = h : RNG` ↔ psm6 ``；psm11 `ars “Py yr` ↔ psm6 `| - , f . ~ a 7 LNG ee, hay 2 | SS S05 PM -Sep 19, 202) -`。

### L06 · Twitter 两图预览实验

- 出处：L06.pptx / slide 39 / L06__image28.png。
- 原图：[打开](../_src/slides/media/L06__image28.png)。
- 可信度：低至中；人工判读：短文本：I’m doing a test. I want you all to tell me what you see in the preview for both pics. 含人名/界面词可过自动阈值，正文不足 20 个英文词，不计正式文字图。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image28__psm11.txt)

```text
Cow Momma

Diy,

@Cow_ Momma

I'm doing a test.

| want you all to tell me what you see in the preview for

both pics.

11:39 AM - Sep 20, 2020 - Twitter for iPad
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image28__psm6.txt)

```text
Cow Momma ose
> @Cow_Momma
I'm doing a test.
| want you all to tell me what you see in the preview for
both pics.

’ -
4 +

11:39 AM - Sep 20, 2020 - Twitter for iPad
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `Diy, @Cow_ Momma` ↔ psm6 `ose > @Cow_Momma`；psm11 `` ↔ psm6 `’ - 4 +`。

### L06 · Twitter 丹麦语实验截图

- 出处：L06.pptx / slide 39 / L06__image32.png。
- 原图：[打开](../_src/slides/media/L06__image32.png)。
- 可信度：低至中；人工判读：非英文短文本，eng 模型有重音错读：Et eksperiment i Twitters thumbnail-beskæring. Hvem er på billederne? 这是看图判读；不推断裁剪实验结论。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L06__image32__psm11.txt)

```text
Rasmus Midjord dot dk

£

@rasmusmidjord

Et eksperiment i Twitters thumbnail-beskezering. Hvem

er pa billederne?

Translate Tweet

=,

a

=

c /

ws

\/

Z|

——_. ~~

———

12:14 AM - Sep 20, 2020 « Twitter Web App
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L06__image32__psm6.txt)

```text
. Rasmus Midjord dot dk eee
: @rasmusmidjord
Et eksperiment i Twitters thumbnail-beskezering. Hvem
er pa billederne?
Translate Tweet
om a)
a ‘f
ae 4%
/ f , mi ;
K./ A .
eh
12:14 AM - Sep 20, 2020 « Twitter Web App
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `` ↔ psm6 `.`；psm11 `£` ↔ psm6 `eee :`；psm11 `=,` ↔ psm6 `om a)`。

### L07 · Pirate Translator 页面

- 出处：L07.pptx / slide 27 / L07__image14.png。
- 原图：[打开](../_src/slides/media/L07__image14.png)。
- 可信度：低至中；人工判读：短文本可辨 Pirate Translator、Type somethin’ below and we’ll turn it into proper pirate talk!、Ahoy! Type yer input here.、Translate, Arrr!。默认 OCR 漏了输入框和按钮，不补进 OCR 原文。

<details><summary>OCR 原文：3000px RGB · psm 11</summary>

原始文件：[打开](evidence/raw/L07__image14__psm11.txt)

```text
Ea

Pirate Translator

Type somethin’ below and we'll turn it into proper pirate talk!
```

</details>

<details><summary>OCR 原文：3000px RGB · psm 6</summary>

原始文件：[打开](evidence/raw/L07__image14__psm6.txt)

```text
eo
Pirate Translator
Type somethin’ below and we'll turn it into proper pirate talk!
```

</details>

- 交叉验证：**OCR 不确定**：两模式存在读数或排列差异，两版全文均已保留；下列差异仅为抽样，不能代替全文核对。
- 差异样例：psm11 `Ea` ↔ psm6 `eo`。

## 7. 验收与复现

- [x] 167 张原图全部扫描；两个派生放大文件有明确排除理由。
- [x] 每张原图有两种模式的原始 txt、TSV、stderr；全部记录有 PPT 与页码或继承引用说明。
- [x] NIST 四功能定义已收录；recognized 经多模式和原图复核。
- [x] 图像逐一记录；OCR 原文与人工判读分开；冲突读数保留。
- [x] 照片/插画/装饰纹理清单完整；短文字和框架图失败项另列。
- [x] 未对遮挡、缺字、脚注、截断内容作猜测补全。

复现脚本：[ocr_pipeline.py](evidence/ocr_pipeline.py)、[refine.py](evidence/refine.py)、[build_report.py](evidence/build_report.py)。使用 Python 3.10+、Pillow 和 Tesseract 5.2.0（eng），按顺序运行三个脚本。前两个脚本重跑批量识别、灰度及裁剪复核，第三个从 PPT 核对页码、重建清单并检查本文链接。脚本保留原图与本文的人工判读。
