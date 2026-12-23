---
title: "gstack 已在规划流程里内置复用检查——写新代码前先走\"复用阶梯\"，方案模板必须列出复用了哪些现有代码与模式"
id: code-reuse-in-agent-era-c04
tags:
  - wiki
  - claim
---

### Claim: gstack 已在规划流程里内置复用检查——写新代码前先走"复用阶梯"，方案模板必须列出复用了哪些现有代码与模式
- **ID**：code-reuse-in-agent-era-c04
- **关于**：[[code-reuse-in-agent-era]]
- **来源**：[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)、[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)
- **首次出现**：2026-11-24
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[gstack office-hours skill](https://github.com/garrytan/gstack/blob/main/office-hours/SKILL.md)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[plan-ceo-review skill](https://github.com/garrytan/gstack/blob/main/plan-ceo-review/SKILL.md)｜官方仓库
- **取代**：[[code-reuse-in-agent-era-c02]] — gstack 已在规划流程里内置复用检查，原"缺复用检查"的判断退役

> gstack 的多个 skill（office-hours、plan-ceo-review、design-review）共用一段规矩："不熟悉的东西先搜再建"，按"久经考验的 → 新而流行的 → 第一性原理"三层取舍，并且写新代码前沿着复用阶梯往下走、停在第一个成立的台阶；方案对比模板里每个方案都要写"Reuses：利用了哪些现有代码或模式"，范围统计也要把复用的代码算进去。这是把"复用检查"做成流程步骤，而不是靠 agent 自觉，与本页"四层防线"里的第三层同一思路。另外它的 `/learn` 把跨会话学到的项目模式、坑和偏好沉淀下来，属于知识复用。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6ff09f53
