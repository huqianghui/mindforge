---
title: "四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具"
id: agent-protocol-stack-c01
tags:
  - wiki
  - claim
---

### Claim: 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具
- **ID**：agent-protocol-stack-c01
- **关于**：[[agent-protocol-stack]]、[[a2a-protocol]]、[[a2ui-protocol]]、[[ag-ui-protocol]]、[[model-context-protocol]]
- **关于关系**：[[a2a-protocol]] `part-of` [[agent-protocol-stack]]；[[a2ui-protocol]] `part-of` [[agent-protocol-stack]]；[[ag-ui-protocol]] `part-of` [[agent-protocol-stack]]；[[model-context-protocol]] `part-of` [[agent-protocol-stack]]；[[a2ui-protocol]] `contrasts` [[a2a-protocol]]；[[a2a-protocol]] `contrasts` [[model-context-protocol]]
- **来源**：[[AG-UI协议解析]]、[[A2UI协议解析]]、[[企业级A2A方案：从微服务治理到Agent互操作层]]、[[03-Model-Context-Protocol]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AG-UI协议解析]]
  - 推断｜2026-11-16｜支持｜[[A2UI协议解析]]
  - 推断｜2026-11-16｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]
  - 推断｜2026-11-16｜支持｜[[03-Model-Context-Protocol]]

> MCP：agent ↔ 工具，Host / Client / Server、tools / resources / prompts。A2A：agent ↔ agent，对方是不透明的独立 agent，经 Agent Card 声明能力、以 Task 跟踪生命周期。AG-UI：agent 后端 ↔ 前端，把流式文本、工具调用、HITL 确认、状态同步标准化成双向事件流，传输不绑定。A2UI：agent 用声明式 JSON 描述界面，客户端只用自己 Catalog 里注册过的组件渲染、不执行 agent 的代码；它与传输无关，AG-UI 是最常见的承载。容易混的两组：A2A 与 MCP 不是替代——同团队、共享状态、延迟敏感的步骤留在 framework 内编排或走 MCP，跨团队独立的 agent 才上 A2A；AG-UI 与 A2UI 不是同一件事——装了 AG-UI 不等于有 A2UI Renderer。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 90b90b2f
- 2026-12-25 14:17｜/edge-claims｜关于关系 a2a-protocol `part-of` agent-protocol-s…→a2a-protocol `part-of` agent-protocol-s…｜不变｜边 Claim 归位：补说明 [[a2ui-protocol]] `contrasts` [[a2a-protocol]]；[[a2a-protocol]] `contrasts` [[model-context-protocol]]（四协议按连接方向分工，2026-12-25 用户确认）｜校验 35456241
