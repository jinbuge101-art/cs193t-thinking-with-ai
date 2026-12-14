# L06 · PPT 补遗（字幕稿未覆盖的内容）

> 对应 PPT：`_src/slides/L06.pptx`，共 41 页；页码按文件内实际顺序。
> 定位：补足字幕读书稿缺少的原图定义、政策分级完整条目、专名及出处；已覆盖的流程只补页码和差异。
> 核对材料：PPT 文字层、内嵌图片、L06 原字幕及 `notes/L06_VibeCoding_风险_评估.md`。尤其核对文字提取漏掉的第 39 页。

## 1. PPT 独有的结构图（转成文字/表格）

### NIST AI RMF 原图

第 18 页的图把 **Govern 放在中心**，Map、Measure、Manage 分布在外圈并由圆环联系。原稿已有四项中文解释，这里补图内原文和拓扑关系，而非重复扩展原则（PPT 第 18 页，图源 NIST 报告第 20 页，U.S. Department of Commerce，2023）。

| 图中位置 | 原文 | 图义的中文转写 |
|---|---|---|
| 外圈 Map | Context is recognized and risks related to context are identified | 识别使用情境及与情境关联的风险 |
| 外圈 Measure | Identified risks are assessed, analyzed, or tracked | 评估、分析或跟踪已识别风险 |
| 外圈 Manage | Risks are prioritized and acted upon based on a projected impact | 根据预期影响排优先级并采取行动 |
| 中心 Govern | A culture of risk management is cultivated and present | 培育并实际拥有风险管理文化 |

圆环没有把治理画成排在管理之后的一次性终点。第 19–22 页逐次在同一图旁增加讲师注释：Map 对应上讲的最坏情景活动；Measure 要为每个需监测的对象寻找测法；Manage 必须实施缓解；Govern 要防止政策停留在无人阅读的纸上。这些是框架与课程作业之间的定位关系（PPT 第 19–22 页）。

### 生命周期图的实际节点

第 23 页使用 NIST 报告第 11 页的截段图，节点为：Plan and Design → Collect and Process Data → Build and Use Model → Verify and Validate；随后是 Deploy and Use → Operate and Monitor → Use or Impacted by（PPT 第 23 页）。最后的英文按原图保留，意在把实际使用者与受影响者纳入视野。投影片明确说该图没有画出的 decommissioning 也在 RMF 要求内，不能把图示终点理解为无需退役安排。

第 6 页还画出两条路线：反复向 AI 索取议员法案信息；或只用一次 AI 生成查询仪表盘，之后通过软件工具取得信息。原稿已有这一观点，图中特别值得补的是第二条路线把 AI 留在工具制造环节，不声称仪表盘每次运行必须再次调用 LLM（PPT 第 6 页）。

## 2. PPT 独有的表格与数据

### Stanford 数据分类的完整条目

原稿明确留下“中间级别名称及完整定义字幕未明确”的空缺。PPT 第 26 页写的是 **Moderate Risk**。以下是该页列举项，不扩大为现行完整政策。

| 类别 | PPT 所列数据 |
|---|---|
| High Risk | 健康信息（含 PHI）；医保保单 ID；社会安全号码；信用卡号码；金融账户号码；出口管制信息；驾驶证号码；护照与签证号码；捐赠者联系方式及非公开捐赠信息 |
| Moderate Risk | 未发表研究数据（数据所有者酌定）；学生记录与入学申请；教职工求职材料、人事档案、福利、薪资、生日、个人联系方式；非公开政策及手册；非公开合同；内部备忘录与邮件、非公开报告、预算、计划、财务信息；学校及雇员 ID；Project/Task/Award（PTA）号码；校园基础设施工程、设计及运营信息 |
| Low Risk | 研究数据（数据所有者酌定）；SUNet IDs；获准无 SUNet 登录公开的学校网站信息；所有者指定公开的政策手册；招聘启事；未在 StanfordYou 标为 private 的学校联系信息；public domain 信息；公开校园地图 |

这里“研究数据”可出现在不同级别，原页明确保留数据所有者判断，不应机械按文件类型分类。原页也没有附带“哪个产品可处理哪个级别”的完整批准矩阵。

### 其他新增的精确信息

NIST 的制定时间线是国会于 2021 年要求制定、框架于 2023 年发布（PPT 第 17 页）。第 41 页署名指出 **Elham Tabassi** 是负责 NIST AI RMF 的牵头官员。原稿谈框架内容却没有留下这些溯源信息。

Twitter 例子的页面只写新裁剪功能于 2020 年夏季推出，并用 Mitch McConnell 与 Barack Obama 交换上下位置的图片作对照（PPT 第 37–38 页）。没有给样本总量、偏差百分比、显著性或准确率，不能补成统计数据。第 39 页另含真人与动画角色的换位图片和推文结果，是文字提取完全漏掉的视觉延伸。

## 3. PPT 上的确切引用与出处

> “Fully give in to the vibes, embrace exponentials, and forget that the code even exists.”
>
> — Andrej Karpathy（2025），PPT 第 4 页。

第 5 页明确说 vibe coding 一词由 Karpathy 于 2025 年 2 月提出，并写明本课用该词泛指 AI 生成代码；不能把开篇的放手式原话当成整讲建议的工程规范（PPT 第 4–5 页）。

> “I say we take off and nuke the entire site from orbit. It's the only way to be sure.”
>
> — Ellen Ripley，由 Sigourney Weaver 饰演，James Cameron 编剧，*Aliens*（1986），PPT 第 16 页。

> “Avoid inputting data into generative AI about others that you wouldn’t want them to input about you.”
>
> — Stanford Responsible AI page（2023），PPT 第 27 页。

来源入口由 PPT 第 41 页内嵌链接补出：[Data Risk Classifications](https://uit.stanford.edu/guide/riskclassifications)、[Responsible AI at Stanford](https://uit.stanford.edu/security/responsibleai)。它们是投影片提供的回查地址，本次未作联网更新。Citizen 案例的作者是 **Ruha Benjamin**，作品 *The New Jim Code*；对应 [Berkeley 演讲入口](https://belonging.berkeley.edu/video-ruha-benjamin-new-jim-code-race-carceral-technoscience-and-liberatory-imagination) 来自第 41 页，截图署名见第 34 页。

## 4. 课堂互动设计

第 14 页的裁员题是完整的反事实陷阱：员工合同为 12 个月，使用前 3 个月预测后 9 个月；去年的数据随机分半，训练与验证分开，验证表现完美；部署后按预测裁员，满 12 个月留下者表现都很好。问题不是“准确率是多少”，而是监控计划为什么仍可能失败（所有时长及数据划分来自 PPT 第 14 页）。第 15 页揭示 survivorship bias 与 counterfactual；已被辞退的人没有后续本公司表现，留下者好不能证明辞退决定全对。

第 37 页先问裁剪结果是否只是优先选图片上方，第 38 页交换位置后仍显示 McConnell，排除这一简单替代解释。第 39 页用其他人像、不同服饰和动画角色继续展示换位对照。练习目标是提出可以被对照推翻的解释，而不是凭单个预览直接断言模型内部原因。图片中没有实验方法的完整控制说明，保留这一限度。

第 40 页要求从亲自用过的 AI 中选出好奇、沮丧、惊讶或担忧的行为，再提出可以加深理解的 evaluation。它是开放题，没有“选某个 benchmark 即正确”的标准选项（PPT 第 40 页）。

## 5. 讲师用这些页面讲了什么（补字幕的口语缺漏）

Prepare / Vibe code / Review 的分步页码分别为第 9、10、11 页。第 10 页让新金鱼执行 scope，第 11 页另让新金鱼同时读取 scope 与代码作审查；审查还明确提示可以表达对偏离规格或低质量的怀疑，以减轻 sycophancy。原稿已有流程，新增价值是把“谁收到什么材料”定位到具体页面，便于回看。

第 17 页不是提供一把统一的安全尺，而是把 RMF 定位为组织设计自己 measuring sticks 与 processes 的问题清单。配合第 18 页中心治理图，能够看出这既要求测量，也要求有人真的在组织内使用测量结果。不能因本课安排成逐页讲解，就把四个功能固化成只走一遍的瀑布流程。

## 6. 字幕与 PPT 的冲突点

未发现本次抽查项目的实质冲突。原稿关于中间风险类别“未明确”的表述是字幕材料的缺漏，现在可由 PPT 第 26 页补为 Moderate Risk；原稿对 Govern 标签的推定，也由第 18 页图片直接确认。这两项属于新增证据，不是讲师前后给出相反说法。
