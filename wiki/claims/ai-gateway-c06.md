---
title: "网关可以按出身分两类——从现有 API 网关加插件扩展（Kong、APIM、Higress、Envoy AI Gateway）与为 AI 流量新写（agentgateway、LiteLLM）；注册中心不在数据路径上"
id: ai-gateway-c06
tags:
  - wiki
  - claim
---

### Claim: 网关可以按出身分两类——从现有 API 网关加插件扩展（Kong、APIM、Higress、Envoy AI Gateway）与为 AI 流量新写（agentgateway、LiteLLM）；注册中心不在数据路径上
- **ID**：ai-gateway-c06
- **关于**：[[ai-gateway]]
- **来源**：[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 官方文档｜2026-12-27｜支持｜[Nacos Agent 管理](https://nacos.io/docs/next/manual/user/ai/agent-registry)｜“实际的消息、任务和流式调用由 Agent 应用及其协议客户端完成”，注册中心不在数据路径上
  - 官方文档｜2026-12-27｜支持｜[agentgateway Introduction](https://agentgateway.dev/docs/standalone/latest/documentation/about/introduction/)｜对比“Traditional API gateways … such as Envoy, were built … for RESTful microservices”，agentgateway 为 MCP 这类有状态协议设计
  - 规范｜2026-12-28｜限定｜[MCP Spec 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)｜2026-07-28 版去掉 initialize 握手与协议级会话，改为无状态；2025-11-25 及之前为有状态连接
- **复核**：2026-12-28 修订——依据：[MCP Spec 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)

> 前一类沿用已有网关的运维、计费与门户，MCP / A2A 能力看版本与授权；后一类为 MCP、A2A 这类长连接、流式双向的协议从头设计（MCP 在 2025-11-25 及之前的规范里有协议级会话，2026-07-28 版改为无状态）。Nacos 是注册中心，托管 AgentCard 与 MCP server 元数据，提供搜索、发现、订阅，请求不经过它——解决"找得到"，AI 网关解决"调得通、管得住"；阿里生态里与之配对的网关是 Higress。能力来自各项目文档，除 agentgateway 外未实测，版本间变化快。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fd1dbe26
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-15→2026-12-27；复核 （无）→2026-12-27 确认——依据：[Nacos Agent 管理](http…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 6f34b7c1
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜最近更新 2026-12-27→2026-12-28；复核 2026-12-27 确认——依据：[Nacos Agent 管理](http…→2026-12-28 修订——依据：[MCP Spec 2026-07-28]…；新增证据 规范/限定；引文改写｜不变｜修订：冲突 #2：MCP 2026-07-28 规范改为无状态，"有状态双向流"加规范版本限定｜校验 1e0a14dd
