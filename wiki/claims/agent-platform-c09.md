---
title: "微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域"
id: agent-platform-c09
tags:
  - wiki
  - claim
---

### Claim: 微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域
- **ID**：agent-platform-c09
- **关于**：[[agent-platform]]、[[ai-gateway]]
- **关于关系**：[[ai-gateway]] `part-of` [[agent-platform]]
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列05：完整Agent方案的三条路线]]
  - 官方文档｜2026-12-28｜支持｜[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)｜Agent 365 不在连接平台的请求路径上，只读注册信息与平台已有的遥测；其他平台暂无运行时控制
  - 官方文档｜2026-12-28｜限定｜[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)｜Bedrock 有 Global Secure Access 网络策略通道（私有预览）
  - 官方文档｜2026-12-28｜支持｜[AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)｜AI gateway 可纳管 Bedrock 等他云模型流量
- **复核**：2026-12-28 修订——依据：[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)、[AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)

> 能管的是经过 AI Gateway、APIM、Global Secure Access 或接了 SDK 的那部分；AWS 上的 agent 直接调 Bedrock，Agent 365 管不到具体请求（只读取平台注册信息与平台自己写出的遥测；Bedrock 另有 Global Secure Access 网络策略通道，处于私有预览）。延迟和跨云出站流量要先评估。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b79e34a6
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→ai-gateway `part-of` agent-platform｜不变｜边 Claim 归位：论断说明 [[ai-gateway]] `part-of` [[agent-platform]]（2026-12-25 用户确认按预判写回）｜校验 f450f70a
- 2026-12-28 16:27｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Connected platforms …；新增证据 官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Agent 365 对连接平台是只读、不在请求路径上，运行时控制目前基本无（仅 Bedrock 有 Global Secure Access 网络策略，且为私有预览），AI gateway 可把 Bedrock 等他云模型纳入统一治理，这些核到，判断成立；需把"只看得到元数据"限定为读取平台自己的遥测与注册信息，并补上 Bedrock 的 GSA 预览通道。｜校验 f0293126
