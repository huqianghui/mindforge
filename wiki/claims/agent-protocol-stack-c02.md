---
title: "协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了"
id: agent-protocol-stack-c02
tags:
  - wiki
  - claim
---

### Claim: 协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了
- **ID**：agent-protocol-stack-c02
- **关于**：[[agent-protocol-stack]]、[[a2a-protocol]]、[[ag-ui-protocol]]、[[model-context-protocol]]
- **关于关系**：[[a2a-protocol]] `part-of` [[agent-protocol-stack]]；[[ag-ui-protocol]] `part-of` [[agent-protocol-stack]]；[[model-context-protocol]] `part-of` [[agent-protocol-stack]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AG-UI协议解析]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AG-UI协议解析]]
  - 官方文档｜2026-12-28｜支持｜[A2A Life of a Task](https://github.com/a2aproject/A2A/blob/main/docs/topics/life-of-a-task.md)｜A2A Agent 用 contextId 管理自己的会话状态，Message 与 Task 如何落到内部由 Agent 决定
  - 官方文档｜2026-12-28｜支持｜[agentgateway FAQ](https://agentgateway.dev/docs/standalone/latest/faqs)｜同一个代理处理 LLM、MCP、A2A 流量，做路由、认证、授权与流量策略
  - 推断｜2026-12-28｜支持｜[A2A Specification](https://a2a-protocol.org/latest/specification/)｜协议只定义交互契约，内部执行不透明，会话语义翻译落在各 runtime；"开源项目替不了"一句是推断，没有官方原句
- **复核**：2026-12-28 确认——依据：[A2A Life of a Task](https://github.com/a2aproject/A2A/blob/main/docs/topics/life-of-a-task.md)、[agentgateway FAQ](https://agentgateway.dev/docs/standalone/latest/faqs)、[A2A Specification](https://a2a-protocol.org/latest/specification/)

> 自建 agent platform 时：A2A 的 task / message 要变成"建子会话、投递一轮"，会话的更新流要转成 A2A 的流式事件；MCP 工具调用要落到同一套会话 API（参考实现就是把会话 API 包成 MCP server，因为编码 harness 是 MCP 客户端）；前端经 AG-UI 订阅的也应是这套会话的事件流。网关（agentgateway 能同时代理 A2A 与 MCP）只解决路由、认证与按工具授权，协议到会话语义的翻译要自己写。framework 侧的好处是对称的：前端经 AG-UI、调用方经 A2A / Responses，都不关心背后用哪个框架（[[agent-framework]]）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fe91e304
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→a2a-protocol `part-of` agent-protocol-s…｜不变｜边 Claim 归位：论断说明 [[a2a-protocol]] `part-of` [[agent-protocol-stack]]；[[ag-ui-protocol]] `part-of` [[agent-protocol-stack]]；[[model-context-protocol]] `part-of` [[agent-protocol-stack]]（2026-12-25 用户确认按预判写回）｜校验 7c35d756
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-11-16→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[A2A Life of a Task](…；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：A2A 官方文档明说 Agent 内部用 contextId 管理自己的会话/LLM 上下文、Task 与 Message 的映射由 Agent 自己决定，协议只管交互契约；agentgateway 官方文档确认它同时代理 MCP 与 A2A、做路由/认证/授权；AG-UI 官方文档确认它是前端与 Agent 之间的运行时事件协议。与"协议到会话语义的翻译要自己写"相容，但"开源项目替不了"属判断，没有一手原句。｜校验 50ae836c
