---
title: "一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外"
id: agent-platform-c08
tags:
  - wiki
  - claim
---

### Claim: 一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外
- **ID**：agent-platform-c08
- **关于**：[[agent-platform]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `part-of` [[agent-platform]]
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
  - 官方文档｜2026-12-28｜支持｜[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)｜第三方 agent 只读同步；代码级身份、可观测需 Agent 365 SDK
  - 官方文档｜2026-12-28｜限定｜[AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)｜AI gateway 是 API Management 的能力扩展，并可直接集成进 Foundry；另有 AI Gateway 层级（预览）
  - 官方文档｜2026-12-28｜限定｜[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)｜Hosted agents 可跑在自有 AKS 集群（预览），"托管运行时只在 Azure 上"的边界松动为"控制面在 Foundry、算力可在自有 AKS"
- **复核**：2026-12-28 修订——依据：[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)、[AI gateway capabilities in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities)、[Microsoft Foundry Blog](https://devblogs.microsoft.com/foundry)

> 第三方平台的 agent 只能只读同步进 Agent 365，代码级的身份与观测要接 Agent 365 SDK；网关侧的 AI gateway 是 API Management 的能力扩展（另有 AI Gateway 层级预览，也可直接集成进 Foundry），入站的 AGC 本轮未核；托管运行时的控制面在 Foundry，算力默认在 Azure（Hosted agents 可部署到自有 AKS，预览），策略也只在流量经过微软组件时才生效。全开源方案能搭起来，缺的是 agent 作为一等身份对象的生命周期治理和 DLP、合规这一层；混合方案让 Entra 与 Agent 365 做唯一台账和身份源，他云数据路径用 agentgateway 与 kagent。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b46922b2
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-harness `part-of` agent-platform｜不变｜边 Claim 归位：论断说明 [[agent-harness]] `part-of` [[agent-platform]]（2026-12-25 用户确认按预判写回）｜校验 383e7ad0
- 2026-12-28 16:27｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Connected platforms …；新增证据 官方文档/支持、官方文档/限定、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Agent 365 GA、第三方只读同步（预览）、代码级身份与观测要接 Agent 365 SDK、AI Gateway 能纳管 Bedrock 等他云模型，这些核到；"网关拆成 AI Gateway、APIM、AGC 三个产品"的现状已变：官方把 AI gateway 并入 API Management，还有 AI Gateway 层级（预览）与 Foundry 内的 AI gateway，AGC 本轮未核。"七层"划分是作者的归纳。｜校验 dc3d871c
