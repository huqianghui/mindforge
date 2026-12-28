---
title: "每种选择都在三层上定死了几格——锁定看两个维度：harness 自己搭还是现成的、runtime 自己运营还是平台托管"
id: agent-infra-three-layers-c02
tags:
  - wiki
  - claim
---

### Claim: 每种选择都在三层上定死了几格——锁定看两个维度：harness 自己搭还是现成的、runtime 自己运营还是平台托管
- **ID**：agent-infra-three-layers-c02
- **关于**：[[agent-infra-three-layers]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `contrasts` [[agent-infra-three-layers]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]

> "没有哪个产品是没有这些层，只是替你把其中几层定死了。"四个组合各有代表：自己搭 + 自己运营（MAF / LangGraph 跑在 kagent）、自己搭 + 平台托管（Foundry Hosted Agent）、现成 harness + 自己运营（Claude Code / OpenClaw 作为 kagent AgentHarness 或 Substrate actor）、现成 harness + 平台托管（Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness））。其余"只能配置"的（Foundry Prompt Agent、Copilot Studio Standard、Copilot Chat、Customer Conversation）harness 与 runtime 绑死，换 runtime 就要重写 agent。判断是否绑死只有一条：**harness 是不是平台自己的代码**。选型时先找到自己那一行，看被定死的格子里有没有将来一定要改的东西（隔离强度、出站策略、换模型、换编排）。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9be7e279
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 agent-infra-three-layers `contrasts` ag…→agent-harness `contrasts` agent-infra-t…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 66aaeb73
