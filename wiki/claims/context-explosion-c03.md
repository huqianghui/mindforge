---
title: "Superpowers 的核心错位是\"用文本分解解决计算分解问题\"——大功能里不只 subagent，主协调会话的上下文也会爆"
id: context-explosion-c03
tags:
  - wiki
  - claim
---

### Claim: Superpowers 的核心错位是"用文本分解解决计算分解问题"——大功能里不只 subagent，主协调会话的上下文也会爆
- **ID**：context-explosion-c03
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-24 修订——依据：[obra/superpowers#2612](https://github.com/obra/superpowers/issues/2612)（15 个任务移植约 2000 行脚本，主协调会话上下文涨到 83 万 token、撞了 5 次会话上限）；[obra/superpowers#512](https://github.com/obra/superpowers/issues/512)（计划文件被反复整份重读的开销）

> **现行结论（2026-11-24 修订）**：核心判断成立，但爆的位置要说准：subagent 每个任务一份新上下文，真正撑爆的是主协调会话——用户报告一个 15 个任务的移植（约 2000 行脚本），写计划时把已读过的源文件又读一遍、计划写成近 9 万字符并改了 37 次，执行时 15 个任务加评审变成 39 个 subagent，协调会话上下文涨到 83 万 token、撞了 5 次会话上限。另一个 issue 也指出计划文件本身被反复整份重读。文本分解只是把工作分给了 subagent，协调与评审的上下文仍在一个地方累积。
>
> 原记录：subagent 的 context 在单个大功能时也会爆炸。
