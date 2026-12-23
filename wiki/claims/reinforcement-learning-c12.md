---
title: "RLHF 与 RLVR 的区别恰是 AI\"好用/不好用\"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标"
id: reinforcement-learning-c12
tags:
  - wiki
  - claim
---

### Claim: RLHF 与 RLVR 的区别恰是 AI"好用/不好用"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标
- **ID**：reinforcement-learning-c12
- **关于**：[[reinforcement-learning]]、[[cost-per-task]]、[[rlvr]]
- **关于关系**：[[rlvr]] `is-a` [[reinforcement-learning]]
- **来源**：[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]
  - 推断｜2026-09-26｜支持｜[[TypeSafe-Jev：可校准的决策原语]]

> 对照：reward 来源（人对回复的主观偏好训成 learned reward model vs 程序化验证器直接给 correct/incorrect）、性质（连续主观可被 reward hacking vs 二值客观难投机但覆盖有限）、训练出的能力（让人满意即"辅助" vs 得到正确答案即"完成任务"）、对应栏（左栏人当场看一眼点个赞即验收 vs 右栏有 ground truth）、产品阶段（Copilot/Cowork 人在环给偏好 vs 迈向 Super App 前提）。TypeSafe 创始人（RLHF 早期核心研究者之一）演讲总结四句：we optimized for assistance / don't have AI make decisions with stakes / other paths than RLHF / Automation is coming soon™——第一句是原因（左栏不是 LLM 碰巧擅长而是训练目标直接投影），第二句是训练目标的边界而非智能的边界（stakes 可量化为错误成本 × 失败率），第三句指向 RLVR（[[cost-per-task]] 公式第二项人工验证由此可压到接近零），第四句的 ™ 是自嘲（自动化是逐任务跨阈值的过程不是时间点）。RLVR 两个工程限制：覆盖面（写不出验证器的任务只能退回 LLM judge）与延迟稀疏（需 [[process-reward-model]] / 规则校验 / 抽样复核作近端代理）。第三条路 RLCD（Reinforcement Learning for Calibrated Decisions）：问"这个决策上概率分布应是什么"，reward 来自参考概率分布（当前为前沿模型共识），优化出校准过的不确定性——比 RLVR 覆盖宽、正确性保证弱（见 [[confidence-calibration]]）。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9424c76c
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 rlvr `part-of` reinforcement-learning→rlvr `is-a` reinforcement-learning｜不变｜关系类型按用户裁决改写：rlvr part-of reinforcement-learning｜校验 a96a09cf
