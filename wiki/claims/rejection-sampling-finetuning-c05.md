---
title: "自蒸馏 vs 强→弱蒸馏——区别只在 runner 配哪个模型跑 rollout"
id: rejection-sampling-finetuning-c05
tags:
  - wiki
  - claim
---

### Claim: 自蒸馏 vs 强→弱蒸馏——区别只在 runner 配哪个模型跑 rollout
- **ID**：rejection-sampling-finetuning-c05
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[Agent-Lightning系列05：SFT路线剖析]]
- **首次出现**：2026-06-26
- **最近更新**：2026-06-26
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-26｜支持｜[[Agent-Lightning系列05：SFT路线剖析]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：自蒸馏 强弱蒸馏

> 因为 runner 的 rollout 模型与算法侧的训练目标模型解耦（生产者/消费者分离），同一套框架支持两种形态：**rollout 模型 == 被训模型** → 自我提升、自举 = STaR/RAFT/ReST（自蒸馏，扩充"已会题"的稳定性）；**更强模型跑 rollout、训更弱模型** → 强→弱知识转移 = 拒绝采样蒸馏（扩覆盖率，能教会学生本来不会的题）。弱模型的死穴是有些难题采样 N 次全错（0 条正确轨迹） → 自蒸馏一无所获；换强模型去跑能产出这些难题的正确轨迹，target 在此验证强模型轨迹确实对（避免把老师的错误也蒸馏进去）。reward 来源两条路：有 ground-truth → 精确匹配 grader（客观零噪声，首选）；没有 → 强模型当 LLM-as-judge（主观有噪声，要防 reward hacking）。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ff17bca1
