---
title: "OpenSpec Delta 模式只是改变了爆炸时间分布"
id: context-explosion-c04
tags:
  - wiki
  - claim
---

### Claim: OpenSpec Delta 模式只是改变了爆炸时间分布
- **ID**：context-explosion-c04
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-24 确认——依据：[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)（archive 时按需求标题把 ADDED / MODIFIED / REMOVED 确定性地合并进主 spec，MODIFIED 要写完整的更新后文本）；[OpenSpec#2033](https://github.com/Fission-AI/OpenSpec/issues/2033)（维护者在讨论确定性合并难以做好、改由 agent 合并）。证据间接，置信度不升

> **现行结论（2026-11-24 确认）**：仍成立。delta 只记变化，但 MODIFIED 必须写出完整的更新后需求，归档时还要按标题把 delta 合进主 spec——理解和合并都离不开原 spec 的语义上下文。维护者自己也在讨论"确定性合并难以做好，合并应该交给 agent"，等于承认合并这一步需要完整上下文。
>
> 原记录：LLM 并不会真的"只看 delta"，delta 仍需还原语义上下文，从"一次性爆 context"变成"多次局部爆 context"。
