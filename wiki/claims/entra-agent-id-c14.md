---
title: "微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份"
id: entra-agent-id-c14
tags:
  - wiki
  - claim
---

### Claim: 微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份
- **ID**：entra-agent-id-c14
- **关于**：[[entra-agent-id]]、[[copilot-studio]]
- **关于关系**：[[copilot-studio]] `uses` [[entra-agent-id]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 所以"Agent ID"在三个产品里对应的对象粒度不一样，比较或审计时要先看是哪个 blueprint、几个实例。
