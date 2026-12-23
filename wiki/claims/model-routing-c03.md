---
title: "模型路由的价值是 Pattern 而非具体 repo——MCP 让它平台无关"
id: model-routing-c03
tags:
  - wiki
  - claim
---

### Claim: 模型路由的价值是 Pattern 而非具体 repo——MCP 让它平台无关
- **ID**：model-routing-c03
- **关于**：[[model-routing]]、[[model-context-protocol]]
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-11｜支持｜[[CodexSaver：基于MCP的模型路由]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 model routing、MCP、Pattern：wiki/concepts/model-routing.md）；任意 MCP 客户端可接入属于协议层性质

> CodexSaver 本质是一个 **MCP Server**，通过标准 MCP 协议暴露 `delegate_task` 工具——MCP 是开放协议，任何支持 MCP 的 Coding Agent（Claude Code/Copilot/Cursor）都能接入或自写精简版（核心逻辑约 100 行：接任务 → 规则判风险 → 低风险调廉价 API / 高风险返回 takeover）。价值不在某个 repo 实现，而在「通过 MCP 把任务分级委派给不同成本模型」这个 Pattern。区别于各平台原生分级：Claude Code 的 `model` 参数选 haiku/sonnet/opus 是 **Agent 级**分级，MCP 路由是 **task 级**细粒度 + 完全自定义规则 + 可接第三方/本地模型。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 81471113
