---
title: "在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建"
id: model-context-protocol-c03
tags:
  - wiki
  - claim
---

### Claim: 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建
- **ID**：model-context-protocol-c03
- **关于**：[[model-context-protocol]]、[[agent-session-control-plane]]、[[ai-gateway]]、[[agent-runtime]]、[[agent-harness]]
- **关于关系**：[[agent-session-control-plane]] `uses` [[model-context-protocol]]；[[ai-gateway]] `uses` [[model-context-protocol]]；[[model-context-protocol]] `constrains` [[agent-runtime]]；[[model-context-protocol]] `uses` [[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]、[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
  - 官方文档｜2026-12-28｜支持｜[About Agent Substrate on GKE](https://cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)｜open network connections (such as database sessions or connections to MCP servers) aren't preserved when an agent suspends
  - 官方文档｜2026-12-28｜支持｜[agentgateway MCP configuration modes](https://agentgateway.dev/docs/standalone/1.6.x/documentation/mcp/configuration-modes)｜多 target 合并成一个 MCP server，工具名默认加 target 前缀，可用 MCP authorization 过滤；也可按路径拆成独立端点
  - 官方文档｜2026-12-28｜限定｜[MCP Key Changes 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)｜新规范已去掉 initialize 握手与协议级会话，"有状态长连接"只适用于旧版规范与 stdio 进程
- **复核**：2026-12-28 修订——依据：[About Agent Substrate on GKE](https://cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)、[agentgateway MCP configuration modes](https://agentgateway.dev/docs/standalone/1.6.x/documentation/mcp/configuration-modes)、[MCP Key Changes 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md)

> 一、协议选择：沙箱里的 Claude Code、Codex 都是 MCP 客户端、不说 A2A，所以参考实现把"建会话、投递、读更新、读条目、中止"包成一个 MCP server 给 agent 调 agent 用，跨框架的 agent 才用 A2A（[[agent-session-control-plane]]）。二、网关聚合：agentgateway 把两个 stdio server 合成 22 个带前缀的工具，按工具授权后 tools/list 只露出允许的，但一个 server 依赖装不上时客户端 initialize 直接 500，另一个正常的也用不了——不相关的 server 要拆到不同路由（[[ai-gateway]]）。三、暂停：MCP（2025-11-25 及之前的规范）是有状态长连接，2026-07-28 版已改为无状态，但 stdio 进程与流式连接仍会随暂停丢失；Agent Substrate 文档写明挂起不保留打开的连接（含到 MCP server 的连接），rootfs 快照与 PVC 方式同样不跨暂停保留连接，恢复后要重连（[[agent-runtime]]）。治理一侧的判断——MCP 把接入成本变成治理成本——见 [[model-harness-codesign]]。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 21c05388
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[About Agent Substrat…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：沙箱暂停断连有 GKE Agent Substrate 官方文档原句支持；网关聚合与工具前缀有 agentgateway 官方文档支持；"一个 server 起不来拖垮入口"官方文档没找到，只能靠库内实测；另外"MCP 是有状态长连接"的前提在 MCP 2026-07-28 规范里已改为无状态，需加版本限定。｜校验 3b0ba70f
