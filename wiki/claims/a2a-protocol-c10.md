---
title: "A2A 1.x 卡片入口从单个 url 改成 supportedInterfaces 列表——每项写地址、协议绑定与协议版本；官方 Python SDK 的 AgentCard 是 protobuf 定义，可用严格模式防字段名拼错被悄悄忽略"
id: a2a-protocol-c10
tags:
  - wiki
  - claim
---

### Claim: A2A 1.x 卡片入口从单个 url 改成 supportedInterfaces 列表——每项写地址、协议绑定与协议版本；官方 Python SDK 的 AgentCard 是 protobuf 定义，可用严格模式防字段名拼错被悄悄忽略
- **ID**：a2a-protocol-c10
- **关于**：[[a2a-protocol]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 协议绑定取 JSONRPC / gRPC / HTTP+JSON。三张生成的卡片做两次校验：先用 SDK 的 `A2ACardResolver` 按 well-known 路径拉取解析，再用 protobuf 严格模式解析一遍（不认识的字段直接报错），三张都通过。这是本页"0.3→1.0 破坏性改名"Claim 的又一处具体改动。版本事实，未逐条对照规范原文。
