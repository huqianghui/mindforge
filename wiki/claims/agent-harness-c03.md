---
title: "Harness 面向 model，Agent Runtime 面向 infra——runtime 是同心圆外侧的正交承载层"
id: agent-harness-c03
tags:
  - wiki
  - claim
---

### Claim: Harness 面向 model，Agent Runtime 面向 infra——runtime 是同心圆外侧的正交承载层
- **ID**：agent-harness-c03
- **关于**：[[agent-harness]]、[[agent-runtime]]
- **关于关系**：[[agent-harness]] `contrasts` [[agent-runtime]]
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-08-10
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-10｜支持｜[[2026-08-10-周一]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Agentic harness 是包在模型外、决定 Agent"怎么思考和行动"的软件层（loop、system prompt、工具调度、context 管理、permission），优化目标是任务成功率与级联失败率，词源来自 test harness；Agent Runtime 是承载 Agent 进程运行的基础设施层（沙箱生命周期、session 持久化、扩缩容、身份如 Entra Agent ID、多租户隔离），优化目标是 SLA/安全边界/成本，词源来自 language runtime。两个边界测试：① **换模型测试**——换模型需重调的属于 harness，完全不动的属于 runtime；② **谁在焦虑测试**——为"提前收工/上下文爆"焦虑的是 harness 工程师，为"生产安全/崩溃恢复/凭证下发"焦虑的是 runtime 工程师。runtime 不在 Prompt < Context < Harness 同心圆内，而是承载整组同心圆的正交层。补充公式：智能来自 model，可靠性来自 harness，**可运维性来自 runtime**。两者在 agent loop 处有真实重叠：托管 runtime（Foundry Agent Service 等）自带默认 loop，等于把最薄一层 harness 也托管了。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 95d18722
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 agent-harness `contrasts` agent-runtime…→agent-harness `contrasts` agent-runtime｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 49452888
