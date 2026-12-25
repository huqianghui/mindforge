---
title: "Rubric（评分细则）"
created: "2026-08-03"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - evaluation
  - rubric
  - reward-design
aliases:
  - "评分细则"
  - "Rubric as Reward"
  - "评分量规"
related:
  - "[[llm-as-a-judge]]"
  - "[[reward-design-three-inputs]]"
  - "[[generation-evaluation-separation]]"
---

# Rubric（评分细则）

## 摘要

Rubric（评分细则）是评估体系中"评什么、怎么给分"的结构化定义：**维度（criteria）+ 等级（levels）+ 锚点描述（descriptors）** 三件套，把打分从自由发挥变成一致可重复的操作。词源自拉丁语 ruber（红色）——中世纪手抄本用红字标注章节标题与操作指令，引申为"权威的规则条目"，现代教育测量学借它指评分量规。

在 [[llm-as-a-judge]] 三层模型中，rubric 属于 Layer 3 Criteria 的组织形式——它是 judge 的**配置**而非 judge 本身：同一个 GPT judge 换一套 rubric，就从客服评估器变成医疗评估器。2025 年后 "Rubric as Reward" 成为趋势线：rubric 从评估报表工具进入 RL 训练循环，成为 reward 的直接来源。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rubric-c01]] Rubric 词源 ruber→rubrica→红字标题→评分细则——"红字"隐喻权威规则，读音 /ˈruː.brɪk/（待验证 · active）
- [[rubric-c02]] Rubric ⊃ Criteria——维度+等级+锚点描述的完整体系，价值在把打分变成可执行可重复的操作（待验证 · active）
- [[rubric-c03]] Rubric 是 judge 的配置而非 judge 本身——换 rubric 即得到不同评估器（待验证 · active）
- [[rubric-c04]] Rubric as Reward 呈三阶段趋势线——从评估报表到进入训练循环再到 rubric 本身被优化（待验证 · active）
- [[rubric-c05]] Rubric 进训练循环带来 reward hacking 新形态——四类防御只提高 hack 难度，不消除（Goodhart）（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[generation-evaluation-separation-c05]] rubric 时代的 reward hacking 防御与分离原则同构——训练循环域实例（待验证 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[llm-as-a-judge]]：[[rubric-c03]]
- 本页 `uses` [[generation-evaluation-separation]]：[[generation-evaluation-separation-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-03：概念篇 + 链路篇两篇成文入库。趋势线论文均经核实（ChatGPT 讨论中的 "RUBRIC-ARROW"、"C2" 为幻觉引用，已剔除）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[llm-as-a-judge]] — `constrains` rubric 把 judge 打分从自由发挥约束成一致可重复：维度+等级+锚点是 judge 的评分配置
- [[reward-design-three-inputs]] — `grounds` "先修 judge rubric 再校准"决策点的操作对象就是 rubric；锚点质量直接决定 σ_noise 下限
- [[generation-evaluation-separation]] — `uses` rubric 进训练循环后，judge≠policy 分离是 reward hacking 的第一道防线

## 来源日记

- [[2026-08-03-周一]] — rubric 与 evaluator 概念梳理主任务，概念篇 + 链路篇两篇成文

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rubric]] `grounds` [[reward-design-three-inputs]]｜—｜批准关系 [[rubric]] `grounds` [[reward-design-three-inputs]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 96638f1b
