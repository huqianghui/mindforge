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
- **最近核实**：2026-11-24
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-24｜支持｜[obra/superpowers#2587](https://github.com/obra/superpowers/issues/2587)
  - 官方文档｜2026-11-24｜旁证｜[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)｜只说明机制，不支撑判断
  - 官方文档｜2026-11-24｜旁证｜[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)｜只说明机制，不支撑判断
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **复核**：2026-11-24 确认——依据：[obra/superpowers#2587](https://github.com/obra/superpowers/issues/2587)（按任务逐块定型类型模型，结构问题到整体评审才暴露）；[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)、[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)（专门加"复用阶梯"，说明问题被普遍承认）。证据间接，置信度不升

> **修订说明（2026-11-24 确认）**：仍成立，且有了社区一手样本：Superpowers 用户报告连续两个计划里类型模型被一个任务一个任务地定下来，结构性问题要到整个分支评审时才暴露，修复耗时超过任务本身——agent 看到的是当前任务的上下文，不是整体蓝图。gstack 在规划类 skill 里专门加"复用阶梯"，也从侧面说明这是公认的问题。
>
> 原记录：每次会话倾向于从头实现功能而非复用已有代码，因为 agent 缺乏项目全局视角——它看到的是当前会话上下文，不是架构蓝图。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、官方文档/旁证、官方文档/旁证、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e2de5a66
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 9d15f1fa
