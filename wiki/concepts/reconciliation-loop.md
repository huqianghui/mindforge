---
title: "Reconciliation Loop"
created: "2026-11-14"
updated: "2026-11-23"
tags:
  - wiki
  - concept
  - control-theory
  - kubernetes
  - operations
  - garbage-collection
aliases:
  - "调和循环"
  - "期望状态调和"
  - "对账器"
  - "reconciler"
related:
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[negative-feedback]]"
  - "[[feedback-loop]]"
  - "[[agent-session-control-plane]]"
  - "[[agent-sandbox]]"
  - "[[cybernetics-agent-design]]"
---

# Reconciliation Loop（调和循环）

## 摘要

调和循环反复做一件事：读系统的**真实状态**，和期望状态比对，修掉偏差。Kubernetes controller 是最出名的实现，云资源治理守护、沙箱与快照的回收对账器也是同一结构。它是 [[negative-feedback]] 在运维与平台工程里的形态：可靠性不来自某一次操作做对了，而来自"一直在读当前状态、一直在修"。

实践中最容易出错的是方向。一个只从自己的记录出发去清理的循环，永远看不见没有记录的东西——数据库回滚、分配成功但写库前进程被杀，都会留下"实际存在、账上没有"的资源。所以完整的回收要两个方向都有：从记录往外清到期的，从实际资源往里找孤儿。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[reconciliation-loop-c01]] 事件路径负责"及时"、定时扫描负责"全"——可靠性来自两路都读当前状态再比对修正；修复要幂等，调节器只自动修它能安全修的，其余交给人（可用 · active）
- [[reconciliation-loop-c02]] 回收要两个方向——会话层从状态库往外只能清有记录的，状态库没有记录的沙箱与删记录后的快照镜像都会泄漏；补一个从外往里的对账器两者合起来才完整（已验证 · active）
- [[reconciliation-loop-c03]] 对账删除要刻意保守——只认归属标签齐全的资源、安全期长于"操作超时"、删前按 ID 重读、旧 tag 只摘不删 manifest、先跑几天报告模式再开删除（待验证 · active）
- [[reconciliation-loop-c04]] 快照仓库是回收里增长最快又最没人看的部分——每次 checkpoint 或暂停多一个 tag，要单独定每会话保留几个、会话删除连仓库删、配 untagged manifest 保留策略（已验证 · active）
- [[reconciliation-loop-c05]] controller 的周期复查也是调和——Agent CRD controller 每 20 秒按 tag 重新解析 skills 包 digest，tag 被挪动时 Pinned 只在 status 告警、Track 生成新 revision（待验证 · active）
- [[reconciliation-loop-c06]] 完整部署是一次调和——期望状态是 chart 里的版本号，手工换上去的镜像和规则只活到下一次完整部署（已验证 · active）
- [[reconciliation-loop-c07]] 不是所有输入都在调和范围里——operator 只在启动时读的配置，改了也不会生效，要靠重启触发重新生成（已验证 · active）

**说明本页关联的 Claim**

- 本页 `is-a` [[feedback-loop]]：[[reconciliation-loop-c01]]
- 本页 `uses` [[negative-feedback]]：[[reconciliation-loop-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c01）
- 2026-11-23：/extract-knowledge 收入系列 14，新增"完整部署是一次调和"和"启动时读的配置不在调和范围里"两条，分别对应期望状态的定义与调和范围的边界。

- 2026-10-26 / 10-29：标签守护一文单篇单实现，`reconciliation-loop` HOLD，作 [[feedback-loop]] Claim 收入。复核阈值：第二个独立的调和实现。
- 2026-11-14：AKS Agent Runtime 系列 05 的沙箱 / 快照对账器（另一领域、另一实现）命中阈值，系列 07 的 controller 复查是第三处。用户裁决建页，[[feedback-loop]] 原 Claim 迁入本页首条，该页保留指向。
- `alert-escalation-tiering`（告警分层）随原 HOLD 一起，仍收在首条 Claim 里，不单独建页。
- 2026-12-21：重复 Claim feedback-loop-c04 并入 [[reconciliation-loop-c01]] 后删除

## 关联概念

- [[cybernetics-agent-design]] — `implements` Kubernetes controller 是控制论反馈闭环在软件工程里的实现形态
- [[negative-feedback]] — `uses` 每一路都以"读当前状态 → 比对 → 修偏差"的负反馈为单元
- [[feedback-loop]] — `is-a` 反馈闭环在运维与平台工程中的具体形态：持续对比期望状态并消除偏差

## 来源日记

- [[2026-10-26-周一]] — 标签守护成文
- [[2026-11-12-周四]] — 系列 05 对账器 PoC
- [[Azure资源标签守护：事件订阅与定时扫描的自动修复]] — 事件 + 定时扫描双路调和
- [[AKS-Agent-Runtime系列05：会话生命周期与回收]] — 从状态库往外 vs 从外往里、保守规则、快照仓库
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — controller 周期复查 tag 挪动
- [[AKS-Agent-Runtime系列14：让PoC能交给别人部署]] — 完整部署按 chart 版本号覆盖手工改动；operator 启动时读的平台登记

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 reconciliation-loop `is-a` feedback-loop；去掉关系 reconciliation-loop `part-of` agent-runtime；去掉关系 reconciliation-loop `part-of` feedback-loop｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 702aec7a
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reconciliation-loop]] `constrains` [[agent-session-control-plane]]｜—｜批准关系 [[reconciliation-loop]] `constrains` [[agent-session-control-plane]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 702aec7a
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reconciliation-loop]] `implements` [[cybernetics-agent-design]]｜—｜批准关系 [[reconciliation-loop]] `implements` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 702aec7a
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 reconciliation-loop `constrains` agent-session-control-plane｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 167dd526
