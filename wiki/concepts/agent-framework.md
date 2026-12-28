---
title: "Agent Framework"
created: "2026-11-16"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - agent-framework
  - langgraph
  - microsoft-agent-framework
aliases:
  - "Agent 框架"
  - "agent framework"
  - "Microsoft Agent Framework"
  - "LangGraph"
  - "Google ADK"
  - "OpenAI Agents SDK"
  - "Dapr Agents"
related:
  - "[[agent-harness]]"
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[agent-infra-three-layers]]"
  - "[[durable-execution]]"
  - "[[graph-engineering]]"
  - "[[agent-protocol-stack]]"
  - "[[ag-ui-protocol]]"
  - "[[a2a-protocol]]"
  - "[[framework-selection]]"
---

# Agent Framework（Agent 框架）

## 摘要

Agent Framework 回答"agent 怎么思考、调工具、管状态"：它提供 loop 原语、状态模型、工具注册、多 agent 编排语义和 checkpoint 逻辑，代表是 Microsoft Agent Framework（Semantic Kernel 与 AutoGen 合流）、LangGraph、Google ADK、OpenAI Agents SDK、Dapr Agents。它是**开发期**的概念——装上什么都不会发生，用它写出来的东西才是一个 harness（对照见 [[agent-harness]]）。

Framework 和 harness 是不同层面的东西：framework 是材料、面向开发者，回答"怎么把 agent 写出来"；harness 是成品、面向模型，回答"agent 运行时怎么思考和行动"。Framework 和 runtime 的边界则是"逻辑 vs 设施"——Session、State、Checkpoint 这些听起来像运行时的能力，framework 都原生提供，但只定义"存什么、何时存、怎么恢复"，存储在哪、进程挂了谁拉起归 [[agent-runtime]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-framework-c01]] 三层按三个问题划分；Framework 与 Runtime 的边界是"逻辑 vs 设施"，不是"有没有 Session"（待验证 · active）
- [[agent-framework-c02]] 多 agent 框架比的不是协作抽象，而是生产运行时能力——LangGraph 赢在持久化 checkpoint、类型化状态、human-in-the-loop 与可观测性，AutoGen 输在 API 动荡（待验证 · active）
- [[agent-framework-c03]] 五个代码框架按编排方式与状态恢复区分——微软栈要上 Hosted Agent 先用 Microsoft Agent Framework，复杂状态图用 LangGraph，长任务跨审批看 Dapr Agents；共同前提是状态存储外置（可用 · active）
- [[agent-framework-c04]] 编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness（可用 · active）
- [[agent-framework-c05]] 一个项目可以横跨两层——Dapr Agents 是 framework，Dapr sidecar 与 workflow 引擎是 runtime；判断归属要按能力拆开看，不按项目名（待验证 · active）
- [[agent-framework-c06]] framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-harness-c02]] Agent framework 是 dev-time 概念，harness 是 run-time 实体——framework 是"造 harness 的工具包"（待验证 · active）
- [[agent-paradigms-c03]] 所有 Agent 框架本质只做三件事（待验证 · active）
- [[graph-engineering-c02]] 与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到接近零，图默认是任务级的，值得复用的再存下来（可用 · active）

**说明本页关联的 Claim**

- [[a2a-protocol]] `contrasts` 本页：[[agent-framework-c06]]
- 本页 `contrasts` [[graph-engineering]]：[[graph-engineering-c02]]
- 本页 `part-of` [[agent-infra-three-layers]]：[[agent-framework-c06]]
- 本页 `uses` [[ag-ui-protocol]]：[[agent-framework-c06]]
- [[agent-harness]] `uses` 本页：[[agent-framework-c04]]、[[agent-harness-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 3 条：修订 3（c03 c04 c06）
- 2026-11-16：从 [[agent-infra-three-layers]] 拆出独立建页。首条 Claim（三问划分与逻辑 vs 设施）原在三层页，搬到本页；本次新增框架竞争、五框架选型、编排回归、横跨两层、协议后可互换五条。产品名（LangGraph、Microsoft Agent Framework 等）作别名与证据，不单独建页。
- "framework 是 dev-time 工具包、harness 是 run-time 实体"一条归口 [[agent-harness]]，本页不重复。
- [[framework-selection]] 是 Vibe Coding 框架（GSD / SpecKit / Superpowers）的选型，与本页的 agent framework 同名不同物。

## 关联概念

- [[agent-runtime]] — `contrasts` 逻辑 vs 设施：framework 定义状态与恢复，runtime 让它可靠
- [[agent-platform]] — `contrasts` framework 不管注册、身份与治理
- [[agent-infra-three-layers]] — `part-of` 三层中的 Framework 层
- [[graph-engineering]] — `contrasts` LangGraph 时代的图是开发者写的静态资产，新范式下的图由模型在运行时现写
- [[ag-ui-protocol]] — `uses` 前端经 AG-UI 对接任意 framework backend
- [[agent-protocol-stack]] — `contrasts` 协议之后 framework 可互换

## 来源日记

- [[Agent基础设施系列01：三层划分与自建路线]] — 三问划分、逻辑 vs 设施、Dapr 横跨两层
- [[Agent基础设施系列04：Framework层与三层串联]] — 五框架对比、选 framework 还是 harness、编排回归
- [[Graph-Engineering的三重含义]] — AutoGen vs LangGraph：胜负手在生产运行时
- [[Foundry-Agent三种形态对比与选型]] — Hosted Agent 里 planner 与 state 归你的框架、Workflows 退役后的编排选型
- [[AG-UI协议解析]] — framework 作为可互换 backend
- [[Agent-Lightning系列08：RL实战]] — 同一 trainer 训练不同框架写的 agent

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-framework `part-of` agent-infra-three-layers｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a7030a0d
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-framework]] `contrasts` [[agent-platform]]｜—｜批准关系 [[agent-framework]] `contrasts` [[agent-platform]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a7030a0d
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-framework]] `contrasts` [[agent-protocol-stack]]｜—｜批准关系 [[agent-framework]] `contrasts` [[agent-protocol-stack]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a7030a0d
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-framework]] `contrasts` [[agent-runtime]]｜—｜批准关系 [[agent-framework]] `contrasts` [[agent-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a7030a0d
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-framework `contrasts` framework-selection｜—｜改为候选 [[agent-framework]] `contrasts` [[framework-selection]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f13a0994
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-framework `uses` durable-execution｜—｜改为候选 [[agent-framework]] `uses` [[durable-execution]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 04365bfd
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-framework `produces` agent-harness；去掉候选 agent-framework `uses` durable-execution｜—｜冲突检测边层面问题裁决（2026-12-28）：produces 改由 agent-harness uses agent-framework 表达；uses durable-execution（候选）改由 durable-execution extends agent-framework 表达｜校验 54cfec9f
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 agent-framework `contrasts` framework-selection｜—｜退役 [[agent-framework]] `contrasts` [[framework-selection]]：同名不同物是消歧，不是关系；消歧句已在 agent-framework 正文（2026-12-28 /evolve-wiki 逐条确认）｜校验 cfade03c
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-framework `contrasts` a2a-protocol｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 9163f892
