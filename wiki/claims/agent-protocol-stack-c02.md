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
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AG-UI协议解析]]

> 自建 agent platform 时：A2A 的 task / message 要变成"建子会话、投递一轮"，会话的更新流要转成 A2A 的流式事件；MCP 工具调用要落到同一套会话 API（参考实现就是把会话 API 包成 MCP server，因为编码 harness 是 MCP 客户端）；前端经 AG-UI 订阅的也应是这套会话的事件流。网关（agentgateway 能同时代理 A2A 与 MCP）只解决路由、认证与按工具授权，协议到会话语义的翻译要自己写。framework 侧的好处是对称的：前端经 AG-UI、调用方经 A2A / Responses，都不关心背后用哪个框架（[[agent-framework]]）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fe91e304
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→a2a-protocol `part-of` agent-protocol-s…｜不变｜边 Claim 归位：论断说明 [[a2a-protocol]] `part-of` [[agent-protocol-stack]]；[[ag-ui-protocol]] `part-of` [[agent-protocol-stack]]；[[model-context-protocol]] `part-of` [[agent-protocol-stack]]（2026-12-25 用户确认按预判写回）｜校验 7c35d756
