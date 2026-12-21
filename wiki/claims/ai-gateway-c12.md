---
title: "Agent Grid 把 agent 当不可信的内部人、在沙箱外按身份管出站——短期 SPIFFE 证书走 mTLS，五类策略首条命中，对成员配了任一过滤策略其余流量即默认拒绝"
id: ai-gateway-c12
tags:
  - wiki
  - claim
---

### Claim: Agent Grid 把 agent 当不可信的内部人、在沙箱外按身份管出站——短期 SPIFFE 证书走 mTLS，五类策略首条命中，对成员配了任一过滤策略其余流量即默认拒绝
- **ID**：ai-gateway-c12
- **关于**：[[ai-gateway]]、[[workload-identity]]
- **关于关系**：[[ai-gateway]] `uses` [[workload-identity]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 五类：FQDN、URL、MCP 工具、TLS 检查、Prompt Shields，不改 agent 代码也不装 sidecar。limited preview 边界：只支持 ACI 沙箱组和 AKS（不支持 Foundry hosted agent、ACA、Copilot Studio），每个 grid 最多 100 个成员，工作负载身份还没接 Entra Agent ID；第一次配很容易把模型调用一起断掉。
