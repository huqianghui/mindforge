---
title: "blueprint 与 tenant 有两个互相独立的维度——能用在哪些 tenant（single / multitenant），以及每个 tenant 里派生几个 Agent ID（single / multi-instance）；instance 指身份实例，不是运行副本"
id: entra-agent-id-c13
tags:
  - wiki
  - claim
---

### Claim: blueprint 与 tenant 有两个互相独立的维度——能用在哪些 tenant（single / multitenant），以及每个 tenant 里派生几个 Agent ID（single / multi-instance）；instance 指身份实例，不是运行副本
- **ID**：entra-agent-id-c13
- **关于**：[[entra-agent-id]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
  - 官方文档｜2026-12-28｜支持｜[Agent identity blueprints in Microsoft Entra Agent ID](https://learn.microsoft.com/entra/agent-id/agent-blueprint)｜instance mode 决定每个 tenant 可创建几个 Agent ID，"isn't the same as the blueprint's single-tenant or multitenant configuration"；该节标注 preview
  - 官方文档｜2026-12-28｜支持｜[Overview of agent identities](https://learn.microsoft.com/en-za/entra/agent-id/agent-identities)｜multi-instance 由 blueprint 模拟子身份，single-instance 与 blueprint 共用 client ID；agent identity 永远 single-tenant、blueprint 可 multitenant
- **复核**：2026-12-28 修订——依据：[Agent identity blueprints in Microsoft Entra Agent ID](https://learn.microsoft.com/entra/agent-id/agent-blueprint)、[Overview of agent identities](https://learn.microsoft.com/en-za/entra/agent-id/agent-identities)

> multi-instance 靠 blueprint principal 模拟子身份拿 token，single-instance 直接用共享的 client ID；模拟能力本身就是安全边界，能用 blueprint 凭据的代码就能以任何子身份行事。

> 2026-12-28 复核补充：instance 模式在官方文档里目前标为预览；agent identity 本身只属一个 tenant，能配成 multitenant 的是 blueprint。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a973ec5e
- 2026-12-28 15:38｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Agent identity bluep…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：判断完全被官方文档支持；细节是文档现在把 instance mode 标为 preview，且说明 agent identity 本身永远 single-tenant（multitenant 的是 blueprint）。｜校验 06f2b8cb
- 2026-12-28 15:38｜/revalidate｜引文改写｜不变｜修订：判断完全被官方文档支持；细节是文档现在把 instance mode 标为 preview，且说明 agent identity 本身永远 single-tenant（multitenant 的是 blueprint）。｜校验 880b8a0d
- 2026-12-28 15:38｜/revalidate｜引文改写｜不变｜修订：判断完全被官方文档支持；细节是文档现在把 instance mode 标为 preview，且说明 agent identity 本身永远 single-tenant（multitenant 的是 blueprint）。｜校验 c008e998
- 2026-12-28 15:38｜/revalidate｜引文改写｜不变｜修正：写回脚本重复运行，去掉重复的证据项与复核补充段｜校验 cfd58590
