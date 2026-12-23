---
title: "创建即建专属 blueprint——文档已跟上实测"
id: entra-agent-id-c06
tags:
  - wiki
  - claim
---

### Claim: 创建即建专属 blueprint——文档已跟上实测
- **ID**：entra-agent-id-c06
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]（2026-08-04 Sweden Central 真实项目实测）
- **首次出现**：2026-08-04
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-08-04｜支持｜[[Entra-Agent-ID的双层身份模型]]｜n=2（portal 里 New agent 建两个未发布 agent，Entra 中各出现一个专属 blueprint）
  - 官方文档｜2026-11-24｜支持｜[Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/concepts/agent-identity)
- **复核**：2026-11-24 修订——依据：[Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/agents/concepts/agent-identity) 已改为"创建 agent 即建专属 blueprint 与默认实例身份"，与 2026-08-04 的实测一致，"实测偏差"不再成立（11-22 loop-revalidate 取证，用户裁决写回）；置信度按修订规则不升

> **修订说明（2026-11-24 修订）**：官方文档已经跟上实测——当前对象模型下创建 agent 即建专属 blueprint 与身份，实测看到的"1 共享 + N 专属"是旧共享身份与新模型并存的结果。原记录里"文档滞后，还是只为治理可见性提前注册"的两种解释，前者已被文档印证；运行时工具调用用的是哪个身份（看令牌的 sub）仍未复验。
>
> 原记录：在 portal 点 New agent 创建两个未发布 agent，Entra 中出现两个以 agent 命名的专属 blueprint（`{project}-{agent}-{hash}-AgentIdentityBlueprint`），同时项目共享对存在——实际为"1 共享 + N 专属"，专属对在**创建时**即落，与文档"publish 才建"冲突。两种解释待验证：文档滞后（创建即注册），或提前注册仅为治理可见性、运行时仍走共享身份（需看工具调用 token 的 sub 判定）。单租户单次观察，置信度受限。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 51a36314
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 1bee7ab5
