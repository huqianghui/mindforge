---
title: "Superpowers 的核心错位是“用文本分解解决计算分解问题”——大功能里真正撑爆的是主协调会话的上下文"
id: context-explosion-c03
tags:
  - wiki
  - claim
---

### Claim: Superpowers 的核心错位是“用文本分解解决计算分解问题”——大功能里真正撑爆的是主协调会话的上下文
- **ID**：context-explosion-c03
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
  - 第三方文章｜2026-11-24｜支持｜[obra/superpowers#2612](https://github.com/obra/superpowers/issues/2612)
  - 第三方文章｜2026-11-24｜支持｜[obra/superpowers#512](https://github.com/obra/superpowers/issues/512)
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **复核**：2026-11-24 修订——依据：[obra/superpowers#2612](https://github.com/obra/superpowers/issues/2612)（15 个任务移植约 2000 行脚本，主协调会话上下文涨到 83 万 token、撞了 5 次会话上限）；[obra/superpowers#512](https://github.com/obra/superpowers/issues/512)（计划文件被反复整份重读的开销）

> **原论断**：Superpowers 的核心错位是"用文本分解解决计算分解问题"——大功能里不只 subagent，主协调会话的上下文也会爆
>
> **修订说明（2026-11-24 修订）**：核心判断成立，但爆的位置要说准：subagent 每个任务一份新上下文，真正撑爆的是主协调会话——用户报告一个 15 个任务的移植（约 2000 行脚本），写计划时把已读过的源文件又读一遍、计划写成近 9 万字符并改了 37 次，执行时 15 个任务加评审变成 39 个 subagent，协调会话上下文涨到 83 万 token、撞了 5 次会话上限。另一个 issue 也指出计划文件本身被反复整份重读。文本分解只是把工作分给了 subagent，协调与评审的上下文仍在一个地方累积。
>
> 原记录：subagent 的 context 在单个大功能时也会爆炸。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f859d20e
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Superpowers 的核心错位是"用文本分解解决计算分解问题"——大功能里…→Superpowers 的核心错位是“用文本分解解决计算分解问题”——大功能里…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 6ca4d4cf
