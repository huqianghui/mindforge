---
title: "狭义 platform 与 runtime 的治理各有一份——runtime 的治理平面在数据路径上逐请求判断，platform 在数据路径之外管台账、身份生命周期与合规；客户要的\"自主可控\"多半指前者"
id: agent-platform-c03
tags:
  - wiki
  - claim
---

### Claim: 狭义 platform 与 runtime 的治理各有一份——runtime 的治理平面在数据路径上逐请求判断，platform 在数据路径之外管台账、身份生命周期与合规；客户要的"自主可控"多半指前者
- **ID**：agent-platform-c03
- **关于**：[[agent-platform]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
  - 官方文档｜2026-12-28｜支持｜[Microsoft Agent 365 overview](https://learn.microsoft.com/en-us/microsoft-agent-365/overview)｜Agent 365 已 GA；注册表列出微软、合作方与自建 agent，Entra、Purview、Defender 分管访问、数据与威胁
  - 官方文档｜2026-12-28｜支持｜[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)｜连接第三方平台只读、不调用 agent、agent 仍跑在原平台
  - 官方文档｜2026-12-28｜限定｜[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)｜连接平台功能为预览，且只发 agent 标识、不做 Entra Agent ID 入驻
  - 官方文档｜2026-12-28｜支持｜[Microsoft Agent 365 SDK and CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/developer)｜自建 agent 经 SDK 获得 Entra 身份、可观测与注册，与运行栈无关
- **复核**：2026-12-28 修订——依据：[Microsoft Agent 365 overview](https://learn.microsoft.com/en-us/microsoft-agent-365/overview)、[Connected platforms in Microsoft Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)、[Microsoft Agent 365 SDK and CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/developer)

> Runtime 的治理平面：出站网关、模型网关、授权决策点、凭据注入，每个请求都经过（[[ai-gateway]]、[[relationship-based-access-control]]、[[credential-out-of-sandbox]]）。Platform：Agent 365 的注册表纳管微软自家、第三方和自建平台上的 agent，Entra Agent ID 给每个 agent 身份并套上 owner、sponsor、条件访问，Defender 与 Purview 管安全合规——它不运行 agent，也不在请求路径上（Nacos 一类注册中心同理："找得到"不等于"调得通、管得住"）。两处靠 agent 身份、网关路由、OTel trace 对接（层间接口见 [[agent-infra-three-layers]]）。所以跑在自己 AKS 上的 agent 可以经 Agent 365 SDK（代码级身份、可观测、注册）登记进 Agent 365，自建 runtime 不必重造 platform；只读的 Connected platforms 目前面向 Bedrock 等第三方平台、仍为预览，且只发标识不做 Entra Agent ID 入驻。归纳自三篇文章与官方文档，未做 Agent 365 实接。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5a691b2b
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Microsoft Agent 365 …；新增证据 官方文档/支持、官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Agent 365 注册表纳管微软自家、第三方与自建 agent、Entra 管访问、Purview 与 Defender 管合规、连接第三方平台是只读且不在请求路径上的，这些核到；需补两处限定：Agent 365 已 GA（2026-05）；连接的第三方平台目前是预览，且 Agent 365 对已接入平台里的 agent 只发放标识、不做 Entra Agent ID 入驻，要代码级身份需用 Agent 365 SDK。"自主可控多半指前者"是对客户诉求的判断，无外部来源。｜校验 cdbbeb3f
