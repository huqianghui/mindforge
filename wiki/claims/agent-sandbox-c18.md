---
title: "actor 与执行单元分离——pod 仍是执行单元，但不再是 agent 的部署、身份、生命周期单元"
id: agent-sandbox-c18
tags:
  - wiki
  - claim
---

### Claim: actor 与执行单元分离——pod 仍是执行单元，但不再是 agent 的部署、身份、生命周期单元
- **ID**：agent-sandbox-c18
- **关于**：[[agent-sandbox]]、[[actor-snapshot-scheduling]]
- **关于关系**：[[actor-snapshot-scheduling]] `part-of` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> Agent Substrate 的 actor / worker 与 OpenSandbox Durable 会话是两个独立实现：空闲时快照释放执行单元、请求来了恢复到任意空闲单元，要准备的单元数取决于同时在忙的实例数。2026-11-14 升格为独立概念页，快照范围、耗时、恢复语义全部归口 [[actor-snapshot-scheduling]]，本条只保留结论。
