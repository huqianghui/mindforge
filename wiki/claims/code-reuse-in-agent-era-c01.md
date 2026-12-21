---
title: "Coding Agent 有结构性代码复用缺陷"
id: code-reuse-in-agent-era-c01
tags:
  - wiki
  - claim
---

### Claim: Coding Agent 有结构性代码复用缺陷
- **ID**：code-reuse-in-agent-era-c01
- **关于**：[[code-reuse-in-agent-era]]
- **来源**：[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[obra/superpowers#2587](https://github.com/obra/superpowers/issues/2587)（按任务逐块定型类型模型，结构问题到整体评审才暴露）；[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)、[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)（专门加"复用阶梯"，说明问题被普遍承认）。证据间接，置信度不升

> **现行结论（2026-11-24 确认）**：仍成立，且有了社区一手样本：Superpowers 用户报告连续两个计划里类型模型被一个任务一个任务地定下来，结构性问题要到整个分支评审时才暴露，修复耗时超过任务本身——agent 看到的是当前任务的上下文，不是整体蓝图。gstack 在规划类 skill 里专门加"复用阶梯"，也从侧面说明这是公认的问题。
>
> 原记录：每次会话倾向于从头实现功能而非复用已有代码，因为 agent 缺乏项目全局视角——它看到的是当前会话上下文，不是架构蓝图。
