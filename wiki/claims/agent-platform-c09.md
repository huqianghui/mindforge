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
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 能管的是经过 AI Gateway、APIM、Global Secure Access 或接了 SDK 的那部分；AWS 上的 agent 直接调 Bedrock，Agent 365 管不到具体请求。延迟和跨云出站流量要先评估。
