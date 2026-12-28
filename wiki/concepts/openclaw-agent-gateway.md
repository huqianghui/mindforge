---
title: "OpenClaw Agent Gateway"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - gateway
  - architecture
  - multi-agent
aliases:
  - "OpenClaw"
  - "claw0"
related:
  - "[[agent-loop-architecture]]"
  - "[[agent-zero]]"
  - "[[hermes-agent]]"
  - "[[skill-hub-ecosystem]]"
  - "[[ai-gateway]]"
---

# OpenClaw Agent Gateway

## 摘要

OpenClaw / claw0 是一个教学级 Agent 网关架构，揭示了生产级 Agent 系统的五个递进阶段：基础循环 + 工具 → 网络层（session + channel + routing）→ 智能层（8 层 prompt 组装 + 混合记忆）→ 自主层（heartbeat + 可靠投递）→ 生产硬化（retry onion + 并发车道）。Agent 本质上是一个循环，模型通过 stop_reason 决定何时停止。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[openclaw-agent-gateway-c01]] Agent 本质上是一个循环，不是单次推理（待验证 · active）
- [[openclaw-agent-gateway-c03]] Channel、Peer、Session 是三个常混淆的不同概念（可用 · active）
- [[openclaw-agent-gateway-c04]] OpenClaw 多 Agent 协作采用 Orchestrator Pattern，Gateway 不参与编排（可用 · active）
- [[openclaw-agent-gateway-c05]] 单个 Agent Node 内可通过 sessions_spawn 包含多个 Sub-Agent（嵌套最深 5 层）（可用 · active）
- [[openclaw-agent-gateway-c06]] OpenClaw 支持 Persistent Agents 和 Sub-Agents 两种多 Agent 模式（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[hermes-agent-c05]] Hermes 与 OpenClaw 都是每台主机一个常驻 gateway 进程；Hermes 用一个 AIAgent 类服务所有入口、每条消息带上会话历史新建实例，OpenClaw 的 Node 是接入的设备、提供设备能力（可用 · active）
- [[openclaw-five-stage-gateway-c02]] 生产 Agent 网关需要五个递进阶段（待验证 · active）
- [[orchestrator-pattern-multi-agent-c01]] OpenClaw Gateway 不参与任务编排，编排完全由 Orchestrator Agent 负责（可用 · active）
- [[orchestrator-pattern-multi-agent-c02]] OpenClaw 支持嵌套 Sub-Agent（默认最深 5 层，可用 maxSpawnDepth 收紧）（可用 · active）

**说明本页关联的 Claim**

- [[hermes-agent]] `contrasts` 本页：[[hermes-agent-c05]]
- 本页 `contrasts` [[hermes-agent]]：[[hermes-agent-c05]]
- [[openclaw-five-stage-gateway]] `implements` 本页：[[openclaw-five-stage-gateway-c02]]
- [[orchestrator-pattern-multi-agent]] `implements` 本页：[[openclaw-agent-gateway-c04]]、[[openclaw-agent-gateway-c05]]、[[orchestrator-pattern-multi-agent-c01]]、[[orchestrator-pattern-multi-agent-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——hermes-agent-c05 修订（OpenClaw 的 Node 是接入设备，不是执行面）；关联说明同步
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 3

## 关联概念

- [[agent-loop-architecture]] — `uses` Agent 网关的核心仍是 Agent Loop
- [[hermes-agent]] — `contrasts` 两个自托管 agent 产品二选一：都是每台主机一个常驻 gateway，OpenClaw 另有设备 Node 接入
- [[agent-zero]] — `contrasts` 三种 Agent 哲学光谱中的极端自主端
- [[ai-gateway]] — `contrasts` 同叫"agent 网关"，那边是 OpenClaw 自身的会话与渠道网关，不是面向 AI 流量的数据面

## 关联方法


## 来源日记

- [[OpenClaw架构解读]] — claw0 架构解读
- [[Hermes-Agent与OpenClaw对比]] — Hermes vs OpenClaw 深度技术对比

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 openclaw-agent-gateway `part-of` skill-hub-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8c85deb3
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[openclaw-agent-gateway]] `contrasts` [[ai-gateway]]｜—｜批准关系 [[openclaw-agent-gateway]] `contrasts` [[ai-gateway]]：同上（双向）（2026-12-25 第三轮）｜校验 8c85deb3
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[openclaw-agent-gateway]] `contrasts` [[agent-zero]]｜—｜批准关系 [[openclaw-agent-gateway]] `contrasts` [[agent-zero]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8c85deb3
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[openclaw-agent-gateway]] `uses` [[agent-loop-architecture]]｜—｜批准关系 [[openclaw-agent-gateway]] `uses` [[agent-loop-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8c85deb3
