---
title: "rubric 时代的 reward hacking 防御与分离原则同构——训练循环域实例"
id: generation-evaluation-separation-c05
tags:
  - wiki
  - claim
---

### Claim: rubric 时代的 reward hacking 防御与分离原则同构——训练循环域实例
- **ID**：generation-evaluation-separation-c05
- **关于**：[[generation-evaluation-separation]]、[[rubric]]
- **关于关系**：[[rubric]] `uses` [[generation-evaluation-separation]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Rubric 进入 RL 训练循环后，reward hacking 的第一道防线就是 judge ≠ policy 分离——同一模型既当 policy 又当 judge，self-preference 偏差会被 RL 反复放大成系统性作弊。配套防御（确定性锚点掺入、rubric 动态演化、盲选校准 ≥85% + 锁版）都是评估侧独立性的加固手段。这把分离原则从 Coding/文本/规格验证域进一步扩展到训练循环域：评估者独立不只是质量问题，是训练信号可信性的前提（Goodhart's Law 下防御只提高 hack 难度）。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3146641c
- 2026-12-25 14:23｜/edge-claims｜关于 generation-evaluation-separation→generation-evaluation-separation、rubric；关于关系 （无）→rubric `uses` generation-evaluation-sep…｜不变｜边 Claim 归位：rubric 时代的 reward hacking 防御与分离原则同构（2026-12-25 第三轮，用户确认准则）｜校验 b0ba6a9a
