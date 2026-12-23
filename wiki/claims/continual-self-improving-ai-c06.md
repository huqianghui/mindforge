---
title: "skill 应「用完即消失」——Agent 应「成为技能」而非「依赖技能」"
id: continual-self-improving-ai-c06
tags:
  - wiki
  - claim
---

### Claim: skill 应「用完即消失」——Agent 应「成为技能」而非「依赖技能」
- **ID**：continual-self-improving-ai-c06
- **关于**：[[continual-self-improving-ai]]、[[skill-pattern]]
- **来源**：[[2026-07-07-LifeSkill]]
- **首次出现**：2026-07-07
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-12-13｜支持｜[Learning While Acting: LifeSkill（arXiv 2606.04815v2 全文）](https://arxiv.org/abs/2606.04815)｜论文原文；阅读笔记见来源
  - 推断｜2026-07-07｜支持｜[[2026-07-07-LifeSkill]]
- **复核**：2026-12-13 确认——依据：[Learning While Acting: LifeSkill（arXiv 2606.04815v2 全文）](https://arxiv.org/abs/2606.04815) §3.4：OSI “updates online using successful skill-conditioned trajectories after removing the explicit skill scaffold from the input, so that useful behaviors are absorbed into the model parameters”，目的是避免经验检索带来的 context 膨胀。“不可移植、灾难性遗忘”等代价是本条的推断，论文未作实验

> LifeSkill 对 skill 生命周期的判断比它的算法更有启发：主流 skill-library/skill-injection 默认 skill 是持久外部资产（抽出→存库→检索注入 context，agent 一直依赖它）；LifeSkill 反过来主张 **skill 不该一直存在于 prompt 中，而应最终消失**。机制是 OSI（Online Skill Internalization）：用一条有效 skill 成功完成任务后，**把 skill 从输入里移除**，再用这条"已去掉提示"的成功轨迹训练 policy——skill 描述的本领被内化成模型自己的能力。类比人学开车：初学默念"离合、油门、看后视镜"（skill 在 prompt 里），熟练后消融进肌肉记忆（内化进权重）。这是它和整簇"不改参数"方法的分水岭：那三篇优化"如何更好地用外部拐杖"，LifeSkill 优化"如何把拐杖变成腿"。代价：不可移植、不可外科删除、有灾难性遗忘风险。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0785d7fe
