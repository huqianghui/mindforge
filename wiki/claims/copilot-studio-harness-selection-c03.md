---
title: "\"能否被应用同步调用\"对所有 harness 都是否（2026-10 实测四种）——这一维不再区分选项，只决定集成方式（workflow 异步中转，或让人直接用 agent）"
id: copilot-studio-harness-selection-c03
tags:
  - wiki
  - claim
---

### Claim: "能否被应用同步调用"对所有 harness 都是否（2026-10 实测四种）——这一维不再区分选项，只决定集成方式（workflow 异步中转，或让人直接用 agent）
- **ID**：copilot-studio-harness-selection-c03
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]
- **来源**：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]、[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **最近核实**：2026-10-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=4（四种 harness 各实测一次同步调用）
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]

> 最初 CS03 判为"要被应用程序化调用只能选 Standard"，10-28 复测推翻：Standard 的 Connector 动作要求回调地址、草稿 agent 被 CORS 拦下；Standard 与 Copilot Chat 发布后经 Work IQ 传 `agentId` 都被忽略；GitHub Copilot harness 三层堵死；Customer Conversation 渠道被 CSP 挡住（推断）。所以选型维度稳定为"任务重量 / 计费 / 运行时"三项，调用入口降为集成约束。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 736f6d89
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 420a8cbd
