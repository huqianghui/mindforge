---
title: "OA-RAG"
created: "2026-12-15"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - oa-rag
  - rag
  - agentic-rag
  - ontology
  - neuro-symbolic
aliases:
  - "本体辅助 Agentic RAG"
  - "Ontology-based Agentic RAG"
  - "OA-RAG"
  - "依据强度"
  - "Grounding Level"
related:
  - "[[agentic-rag]]"
  - "[[owl]]"
  - "[[react-paradigm]]"
  - "[[og-rag]]"
  - "[[enterprise-ontology]]"
---

# OA-RAG（本体辅助 Agentic RAG）

## 摘要

OA-RAG（Ontology-based Agentic RAG）是曼彻斯特大学与 SNOMED International 2026 年 10 月提出的方法：让 ReAct Agent 在回答时用 SPARQL 查询一个本体服务，服务背后是推理机预先算好的全部推论，加上每个概念一张文字卡片；回答最后列出用到的本体证据，并给出可推出、有支撑、相关、无关四档依据强度。它面向的问题是：RAG 已经会用文本、表格、知识图谱，逻辑知识却几乎没被用上，推理仍全靠 LLM，答案不一定忠实于给定知识。

它是 [[agentic-rag]] 的一个变种——改的是"查什么、用什么推"：能形式推理的交给 [[owl]] 推理机，只写在注释里的交给 LLM 读，剩下的靠模型自身知识。和 [[og-rag]] 相比，OG-RAG 用本体整理文档事实、一次检索，OA-RAG 直接查本体本身、按需多轮查；两者都假设本体已经存在（GO、FoodOn、SNOMED CT 这类社区维护了几十年的资源）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[oa-rag-c01]] 用本体回答领域问题分三种情况——形式推理（推理机能算）、基于本体的 LLM 推理（前提一部分只在定义文字里）、本体辅助的 LLM 推理（主要靠模型自身知识）；一个问题属于哪种事先不知道，所以要做成 Agent 自适应，四档依据强度正好对应这三种情况（可用 · active）
- [[oa-rag-c02]] 架构是三段 Agent 加一个本体服务——先不查、自己想一遍；ReAct 循环每步写一条 DESCRIBE / ASK / SELECT（每题最多 10 次）；最后丢掉报错和空结果、用证据摘要作答并列出引用与依据强度。服务做四件事：推论预先物化、概念卡片、名称对齐、查不到时的兜底检索（可用 · active）
- [[oa-rag-c03]] 在三个本体自动生成的题上，OA-RAG 比最强基线平均高 10~15 个百分点；在六个医学问答集上和 i-MedRAG 持平，但每题 token 只有后者的十分之一，同样 8k 窗口下 84.9% 对 66.7%（可用 · active）
- [[oa-rag-c04]] 依据强度虽是模型自评，却和正确率挂钩——Qwen 在医学题上标"可推出"的答案 94.9% 正确、"有支撑"82.1%、其余 72.1%，可以当作给用户看的可靠性信号（可用 · active）
- [[oa-rag-c05]] OA-RAG 的瓶颈是检索不是推理——选择题完整找到标准证据 61.7%、开放题只有 23.6%，而一旦找到，选择题 95.1%~98.4% 会被引用进答案；知识只写在定义文字里时精确查询常常空手而归，GO 的 Test 2 开放题只有 15/200 题查到正确概念，62.5% 的题直接没给答案（可用 · active）
- [[oa-rag-c06]] 消融看各部分贡献（Qwen 平均）——只保留"先自己想一遍"掉 15.5 个点、前两类题 59.7% 掉到 36.5%；去掉两步作答掉 2.9；去掉兜底只掉 0.4，在 Test 1 选择题上去掉反而略好（可用 · active）
- [[oa-rag-c07]] OA-RAG 和 Text2SQL 骨架相同（LLM 把自然语言翻成形式查询、交给确定性引擎），差别有二——规则放在哪、由谁执行（数据字典里的规则每次靠模型正确应用，本体公理由推理机统一解释、预先算好）；以及前提从哪来（Text2SQL 假设问题能完全用库的词汇表达，OA-RAG 研究前提分散在公理、注释和模型知识里的混合情况）（可用 · active）
- [[oa-rag-c08]] OA-RAG 的优势要打折看——前两类题从同一批本体生成，题目与查询空间天然对齐它的工具，真正和外部方法公平比较的 Test 3 上是持平、优势在成本；只测了 8B、9B 两个小模型；本体都是现成的，企业要用得先把概念、关系和规则建模出来（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[owl]]：[[oa-rag-c07]]
- 本页 `uses` [[react-paradigm]]：[[oa-rag-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：/extract-knowledge 建页，收入 OA-RAG 论文笔记 8 条；OWL 本身的公理 / 注释区分、推论物化与 EL 子集记在 [[owl]]。

## 关联概念

- [[agentic-rag]] — `is-a` 一种 Agentic RAG：查询对象换成本体服务，能形式推理的交给推理机
- [[owl]] — `uses` Whelk 推理机预算 OWL EL 推理闭包、存成 RDF 三元组供 SPARQL 查询
- [[react-paradigm]] — `uses` 三段式里的第二段是标准 ReAct 循环
- [[enterprise-ontology]] — `uses` 依赖现成的领域本体；企业落地前要先建模

## 来源日记

- [[2026-12-14-OA-RAG]] — 三种情况与四档依据强度、架构与本体服务、评测设计与结果、检索是瓶颈、消融、与 Text2SQL 的关系
- [[2026-12-14-周一]] — OA-RAG 论文笔记成文

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 oa-rag `is-a` agentic-rag；去掉关系 oa-rag `extends` agentic-rag｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f04794e6
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[oa-rag]] `contrasts` [[og-rag]]｜—｜批准关系 [[oa-rag]] `contrasts` [[og-rag]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f04794e6
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[oa-rag]] `uses` [[enterprise-ontology]]｜—｜批准关系 [[oa-rag]] `uses` [[enterprise-ontology]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f04794e6
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 oa-rag `contrasts` og-rag｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 3fb6adb8
