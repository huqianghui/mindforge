---
title: "选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制\"离模型越近越可移植\""
id: harness-engineering-c17
tags:
  - wiki
  - claim
---

### Claim: 选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制"离模型越近越可移植"
- **ID**：harness-engineering-c17
- **关于**：[[harness-engineering]]、[[agent-harness]]、[[copilot-studio]]
- **关于关系**：[[agent-harness]] `grounds` [[harness-engineering]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-30｜支持｜[[Foundry-Toolbox与Skills解析]]
- **复核**：2026-12-21 修订（冲突 #4）——依据：[[copilot-studio-harness-selection-c01]]（harness 建后不能互转）；"换 harness"补上"要重建"的限定

> Copilot Studio 一个产品里并存多种 harness，官方现行组成是 Microsoft Copilot harness、Customer Conversation harness、standard harness，原来的经典编排与生成式编排都已归入 standard（概览页另一处写作 GitHub Copilot harness，官方口径尚未统一；原记录"经典低代码编排、生成式编排、Copilot 运行时"三分已过时）。同一需求换 harness 要重建 agent（harness 建后不能互转），跑出的行为也不同——"选 harness 就是选行为语义"的直接产品证据。由此得出跨 harness 可移植性分层：**skill（纯文本指令）与 MCP（协议标准）可移植性高；instructions/system prompt 中等（各平台注入方式不同）；subagent、hook、plugin 可移植性低（深度绑定特定 harness 实现）**。规律一句话："离模型越近越可移植"——离模型近的资产只依赖模型能读文本，离模型远的资产依赖 harness 私有机制。资产投资应优先沉淀在可移植层。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0ad6e8bf
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-harness `grounds` harness-enginee…｜不变｜边 Claim 归位：论断说明 [[agent-harness]] `grounds` [[harness-engineering]]（2026-12-25 用户确认按预判写回）｜校验 89516616
