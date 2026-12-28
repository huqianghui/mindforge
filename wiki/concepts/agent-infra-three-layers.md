---
title: "Agent Infrastructure Three Layers"
created: "2026-11-04"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - agent-platform
  - agent-framework
aliases:
  - "Agent 基础设施三层"
  - "Framework / Runtime / Platform 三层划分"
  - "Agent Framework vs Agent Runtime vs Agent Platform"
related:
  - "[[agent-framework]]"
  - "[[agent-harness]]"
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[agent-sandbox]]"
  - "[[harness-engineering]]"
  - "[[harness-portability-spectrum]]"
  - "[[foundry-agent-type-selection]]"
  - "[[entra-agent-id]]"
  - "[[agent-session-control-plane]]"
  - "[[durable-execution]]"
  - "[[copilot-studio-harness-selection]]"
---

# Agent Infrastructure Three Layers（Agent 基础设施三层）

## 摘要

把 agent 的基础设施按三个问题分层：**Framework** 回答"agent 怎么思考、调工具、管状态"，**Runtime** 回答"agent 在哪跑、怎么隔离、怎么扩缩、崩了怎么续"，**Platform** 回答"企业怎么发现、授权、治理、运营这些 agent"。Harness 是用 Framework 搭出来的成品，在 Runtime 眼里是一个被托管、可替换的进程，不单列一层。

本页是这组概念的总图，只放跨层的判断：两类托管产品各在哪一层、每种选择定死了哪几格、层与层之间靠什么接口换得动。每一层各有独立页——[[agent-framework]]、[[agent-harness]]、[[agent-runtime]]、[[agent-platform]]。新概念几乎都出在 Runtime：会话、模型接入、A2A、沙箱、逐请求授权，都挂在 [[agent-runtime]] 下面；Copilot Studio、Foundry、Copilot Managed Runtime 和 AKS 上自建的那一套，是广义的 agent platform，见 [[agent-platform]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-infra-three-layers-c01]] Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面——两者不在同一层，自建 runtime 与 Agent 365 不冲突（待验证 · active）
- [[agent-infra-three-layers-c02]] 每种选择都在三层上定死了几格——锁定看两个维度：harness 自己搭还是现成的、runtime 自己运营还是平台托管（待验证 · active）
- [[agent-infra-three-layers-c03]] 三层能不能换取决于层间接口——Framework↔Runtime 靠镜像、协议、外置状态；Runtime↔Platform 靠身份、网关、trace（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-framework-c06]] framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写（可用 · active）
- [[durable-execution-c01]] 持久执行是 Runtime 的独立一维——每步状态写外部存储、崩溃后断点重放；framework checkpoint 只解决能存能读，故障检测、自动重放、多副本调度要 runtime 提供（待验证 · active）

**说明本页关联的 Claim**

- [[agent-framework]] `part-of` 本页：[[agent-framework-c06]]
- [[agent-harness]] `contrasts` 本页：[[agent-infra-three-layers-c02]]
- 本页 `grounds` [[foundry-agent-type-selection]]：[[agent-infra-three-layers-c01]]
- [[agent-platform]] `part-of` 本页：[[agent-infra-three-layers-c01]]
- [[durable-execution]] `part-of` 本页：[[durable-execution-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-16：拆成四个独立概念页，本页改为总图。逻辑 vs 设施 → [[agent-framework]]；Harness 不单列一层 → [[agent-harness]]；四子层、三平面、两个问题、授权开销、原生机制守底线 → [[agent-runtime]]；revision → [[agent-platform]]。原文与置信度不变。本页保留托管产品分层、锁定矩阵、层间接口三条。
- 与 [[harness-engineering]] 中"Harness 面向 model、Agent Runtime 面向 infra，runtime 是同心圆外侧的正交承载层"一致，本页把"正交承载层"展开成四个子层并加上 Platform 层。
- `durable-execution`（持久执行）与 `actor-snapshot-scheduling`（actor 与执行单元分离）两个候选未单独建页（2026-11-04 裁决，见 LOOP_STATE HOLD 区），分别收在本页第三条 Claim 与 [[agent-sandbox]] 中。**2026-11-14**：两者阈值均被 AKS Agent Runtime 系列命中，用户裁决分别建页 [[durable-execution]]、[[actor-snapshot-scheduling]]；同批新建会话平面的归口页 [[agent-session-control-plane]]，本页新增三平面、授权开销、revision 三条 Claim。
- 2026-11-15：本轮 /extract-knowledge 收入 AKS Agent Runtime 系列补充篇与 03 / 05 / 07 / 10 / 11 的改动：新增"原生机制守底线、L7 组件做判断"一条，与三个平面那条 Claim 互补。

## 关联概念

- [[harness-engineering]] — `contrasts` harness 是贯穿 Framework 与 Runtime 的工程方法，三层划分讲的是部署层次（候选）
- [[foundry-agent-type-selection]] — `grounds` Prompt / Hosted 的分水岭正是 Runtime 层归属
- [[copilot-studio-harness-selection]] — `grounds` Copilot Studio 的各个 harness 落在锁定矩阵的不同格
- [[entra-agent-id]] — `uses` Runtime ↔ Platform 接口的身份一环（候选）

## 来源日记

- [[2026-11-02-周一]] — 区分 agent framework / runtime / platform，Agent 基础设施系列 01~04 成文
- [[Agent基础设施系列01：三层划分与自建路线]] — 三问划分、Runtime 四子层、Hosted Agent 与 Agent 365 的层次、AKS 参考组合、决策树
- [[Agent基础设施系列04：Framework层与三层串联]] — harness 归属三类、锁定矩阵、三层接口、四个 PoC
- [[2026-11-13-周五]] — AKS Agent Runtime 系列 06~10 成文
- [[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]] — Runtime 三个平面与 AKS 原生 / 社区 / 自建分界
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] / [[AKS-Agent-Runtime系列08：模型接入层]] — 授权开销与突发
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — Agent CRD、revision、OCI skills 包
- [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — 系列总结
- [[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]] — 原生机制能看到什么、社区底座与自研的边界
- [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — 八层技术栈

## 修改记录

- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-infra-three-layers `contrasts` harness-engineering｜—｜改为候选 [[agent-infra-three-layers]] `contrasts` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1f35ccbd
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-infra-three-layers `contrasts` harness-portability-spectrum｜—｜改为候选 [[agent-infra-three-layers]] `contrasts` [[harness-portability-spectrum]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 747bb88a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-infra-three-layers]] `grounds` [[copilot-studio-harness-selection]]｜—｜批准关系 [[agent-infra-three-layers]] `grounds` [[copilot-studio-harness-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 747bb88a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-infra-three-layers `uses` entra-agent-id｜—｜改为候选 [[agent-infra-three-layers]] `uses` [[entra-agent-id]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 52898733
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 agent-infra-three-layers `contrasts` harness-portability-spectrum｜—｜退役 [[agent-infra-three-layers]] `contrasts` [[harness-portability-spectrum]]：不是二选一，用户判断层面不同：同一问题（harness 能否搬）的两个切面；原两侧各写一次（2026-12-28 /evolve-wiki 逐条确认）｜校验 4577a168
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-infra-three-layers `contrasts` agent-harness｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 57f7c2df
