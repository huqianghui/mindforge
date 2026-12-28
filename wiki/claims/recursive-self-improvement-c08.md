---
title: "RSI = Recursive Self-Improvement（用改进后的能力再改进自己），不是 recurrent 也不指\"递归超级智能\"；它是数据飞轮去掉人之后的样子，进内圈的判据是\"写得出验证器\""
id: recursive-self-improvement-c08
tags:
  - wiki
  - claim
---

### Claim: RSI = Recursive Self-Improvement（用改进后的能力再改进自己），不是 recurrent 也不指"递归超级智能"；它是数据飞轮去掉人之后的样子，进内圈的判据是"写得出验证器"
- **ID**：recursive-self-improvement-c08
- **关于**：[[recursive-self-improvement]]、[[data-flywheel]]
- **关于关系**：[[data-flywheel]] `contrasts` [[recursive-self-improvement]]
- **来源**：[[FinOps系列02：数据飞轮与RSI]]
- **首次出现**：2026-09-25
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-25｜支持｜[[FinOps系列02：数据飞轮与RSI]]
- **支持**：[[data-flywheel-c01]] — 同一组三维对照：人在不在环里、积累的是什么、时间常数

> 术语澄清："recursively self-improving superintelligence"是 intelligence explosion 讨论里的说法，其中 RSI 仍指过程非结果；工程含义以 Dream-RSI 为参照（探索 → 历史变 replay simulator → dreaming 选更好探索策略）。与 [[data-flywheel]] 的三维对照：人在不在环里（飞轮默认在，RSI 目标不在——agent 用自身轨迹当 replay simulator）、积累的是什么（飞轮积累数据与资本，RSI 积累能力本身：skill / 搜索策略 / prompt 配方，[[skillopt]] `best_skill.md` 即其形态，所以 RSI 比飞轮"轻"）、时间常数（季度 vs 小时/天，差两三个量级故可嵌套）。RSI 在 replay 中比较策略优劣几乎只能建立在 RLVR 式可验证信号上——主观分（LLM judge）在离线回放里无法重新获得——所以"哪些任务能进内圈"= "哪些任务写得出验证器"，反直觉地恰是 Too bad to be useful 那一栏（[[cost-per-task]]）。安全阀：cost per task 直接当 RSI 目标会 Goodhart，评估门控须独立于优化目标。待深入：L2→RSI 是否有类似 30~50/100+ 条的数据阈值或取决于 replay coverage；人退出环的顺序（标注/评估/决策哪个先退）与本页既有 Claims 需对照。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cf67f753
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 recursive-self-improvement `contrasts` …→data-flywheel `contrasts` recursive-sel…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 ffd223ec
