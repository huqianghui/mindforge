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
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]｜步骤：用 1.x 客户端读卡片，入口在 supportedInterfaces 而非单个 url
  - 规范｜2026-11-13｜支持｜[What's New in A2A Protocol v1.0](https://a2a-protocol.org/latest/whats-new-v1)
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 协议绑定取 JSONRPC / gRPC / HTTP+JSON。三张生成的卡片做两次校验：先用 SDK 的 `A2ACardResolver` 按 well-known 路径拉取解析，再用 protobuf 严格模式解析一遍（不认识的字段直接报错），三张都通过。这是本页"0.3→1.0 破坏性改名"Claim 的又一处具体改动。版本事实，未逐条对照规范原文。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、规范/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7a18b7d8
