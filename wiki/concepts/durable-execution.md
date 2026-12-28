---
title: "Durable Execution"
created: "2026-11-14"
updated: "2026-11-16"
tags:
  - wiki
  - concept
  - agent-runtime
  - distributed-systems
  - fault-tolerance
aliases:
  - "持久执行"
  - "断点续跑"
  - "write-ahead side-effect intent"
related:
  - "[[agent-runtime]]"
  - "[[agent-framework]]"
  - "[[agent-session-control-plane]]"
  - "[[agent-infra-three-layers]]"
  - "[[actor-snapshot-scheduling]]"
---

# Durable Execution（持久执行）

## 摘要

持久执行是让长流程在进程崩溃、重启、换副本之后能接着做完的执行方式：每一步先把"新状态 + 接下来要执行的副作用"写进外部存储，再去执行；执行者重启后先读回没做完的部分接着做。Dapr Workflow、Temporal、Durable Task 是通用实现，agent runtime 的会话控制面也按这个规矩写。

它真正难的不是"能存能读"——framework 自带的 checkpoint 就能做到——而是故障语义：一步执行到一半时执行者没了，结果处于"未确认"状态，这时重放还是不重放？有副作用的一步重放就是重复执行（再推一次代码、再建一个 PR），不重放又可能丢掉用户的消息。所以持久执行最后比的不只是接管快，而是故障时重做的范围小、重做的东西没有副作用。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[durable-execution-c01]] 持久执行是 Runtime 的独立一维——每步状态写外部存储、崩溃后断点重放；framework checkpoint 只解决能存能读，故障检测、自动重放、多副本调度要 runtime 提供（待验证 · active）
- [[durable-execution-c02]] 结果不确定时按副作用分流——执行中被杀整轮重发（编码 harness 重跑即可能重复副作用），checkpoint 中被杀则等原快照完成、不重发（待验证 · active）
- [[durable-execution-c03]] 高可用最后比的是故障时少重做，不只是接管快——编码 harness 一轮重做是让模型从头再来，checkpoint 勤一点重做范围就小（待验证 · active）
- [[durable-execution-c04]] 启动时的"围栏"只在单主时安全——多副本下要改成按 lease 判断，只接管 lease 已过期的会话（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-runtime-c01]] Runtime 内部有四个子层——隔离原语、沙箱编排、持久执行、调度与生命周期，各自不互相替代（待验证 · active）

**说明本页关联的 Claim**

- 本页 `part-of` [[agent-infra-three-layers]]：[[durable-execution-c01]]
- 本页 `part-of` [[agent-runtime]]：[[agent-runtime-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c04）
- 2026-11-04：HOLD，仅 Agent 基础设施系列 01 一个小节（Dapr Workflow）+ 04 一句"状态存储外置"，作 [[agent-infra-three-layers]] Claim 收入。复核阈值：PoC 成文或另一篇深入讲 checkpoint 与重放差别。
- 2026-11-14：AKS Agent Runtime 系列 05 两次杀控制面实验与系列 06 三副本接管实验命中阈值，用户裁决建页。[[agent-infra-three-layers]] 的"Runtime 四子层"Claim 保留，持久执行的展开归口本页。
- 尚无 Temporal / LangGraph checkpointer 的实测对照，"通用实现"一句是背景知识，不是本页证据。

## 关联概念

- [[agent-runtime]] — `part-of` agent runtime 的持久执行子层
- [[agent-framework]] — `extends` framework 的 checkpoint 只定义存什么，持久执行在其上补故障检测与重放
- [[agent-infra-three-layers]] — `part-of` Runtime 层四个子层中的持久执行子层

## 来源日记

- [[2026-11-12-周四]] — 系列 05 两次删控制面实验
- [[2026-11-13-周五]] — 系列 06 三副本接管与混沌测试
- [[AKS-Agent-Runtime系列05：会话生命周期与回收]] — 执行中 / checkpoint 中被杀的两种处理
- [[AKS-Agent-Runtime系列06：会话管理与高可用]] — 少重做、启动围栏改按 lease
- [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]] — 先写意图再执行、不确定不重放
- [[Agent基础设施系列01：三层划分与自建路线]] — Dapr Workflow 持久执行子层

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 durable-execution `part-of` agent-infra-three-layers；批准关系 durable-execution `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 55f77af6
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 durable-execution `contrasts` actor-snapshot-scheduling｜—｜改为候选 [[durable-execution]] `contrasts` [[actor-snapshot-scheduling]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 2daa23a9
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 durable-execution `contrasts` agent-framework｜—｜改为候选 [[durable-execution]] `contrasts` [[agent-framework]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a81c382c
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜新增关系 durable-execution `extends` agent-framework；去掉候选 durable-execution `contrasts` agent-framework｜—｜冲突检测边层面问题裁决（2026-12-28）：持久执行在 framework 的 checkpoint 上往前推了一步，contrasts（候选）改为 extends，用户批准｜校验 97984c14
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 durable-execution `contrasts` actor-snapshot-scheduling｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 5c906863
