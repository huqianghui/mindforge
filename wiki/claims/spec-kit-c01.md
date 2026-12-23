---
title: "十命令四阶段——SDD 方法论被编译成命令序列"
id: spec-kit-c01
tags:
  - wiki
  - claim
---

### Claim: 十命令四阶段——SDD 方法论被编译成命令序列
- **ID**：spec-kit-c01
- **关于**：[[spec-kit]]、[[spec-driven-development]]
- **关于关系**：[[spec-kit]] `implements` [[spec-driven-development]]
- **来源**：[[Spec-Kit系列01：整体认识]]
- **首次出现**：2026-07-20
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/github/spec-kit](https://github.com/github/spec-kit)｜官方仓库
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列01：整体认识]]
- **复核**：2026-11-07 修订——依据：Spec Kit 官方 README https://github.com/github/spec-kit

> **修订说明（2026-11-07 修订）**：命令已改为 /speckit-* 形式的 agent skills（constitution、specify、plan、tasks、implement、converge，clarify/checklist/analyze 为附加质量门）。「十命令四阶段」核心成立，正文加「现以 skills 形式提供」，并确认 converge 在列
>
> 以下为原记录：
> 十命令分四阶段：Governance（constitution）、Design（specify/clarify/plan）、Verification（analyze/checklist）、Execution（tasks/implement/converge/taskstoissues）。每个命令是一个带模板约束的 prompt，SDD 方法论以命令序列形式固化，用户无需记住方法论本身。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b853a95a
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 726992f7
