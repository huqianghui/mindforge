---
title: "微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份"
id: entra-agent-id-c14
tags:
  - wiki
  - claim
---

### Claim: 微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份
- **ID**：entra-agent-id-c14
- **关于**：[[entra-agent-id]]、[[copilot-studio]]、[[foundry-agent-type-selection]]
- **关于关系**：[[copilot-studio]] `uses` [[entra-agent-id]]；[[entra-agent-id]] `grounds` [[foundry-agent-type-selection]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **最近核实**：2026-11-26
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
  - 官方文档｜2026-11-26｜支持｜[Agent 365 集成文档](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration)｜只覆盖 Foundry 一侧

> 所以"Agent ID"在三个产品里对应的对象粒度不一样，比较或审计时要先看是哪个 blueprint、几个实例。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5cb82ee4
- 2026-12-25 14:23｜/edge-claims｜关于 entra-agent-id、copilot-studio→entra-agent-id、copilot-studio、foundry-a…；关于关系 copilot-studio `uses` entra-agent-id→copilot-studio `uses` entra-agent-id；en…｜不变｜边 Claim 归位：Foundry 给每个 agent 配独立 blueprint，Copilot Studio 用全局 blueprint（2026-12-25 第三轮，用户确认准则）｜校验 ca81b29f
