---
title: "Ontology Learning"
created: "2026-12-15"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - ontology-learning
  - ontology
  - llm
  - benchmark
  - data-agent
aliases:
  - "本体学习"
  - "本体构建"
  - "LLM 构建本体"
  - "LLMs4OL"
  - "OntologyBench"
  - "半自动本体构建"
related:
  - "[[enterprise-ontology]]"
  - "[[owl]]"
  - "[[og-rag]]"
  - "[[llm-ontology-construction]]"
  - "[[ontology-coverage-testing]]"
---

# Ontology Learning（本体学习）

## 摘要

本体学习（Ontology Learning）是从文本或数据里自动或半自动地得到本体：找出术语、归类、建层级、抽关系、发现公理。[[og-rag]]、[[oa-rag]] 这类方法都假设本体已经存在，而企业里通常既没有现成本体，也没有专职本体工程师，所以"LLM 能把本体建到哪一步"决定了这些方法能不能落地。

两篇评测从两头回答。LLMs4OL（2023）面向文本和公开本体，测的是"给定候选、判断真假或类型"；OntologyBench（2026）面向企业原始数据和三层本体（语义层 / 映射层 / 本体层），测的是"建出来的本体能不能让 Agent 答对题"，并专门测被错误本体带偏的负迁移。两边的发现一致：LLM 擅长词汇和层级，弱在关系、公理以及与真实数据的绑定；核验过的本体对每个 Agent 都有效，自动构建的还没有显著帮助。具体做法见方法页 [[llm-ontology-construction]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ontology-learning-c01]] 本体学习按 LLMs4OL 的划分是六步——语料准备、术语抽取、术语定型、层级构建、关系抽取、公理发现；LLMs4OL 实际只测了中间三步，而且候选都给好了、模型只做判断，从文档里自己发现该有哪些类、层级多细、关系怎么定义没有被测（可用 · active）
- [[ontology-learning-c02]] 2023 年 LLMs4OL 的结论——基座模型还不足以胜任需要推理和领域知识的本体构建，有效微调后"或许"能当助手；类型越多越难、层级比关系容易，非分类关系最弱，指令微调明显有效（可用 · active）
- [[ontology-learning-c03]] 三年后 LLM 已经可以起草本体骨架，不只做判断题；但在已有本体上扩展明显比从零构建容易，非分类关系和公理仍是最大短板——CQ4OE 里每道能力问题所需公理全部找回的只有 2.1%（可用 · active）
- [[ontology-learning-c04]] 核验过的本体让每个求解 Agent 都显著变好（+8.2 到 +13.2 分，几乎不增加计算开销）；Agent 自己建的本体从未带来显著改善——编码 Agent 答题时本来就会顺手做一遍 schema 发现，自建本体只是重复这一步（可用 · active）
- [[ontology-learning-c05]] 不准的本体会误导 Agent——金标准与自建本体的差距里超过三分之一是负迁移（不给本体本来答对、被错误本体带偏）；本体客观分低于 0.50、连接精确率低于 0.80 时都会拉低准确率，物理层（解析、粒度、连接）比概念层重要（可用 · active）
- [[ontology-learning-c06]] 从企业原始数据建三层本体，通用编码 Agent（Codex、Claude Code）全面胜过专用构建工具（Auto Ontology、OGDA）——它们先用代码给数据做画像、再程序化生成、最后反复自检；但最好的客观分也只有约 0.59，异构数据湖最难（可用 · active）
- [[ontology-learning-c07]] 按下游失败反馈修复本体，只能修好见过的题——训练题平均 82.2% → 88.7%（接近金标准 90.5%），同单元与跨单元留出题都停在重跑噪声带（±4.4 个点）以内；能跨库迁移的只有解析和格式类规则，概念边界、继承层级几乎没被改过（可用 · active）
- [[ontology-learning-c08]] 两篇评测共同指向一件事——LLM 擅长词汇和层级，弱在非分类关系、公理和与真实数据的绑定；三年间问法从"给定候选判断真假"变成"从零建出可执行定义"，标准从"和参考本体对得上"变成"能不能让 Agent 答对题"（可用 · active）
- [[ontology-learning-c09]] 半自动构建是现实起点——OG-RAG 的农业本体由专有本体学习模块生成、多位作物栽培专家审核，新闻本体在现成的 SNaP 本体上裁剪；作者明说本体学习的意义是给专家一个可修改的初稿，而不是从零构建（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[enterprise-ontology-c25]] OntologyBench 按 Palantir Foundry 与 Apache Ossie 把企业本体定义成三层——O 本体层（实体、关系、继承、约束，与存储无关）、S 语义层（文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值）、M 映射层（哪列识别哪个实体、承担哪个角色）；最容易混的是"关系"与"连接"，定义放在哪和谁来执行也是两件事（可用 · active）
- [[llm-ontology-construction-c02]] 本体好坏要看它让同一个 Agent 答得准多少，并单独看有没有把 Agent 带偏——这是 OntologyBench 的评测设计，NVIDIA Auto Ontology 的 README 也持同一立场（名字里的 Auto 只管初稿，业务逻辑要专家修改和认证）（可用 · active）
- [[semantic-layer-c06]] OntologyBench 把语义层算进企业本体的三层之一（S 层：文件怎么解析、粒度、连接与基数、指标公式、单位与哨兵值），下游实验显示 S、M 层准确比 O 层丰富更重要；但"三层"的切法各家不同——Ontology 04 的 S 层不含文件解析与整形，Fabric IQ 概览的"三个能力层"是产品架构，名字相同、切法不完全一样（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[og-rag]]：[[ontology-learning-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：/extract-knowledge 建页（伞形页：本批三篇论文笔记都围绕"本体从哪来"）。收入 LLMs4OL 与 OntologyBench 笔记 8 条、OG-RAG 笔记 1 条。`data-agent`（structural-gaps 第 1 节，3 篇）暂不单独建页，记入 HOLD。

## 关联概念

- [[enterprise-ontology]] — `part-of` 企业本体的构建环节：本体从哪来、LLM 能做到哪一步
- [[og-rag]] — `contrasts` 本体学习产出本体，OG-RAG 消费本体指导抽取
- [[owl]] — `uses` 公理发现与 CQ4OE 的产物是 OWL 本体

## 来源日记

- [[2026-12-14-LLM能把本体建到哪一步]] — LLMs4OL 六步与三项任务、三年后要重测的点、OntologyBench 三层本体与构建 / 使用 / 修复闭环
- [[2026-12-14-OG-RAG]] — 半自动本体构建、本体学习模块与专家审核
- [[2026-12-14-周一]] — 三篇论文笔记成文

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 ontology-learning `part-of` llm-ontology-construction｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 3d9e3b38
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ontology-learning `part-of` enterprise-ontology｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 3d9e3b38
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[ontology-learning]] `uses` [[owl]]｜—｜批准关系 [[ontology-learning]] `uses` [[owl]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3d9e3b38
