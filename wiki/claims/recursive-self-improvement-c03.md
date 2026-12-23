---
title: "APO、SkillOpt、RRSI 主体大多落在 L3——改进机制由人设计，方法名带 self-improvement 不能代替\"运行时是否持久修改了改进机制\"的检查"
id: recursive-self-improvement-c03
tags:
  - wiki
  - claim
---

### Claim: APO、SkillOpt、RRSI 主体大多落在 L3——改进机制由人设计，方法名带 self-improvement 不能代替"运行时是否持久修改了改进机制"的检查
- **ID**：recursive-self-improvement-c03
- **关于**：[[recursive-self-improvement]]、[[automatic-prompt-optimization]]、[[skillopt]]
- **关于关系**：[[recursive-self-improvement]] `uses` [[automatic-prompt-optimization]]；[[recursive-self-improvement]] `uses` [[skillopt]]
- **来源**：[[RSI系列00：递归自我改进总览]]
- **首次出现**：2026-10-21
- **最近更新**：2026-10-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-21｜支持｜[[RSI系列00：递归自我改进总览]]

> 三者都在冻结模型之外做文本 / harness 空间优化：APO 优化 prompt（textual gradient + beam search + bandit）；SkillOpt 优化 skill 文档（有预算的增删改 + 验证门控，被否决编辑作负面证据）；Google RRSI 优化更广的 harness（prompt、控制流、工具、记忆、上下文管理），同时约束候选的提出与选择。它们的反思提示词、编辑规则、接受门控都由人设计，按阿里分级属 L3，适合用来学"如何建立可靠的改进循环"。作者判断，置信度留中。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 437bfa3d
