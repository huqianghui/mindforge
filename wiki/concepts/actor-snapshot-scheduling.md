---
title: "Actor Snapshot Scheduling"
created: "2026-11-14"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent-runtime
  - sandbox
  - checkpoint
  - scheduling
aliases:
  - "actor 与执行单元分离"
  - "快照换出调度"
  - "会话暂停与恢复"
related:
  - "[[agent-runtime]]"
  - "[[agent-sandbox]]"
  - "[[agent-session-control-plane]]"
  - "[[durable-execution]]"
  - "[[credential-out-of-sandbox]]"
---

# Actor Snapshot Scheduling（actor 与执行单元分离、快照换出）

## 摘要

把有状态的 agent 实例（actor / 会话）和执行它的沙箱 pod（worker）拆开：pod 仍是执行单元，但不再是 agent 的部署、身份、生命周期单元。实例空闲时把状态快照到外部存储、释放执行单元；有请求来时从快照恢复到任意一个空闲的执行单元上。这样要准备的执行单元数取决于**同时在忙**的实例数，而不是 agent 或会话的总数。

两个独立实现是 Agent Substrate（actor / worker，内存与文件系统快照进对象存储，2026-11-05 发布 1.0 并在 GKE 上 GA）和 OpenSandbox 的 Durable 会话（workload provider 用 BatchSandbox 时，容器 rootfs 提交成 OCI 镜像推到 registry，恢复时用该镜像新建 Pod）。同叫"暂停"，三种后端留下的东西不同：Substrate 留内存与文件、断开所有连接；OpenSandbox + BatchSandbox 留整个 rootfs、不留进程；agent-sandbox 的 Suspended（也是 OpenSandbox 叠在 agent-sandbox 上的生产配置）只留 PVC。它们的共同代价在快照本身：快照范围决定恢复后还剩什么，快照耗时决定空闲阈值能压多短。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[actor-snapshot-scheduling-c01]] actor 与执行单元分离——空闲时快照释放 worker、请求来了恢复到任意空闲 worker；要准备的 worker 数取决于同时在忙的 actor 数（可用 · active）
- [[actor-snapshot-scheduling-c02]] 快照范围决定恢复后剩什么——OpenSandbox 用 BatchSandbox 时 rootfs 快照保留整个容器文件系统（含 `/tmp` 与 harness 原生会话文件），不保留内存与进程；换成 agent-sandbox 作 workload provider，暂停只剩 PVC（已验证 · active）
- [[actor-snapshot-scheduling-c03]] 快照耗时决定空闲阈值的下限——每轮结束 checkpoint 与暂停各 commit 一次、各约 30~40 秒，恢复约 10 秒；阈值短于 checkpoint 时暂停只能排队（已验证 · active）
- [[actor-snapshot-scheduling-c04]] 恢复时出站白名单按应用当前权限重新下发——撤销对暂停会话在恢复那一刻生效；而带内存的快照会把暂停时的凭据与身份一起冻住（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-sandbox-c18]] actor 与执行单元分离——pod 仍是执行单元，但不再是 agent 的部署、身份、生命周期单元（待验证 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[credential-out-of-sandbox]]：[[actor-snapshot-scheduling-c04]]
- 本页 `part-of` [[agent-sandbox]]：[[actor-snapshot-scheduling-c01]]、[[agent-sandbox-c18]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-16：/revalidate（漂移复核）——4 条确认、2 条修订：Agent Substrate 由 pre-1.0 改为 1.0 GA 及其三条限制；rootfs 快照限定为 BatchSandbox 配置，补上生产配置下暂停只剩 PVC。
- 2026-11-04：HOLD，单篇（Agent 基础设施系列 03）、与 Agent Substrate 一个 pre-1.0 项目强绑定，作 [[agent-sandbox]] Claim 收入（0.55）。复核阈值：第二个独立实现。
- 2026-11-14：AKS Agent Runtime 系列 05 的 OpenSandbox Durable 会话是第二个实现（rootfs → OCI 镜像而非内存快照），用户裁决建页。[[agent-sandbox]] 原 Claim 精简为指向本页。
- Substrate 侧仍无自己的实测，超售密度的收益是项目方声明；OpenSandbox 侧有实测但只量了单会话。

## 关联概念

- [[agent-runtime]] — `part-of` agent runtime 的调度与生命周期子层
- [[agent-sandbox]] — `part-of` 沙箱"房间怎么分"一件中，环境分配与回收的一种调度形态
- [[credential-out-of-sandbox]] — `constrains` 快照里的凭据与身份会过期或被冻结，恢复时必须从沙箱外重新取
- [[durable-execution]] — `contrasts` 前者让流程在执行者换掉后接着做，后者让执行单元在空闲时被换出；一个管故障、一个管密度（候选）

## 来源日记

- [[2026-11-02-周一]] — Agent 基础设施系列 03 成文
- [[2026-11-12-周四]] — 系列 05 Durable / Ephemeral PoC
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — actor / worker 模型、快照范围
- [[AKS-Agent-Runtime系列05：会话生命周期与回收]] — rootfs commit、耗时、恢复时白名单重发
- [[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]] — 暂停恢复后 harness 记得上一轮

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 actor-snapshot-scheduling `part-of` agent-runtime；批准关系 actor-snapshot-scheduling `part-of` agent-session-control-plane｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a78c222b
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜改回候选 actor-snapshot-scheduling `contrasts` durable-execution｜—｜改为候选 [[actor-snapshot-scheduling]] `contrasts` [[durable-execution]]：差别没人写（2026-12-25 用户确认）｜校验 fdc0397b
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜改回候选 actor-snapshot-scheduling `part-of` agent-session-control-plane｜—｜改为候选 [[actor-snapshot-scheduling]] `part-of` [[agent-session-control-plane]]：与 part-of agent-runtime 归属重复（2026-12-25 用户确认）｜校验 d6776432
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 actor-snapshot-scheduling `part-of` agent-session-control-plane｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 90fc7e97
