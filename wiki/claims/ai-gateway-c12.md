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
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列08：Agent-Grid的网络层管控]]
  - 官方文档｜2026-12-27｜支持｜[What is Azure Agent Grid?（Limitations）](https://learn.microsoft.com/en-us/azure/agent-grid/overview)｜仍为 limited preview；SPIFFE 短期 X.509 证书 + mTLS；只支持 ACI 沙箱组（公网 IP）与 AKS，不支持 Foundry hosted agent、ACA、Copilot Studio；每 grid 100 成员；工作负载身份未接 Entra Agent ID
  - 官方文档｜2026-12-27｜支持｜[配置 Azure Agent Grid](https://learn.microsoft.com/zh-cn/azure/agent-grid/configure-agent-grid)｜五类策略；第一条适用的策略起决定作用；成员适用 FQDN、URL 或 MCP 策略时其余流量默认拒绝
- **复核**：2026-12-27 确认——依据：[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)、[配置 Azure Agent Grid](https://learn.microsoft.com/zh-cn/azure/agent-grid/configure-agent-grid)

> 五类：FQDN、URL、MCP 工具、TLS 检查、Prompt Shields，不改 agent 代码也不装 sidecar。limited preview 边界：只支持 ACI 沙箱组和 AKS（不支持 Foundry hosted agent、ACA、Copilot Studio），每个 grid 最多 100 个成员，工作负载身份还没接 Entra Agent ID；第一次配很容易把模型调用一起断掉。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1d4f4043
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-29→2026-12-27；复核 （无）→2026-12-27 确认——依据：[What is Azure Agent …；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 7da99b0c
