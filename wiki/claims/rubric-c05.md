---
title: "Rubric 进训练循环带来 reward hacking 新形态——四类防御只提高 hack 难度，不消除（Goodhart）"
id: rubric-c05
tags:
  - wiki
  - claim
---

### Claim: Rubric 进训练循环带来 reward hacking 新形态——四类防御只提高 hack 难度，不消除（Goodhart）
- **ID**：rubric-c05
- **关于**：[[rubric]]
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-03｜支持｜[[从Evaluator到Reward-Function]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：reward hacking Goodhart

> Rubric 一旦成为 reward，policy 会学会"迎合 rubric 措辞"而非真正提升质量（关键词堆砌、格式表演、锚点边缘试探）。四类防御：① judge ≠ policy（[[generation-evaluation-separation]]，避免 self-preference 被 RL 放大）；② 确定性锚点掺入（可验证信号打底）；③ rubric 动态演化（定期改写防过拟合）；④ 盲选校准 + 锁版（与人工一致率 ≥85% 才上线，训练期锁定版本）。Goodhart's Law 决定这些手段只抬高 hack 成本，不能根除。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 89bdb1c7
