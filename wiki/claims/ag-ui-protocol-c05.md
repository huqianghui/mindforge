---
title: "第四块拼图是 A2UI——A2UI 描述\"画什么\"，AG-UI 处理\"怎么交互\"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A"
id: ag-ui-protocol-c05
tags:
  - wiki
  - claim
---

### Claim: 第四块拼图是 A2UI——A2UI 描述"画什么"，AG-UI 处理"怎么交互"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A
- **ID**：ag-ui-protocol-c05
- **关于**：[[ag-ui-protocol]]、[[a2a-protocol]]、[[a2ui-protocol]]
- **关于关系**：[[ag-ui-protocol]] `contrasts` [[a2ui-protocol]]；[[a2ui-protocol]] `contrasts` [[ag-ui-protocol]]
- **来源**：[[A2UI协议解析]]、[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-10-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]

> 发起方不同：A2A 与 A2UI 由 Google 发起，AG-UI 由 CopilotKit 发起（已集成 LangGraph、CrewAI、Microsoft Agent Framework、Google ADK）。组合示例：React 前端经 AG-UI 与主 Agent 交互，主 Agent 经 A2A 委派独立财务 Agent、经 MCP 访问企业 API，再生成 A2UI 描述交给前端 Renderer。CopilotKit 会自动把 A2UI 消息转成 AG-UI 事件；但"装了 AG-UI ≠ 有 A2UI Renderer"。两个边界：AG-UI 的 Tool Call 事件只是把调用过程展示给前端，≠ MCP，前端不应因收到 `TOOL_CALL_START` 就自己执行工具；AG-UI 的应用状态 ≠ A2UI 的 Data Model，不要默认完全同步。本页摘要里的"三大协议"由此扩为四协议。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b122c551
