---
title: "同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联"
id: workload-identity-c01
tags:
  - wiki
  - claim
---

### Claim: 同一个 agent 在网络层和资源层被两套身份识别——网络层的策略写在 SPIFFE 工作负载身份上，目的地授权看 Entra Agent ID 签的 token；Agent Grid 预览期两者没有关联
- **ID**：workload-identity-c01
- **关于**：[[workload-identity]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]
- **首次出现**：2026-11-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列08：Agent-Grid的网络层管控]]
  - 官方文档｜2026-12-28｜支持｜[What is Azure Agent Grid? (limited preview)](https://learn.microsoft.com/en-us/azure/agent-grid/overview)｜"Agent Grid workload identities aren't connected to Microsoft Entra Agent ID in this preview."
- **复核**：2026-12-28 确认——依据：[What is Azure Agent Grid? (limited preview)](https://learn.microsoft.com/en-us/azure/agent-grid/overview)

> Agent Grid 签发的是它自己信任域下的 SPIFFE 身份。两套身份不关联，意味着网络层的放行与资源层的授权要分别配置和审计，上线前要先想清楚两者怎么对应。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c0430a78
- 2026-12-28 15:38｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[What is Azure Agent …；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方 Agent Grid 文档仍明确写"预览期不与 Entra Agent ID 关联"，且身份是 SPIFFE SVID、策略针对工作负载身份。｜校验 f0df8633
