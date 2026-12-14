# A8 · APIs and API Keys

> 官方原文依据：[assignment8-apis.pdf](../_src/pdf/assignment8-apis.pdf)（3页）
> 原版要求：提交期末进展，六个示例或自选项目中尝试一项 API 集成，反思请求/响应与挑战。
> 本版改造：用无需密钥的免费公开天气 API 完成真实外部请求；另提供本地认证演示，明确不等于商业 API 授权。
> 标记约定：【PDF 原文】为忠实转述（非逐字引语）；【课程/官方网页】为补充来源；【改造建议/推断】为本版新增。

## 1. 这份作业在训练什么

【PDF 原文要点】让自己的 app 连接外部能力，理解 API key 授权并关联账户/项目用量。范围应让新手或熟手都学到新东西。

【改造边界】“没有付费 Key”不能通过假响应冒充真实 API。下面分公开外部 API 与本地认证两部分：前者验证网络集成，后者解释密钥授权；二者功能不同。

## 2. 原版完整要求（照着 PDF 逐条列，不许漏）

【PDF 原文逐项对应】

1. Part 1：交项目短更新：和谁合作；已经做什么、剩余计划；是否会为项目自豪，若否需要什么帮助。Week 9 与伙伴分享，Week 10 给 TA 评分。
2. 项目展示：原文通知 Dec 8 15:30，36×42 英寸海报，尽量有 demo。结合期末网页：demo 为加分展示形式，**不强制**。
3. Part 2：从 slides 示例或自己的项目选 **一项** API 集成即可；建议先第一个，再有余力加 stretch：

| 选项 | 原文范围 | 拓展/新增概念 |
|---|---|---|
| Fridge helper（初级） | 输入食材，三份餐食建议 | 可选收藏/购物清单 |
| Interview practice（中级） | 三个文本面试问题+反馈 | 历史与步骤序列 |
| Game character（高级） | 一个角色、一条线索 | 知识、玩家进度、代码强制规则 |
| DIY campus map（中级） | 五个地点、手填笔记 | 坐标、自有地点数据 |
| Club event finder（中到高级） | 单一来源、地点/日期过滤 | 变动数据、缺失/空结果 |
| Meet in middle（高级） | 两个出发点、比较三个场所 | 多服务请求与交通时间 |

4. 该活动当时无单独提交，但会在反思说明尝试了什么；不要求六项全做。
5. Part 3：**4–6 句**反思，覆盖做了/尝试什么、哪个 API、成功的部分（app 发什么、收什么）、一个挑战及下一步。
6. 最终两项：API build reflection、final project update；Nov 15 周日23:59。余时做期末。


### PDF 原文核对底稿（英文逐页；非额外交付）

以下直接从本地官方作业 PDF 提取；保留原文步骤、示例、链接、可选项与提交措辞，便于对照上面的中文改写。抽取不能表达截图，配置界面请打开原 PDF；这里没有将英文底稿当作中文操作说明。

#### assignment8-apis.pdf


**PDF 第 1 页**

```text
Tutorial & Assignment Week 8- 
APIs and API Keys 
Goals: Connect your own app to an external service and understand what the API 
key makes possible. 
Due: Submit the indicated portions on Gradescope by Sunday Nov. 15th at 
11:59pm, and be ready to discuss your work with your TA in Week 9. 
 
Hi all! You have used a coding agent to help build things. This week, we will explore how those things 
can use capabilities from other services. An API lets your code request something, such as an AI 
response, map data, or event listings. An API key authorizes access to a service and connects usage to an 
account or project. 
In tutorial, we will walk through examples with different levels of difficulty. Then you will choose one to 
try or add an API feature to your final project. Pick a scope that gives you something new to learn, 
whether this is your first API call or you already use APIs. 
Assignment outline: 
This document is intended to be started in tutorial and completed for homework if necessary. Work 
through it in the order given. 
●​ Submit a short final project update 
●​ Choose and build an API integration 
●​ Reflect on what you connected and how it went 
Part 1: Individual project work 
We want to hear how it is going! Submit a short update on Gradescope: 
-​
Who are you working with? 
-​
What have you done, and what is your plan for the remaining work? 
-​
Will this project be something you will be proud of? If not, how can we help? 
 
Be ready to share your project with a partner in tutorial in Week 9. Plan to finish it for your TA grading 
session in Week 10. The final poster session is on December 8 at 3:30pm, with a 36 by 42 inch poster and 
a demo if possible.
```

**PDF 第 2 页**

```text
Deliverable: Fill these questions out on Gradescope 
 
Part 2: Group Tutorial Activity 
Choose your build 
 
Choose one of the examples from the slides, or use the same approach in your own project. You only need 
to attempt one option. Start with the first build and add stretch goals if you have time. 
-​
Fridge helper (beginner). Enter ingredients and receive three meal suggestions. Stretch: save 
favorites or generate a shopping list. 
-​
Interview practice partner (intermediate). Build a three-question text interview with feedback. 
Adds conversation history and a sequence of steps. 
-​
Game character (advanced). Build one character with one clue. Adds character knowledge, player 
progress, and rules that your code enforces. 
-​
DIY campus map (intermediate). Show five locations with manually entered notes. Adds 
coordinates and your own location data. 
-​
Club event finder (intermediate to advanced). Show events from one source with a location and 
date filter. Adds changing data and missing or empty results. 
-​
Meet in the middle planner (advanced). Compare three venues for two starting locations. Adds 
multiple service requests and travel-time comparisons. 
 
Deliverable: Nothing for now! You’ll describe your work more in the selection 
Part 3: Reflection — How did it go? 
What did you connect using an API, and what does that connection let your project do? Write one short 
paragraph, approximately 4–6 sentences, covering: 
-​
What you built or attempted and which API you used 
-​
What you got working, including what your app sends and what it receives 
-​
One challenge you encountered and what you would try next 
Deliverable: Copy and paste your reflection into Gradescope. 
Submission 
You should have two items to submit to Gradescope by Sunday Nov. 15th at 11:59pm: 
1.​ Your API build reflection
```

**PDF 第 3 页**

```text
2.​ Your final project update 
 
Once you are done, use this time to work on your final project!
```

## 3. 没有 Stanford 账号怎么做

【改造建议】

| 原版需要 | 免费替代 | 说明 |
|---|---|---|
| 示例可能需付费模型或地图 Key | 自选项目“指定坐标的天气信息”，Open-Meteo 非商业免费公开接口 | 无需绑卡/Key；读其使用条款及限额，限一次小请求 |
| Key 授权体验 | 标准库本地演示服务，用一次性教学假 Key | 不含收费服务和真实秘密 |
| AI 编程帮助 | A6 免费本地方案，或直接运行下方Python | 本作业目标是API，不强制换付费工具 |
| TA/Gradescope | 两项本地记录、请求/响应证据 | Key 一律不写进反思/截图 |

## 4. 详细执行步骤

【改造建议：约 60–90 分钟】

1. 先写项目更新，三问都答。下面天气查询是 PDF 允许的“自己的项目”路线，不是假称官方第七个示例。
2. 在 A8-demo 建 weather.py，粘贴下列标准库代码。不装付费 SDK，不用 Key；网络失败会明确失败而不返回伪造天气。

```python
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import URLError

query = {'latitude': 1.29, 'longitude': 103.85,
         'current': 'temperature_2m', 'timezone': 'Asia/Singapore'}
url = 'https://api.open-meteo.com/v1/forecast?' + urlencode(query)
try:
    with urlopen(url, timeout=20) as response:
        status = response.status
        data = json.load(response)
    current = data['current']
    print('HTTP', status, '坐标', query['latitude'], query['longitude'])
    print('时间', current['time'], '温度', current['temperature_2m'],
          data['current_units']['temperature_2m'])
    Path('response.json').write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                     encoding='utf-8')
except (URLError, TimeoutError, ValueError, KeyError, OSError) as error:
    raise SystemExit('请求或解析失败，请保存错误，不填造天气：' + str(error))
```

3. 运行 `python weather.py`，保存请求参数、响应和终端。字段缺失、超时、限流是失败/挑战，记下来再处理；不要高频轮询。该温度是服务给出的天气数据，不当你门口传感器实测。
4. 请求与响应对照：GET 请求含经纬度、当前温度变量、时区；响应含时间、温度、单位等。你发送的是坐标而不是城市文字；经度纬度颠倒会出错。换自己允许公开的城市级坐标，不需要精确住址。
5. 如果想用 AI 帮读响应，可贴：

```text
请只根据以下API请求参数和真实JSON响应解释：请求发了什么、收到什么、单位/时间是什么。
缺字段就写缺失，不推测。列出一个可验证的失败情况和处理方式。
请求：[粘贴参数，不含任何Key]
响应：[粘贴response.json]
```

6. **认证补充练习（本版新增）**：运行随本手册任务附带的 [api_key_demo.py](scripts/api_key_demo.py)。在项目根目录执行 `python 作业手册/scripts/api_key_demo.py`。它只监听回环地址，动态选择五位端口并写 `demo_port.txt`，使用临时教学 Key；内置客户端依次用缺 Key、错误 Key、正确 Key请求。应看到 401、401、200，之后自动停止。该服务是你自己模拟的外部边界，**不是**真实供应商 Key；无需购买。客户端带授权头，真实 app 应由后端保存秘密，不能把供应商 Key 硬编码进可公开下载的网页代码。
7. 不要把不需 Key 的公开服务说成验证过 Key 权限。真实供应商 Key 还可能关联配额/费用、作用域、撤销和轮换；本地演示只覆盖请求授权。
8. 自写4–6句反思，附项目更新。如果公网接口不可达，记录真实失败；本地演示成功只能报告认证演示，不得标“真实外部集成成功”。

## 5. 交付物清单

【PDF 原版两项】API build reflection（4–6句）；项目更新（三问）。

【本版交付】weather.py、response.json或真实错误日志、request-notes.md、reflection.md、project-update.md；本地认证演示的三状态输出可选作理解证据。

## 6. 自检清单

- [ ] 【PDF】只选一个合适范围，已尝试连接外部服务。
- [ ] 【PDF】反思说明 API 名称、发送/接收内容、成功点、挑战、下一步。
- [ ] 【PDF】项目更新回答合作、进展/计划、自豪感与求助。
- [ ] 【本版】真实请求与本地模拟分开；无 Key 进入提交材料。
- [ ] 【本版】缺失/错误Key失败，正确Key成功；公网失败没有用假数据补成功。

## 7. 这份作业和 L<N> 的对应

主要对应 **L07**（API、Key、用量/成本）与 L06（集成和失败核验），不是只因 A8 号码对应 L08。L08 用于追问自己是否理解请求/响应。

## 8. 常见坑

【PDF 提醒】只尝试一选项；初学者先小范围再 stretch。

【推断提醒】有 Key 不代表服务免费；不需 Key 不代表无速率/用途限制。环境变量避免写死到代码，但仍可能在日志泄漏。不要将 Key 贴给模型、截图或公开仓库。
