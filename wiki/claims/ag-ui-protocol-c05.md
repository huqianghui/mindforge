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
- **关于关系**：[[a2ui-protocol]] `contrasts` [[ag-ui-protocol]]
- **来源**：[[A2UI协议解析]]、[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]
  - 官方文档｜2026-12-28｜支持｜[AG-UI README](https://github.com/ag-ui-protocol/ag-ui/blob/main/README.md)｜A2UI 是描述界面的生成式 UI 规范，AG-UI 是承载载荷的运行时协议；AG-UI 由 CopilotKit 创建
  - 官方文档｜2026-12-28｜支持｜[A2UI 官网](https://a2ui.org/)｜A2UI 由 Google 创建、CopilotKit 等参与贡献，A2A 可作为 A2UI 消息的传输
  - 官方文档｜2026-12-28｜限定｜[AG-UI Tools](https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/tools.mdx)｜AG-UI 区分后端定义的工具与前端定义的工具，后者由前端通过 RunAgentInput.tools 传给 Agent 并在前端执行
- **复核**：2026-12-28 修订——依据：[AG-UI README](https://github.com/ag-ui-protocol/ag-ui/blob/main/README.md)、[A2UI 官网](https://a2ui.org/)、[AG-UI Tools](https://github.com/ag-ui-protocol/ag-ui/blob/main/docs/concepts/tools.mdx)

> 发起方不同：A2A 与 A2UI 由 Google 发起，AG-UI 由 CopilotKit 发起（已集成 LangGraph、CrewAI、Microsoft Agent Framework、Google ADK）。组合示例：React 前端经 AG-UI 与主 Agent 交互，主 Agent 经 A2A 委派独立财务 Agent、经 MCP 访问企业 API，再生成 A2UI 描述交给前端 Renderer。CopilotKit 会自动把 A2UI 消息转成 AG-UI 事件；但"装了 AG-UI ≠ 有 A2UI Renderer"。两个边界：AG-UI 的 Tool Call 事件只是把调用过程展示给前端，≠ MCP，对后端定义的工具，前端不应因收到 `TOOL_CALL_START` 就自己执行（那只是把调用过程展示出来）；只有前端自己通过 `RunAgentInput.tools` 声明的工具才由前端执行；AG-UI 的应用状态 ≠ A2UI 的 Data Model，不要默认完全同步。本页摘要里的"三大协议"由此扩为四协议。AG-UI 官方自己的口径是 MCP、A2A、AG-UI 三个互补协议，A2UI 归为被 AG-UI 承载的生成式 UI 规范之一（另有 MCP Apps、Open-JSON-UI），这里的"第四块"是本库的分层说法。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b122c551
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-10-24→2026-12-28；复核 （无）→2026-12-28 修订——依据：[AG-UI README](https:…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：A2UI 描述界面、AG-UI 作运行时协议承载载荷的分工，AG-UI 官方 README 与文档原话支持；发起方与集成名单仍成立；细节上需补充——AG-UI 现在把 AG-UI + MCP + A2A 称为三个互补协议，A2UI 归为生成式 UI 规范；AG-UI 的 tools 包含"前端定义、前端执行"的工具，正文"前端不应因收到 TOOL_CALL_START 就自己执行工具"需限定为后端定义的工具。｜校验 1f19b938
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 ag-ui-protocol `contrasts` a2ui-protoco…→a2ui-protocol `contrasts` ag-ui-protocol｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 6ddb130a
