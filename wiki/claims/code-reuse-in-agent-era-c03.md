---
title: "四层防线是代码复用的真正解法"
id: code-reuse-in-agent-era-c03
tags:
  - wiki
  - claim
---

### Claim: 四层防线是代码复用的真正解法
- **ID**：code-reuse-in-agent-era-c03
- **关于**：[[code-reuse-in-agent-era]]
- **来源**：[[Vibe-Coding系列07：Coding-Agent时代的代码复用|Vibe Coding系列07]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-24 确认——依据：[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)、[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)（把"写新代码前先查可复用的"嵌进规划流程，印证第三层"流程嵌入复用检查"）；四层整体仍是自己的主张，置信度不升

> **现行结论（2026-11-24 确认）**：思路不变——不指望 agent 自己学会复用，而是用约束让它不得不复用。其中"在流程里嵌入复用检查"这一层已有框架独立做到（gstack 的复用阶梯与方案模板里的"复用了什么"），印证了这一层的有效性；"CLAUDE.md 架构约束最关键"这一排序仍只有自己的实践支撑。
>
> 原记录：不让 agent 自己学会复用，而是用架构约束让它不得不复用。四层：CLAUDE.md 架构约束（最关键）> FEATURE.md 依赖边界 > Superpowers 流程嵌入复用检查 > Plugin 协作。
