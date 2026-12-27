---
title: "agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份"
id: ai-gateway-c13
tags:
  - wiki
  - claim
---

### Claim: agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份
- **ID**：ai-gateway-c13
- **关于**：[[ai-gateway]]、[[a2a-protocol]]、[[agent-runtime]]、[[model-context-protocol]]
- **关于关系**：[[ai-gateway]] `uses` [[a2a-protocol]]；[[ai-gateway]] `uses` [[model-context-protocol]]
- **来源**：[[agentgateway的定位与扩展机制]]
- **首次出现**：2026-11-25
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[agentgateway的定位与扩展机制]]
  - 官方文档｜2026-12-27｜支持｜[agentgateway Introduction](https://agentgateway.dev/docs/standalone/latest/documentation/about/introduction/)｜“a general-purpose HTTP and gRPC data plane”，同一代理承载 LLM、MCP、A2A 流量
  - 官方文档｜2026-12-27｜支持｜[agentgateway FAQs](https://agentgateway.dev/docs/standalone/latest/documentation/faqs/)｜agentgateway 假设 MCP server 与 agent 已存在，开发与运行交给 kagent
  - 第三方文章｜2026-12-27｜支持｜[Agent Registry and Discovery（agentgateway#2254）](https://github.com/agentgateway/agentgateway/issues/2254)｜维护者：注册发现放在 aregistry.ai 这类上层项目；七类扩展点本轮未逐项重核
- **复核**：2026-12-27 确认——依据：[agentgateway Introduction](https://agentgateway.dev/docs/standalone/latest/documentation/about/introduction/)、[agentgateway FAQs](https://agentgateway.dev/docs/standalone/latest/documentation/faqs/)

> 维护者明确把注册发现交给 agentregistry、托管交给 kagent。内置不够时有七类扩展点，协议大多沿用 Envoy 的 ext_authz、ext_proc 和限流服务，另有 HTTP 回调式内容防护与模型选择、按 MCP 语义处理工具调用的 ExtMCP；扩展失败时一律默认拒绝。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 eb972deb
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-29→2026-12-27；复核 （无）→2026-12-27 确认——依据：[agentgateway Introdu…；新增证据 官方文档/支持、官方文档/支持、第三方文章/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 56a70dcf
