---
title: "纯 skill 意味着约束力从 L1 降到 L2/L3——硬门禁场景仍需 hook 兜底"
id: skill-runtime-c07
tags:
  - wiki
  - claim
---

### Claim: 纯 skill 意味着约束力从 L1 降到 L2/L3——硬门禁场景仍需 hook 兜底
- **ID**：skill-runtime-c07
- **关于**：[[skill-runtime]]
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-08-30
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Skill 化收敛的风险面：skill 是提示词说服（L2/L3），代码机制是强制执行（L1）。对确实需要硬门禁的场景（合规审计、不可逆操作），仍需宿主 hook 或外部流程兜底，不能全押说服。与记忆提权协议的三级约束强度（L1 Hook / L2 CLAUDE.md / L3 Memory）是同一个道理：**约束力要匹配需求强度，行为规则的载体决定它的强制力上限**。Superpowers 6.3.0 保留的唯一 SessionStart hook 承担全部"代码性"，正是最小可行 L1 注入点的实例。
