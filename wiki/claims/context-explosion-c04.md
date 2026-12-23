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
- **最近核实**：2026-11-24
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜旁证｜[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)｜官方仓库只说明机制，不支撑判断
  - 第三方文章｜2026-11-24｜支持｜[OpenSpec#2033](https://github.com/Fission-AI/OpenSpec/issues/2033)
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **复核**：2026-11-24 确认——依据：[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)（archive 时按需求标题把 ADDED / MODIFIED / REMOVED 确定性地合并进主 spec，MODIFIED 要写完整的更新后文本）；[OpenSpec#2033](https://github.com/Fission-AI/OpenSpec/issues/2033)（维护者在讨论确定性合并难以做好、改由 agent 合并）。证据间接，置信度不升

> **修订说明（2026-11-24 确认）**：仍成立。delta 只记变化，但 MODIFIED 必须写出完整的更新后需求，归档时还要按标题把 delta 合进主 spec——理解和合并都离不开原 spec 的语义上下文。维护者自己也在讨论"确定性合并难以做好，合并应该交给 agent"，等于承认合并这一步需要完整上下文。
>
> 原记录：LLM 并不会真的"只看 delta"，delta 仍需还原语义上下文，从"一次性爆 context"变成"多次局部爆 context"。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/旁证、第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8ddf1f1b
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 2aaf92c5
