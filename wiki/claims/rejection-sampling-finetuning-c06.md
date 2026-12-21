---
title: "RAFT = RL 的数据哲学 + SFT 的更新机制，reward 只\"检票\"不进梯度"
id: rejection-sampling-finetuning-c06
tags:
  - wiki
  - claim
---

### Claim: RAFT = RL 的数据哲学 + SFT 的更新机制，reward 只"检票"不进梯度
- **ID**：rejection-sampling-finetuning-c06
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[2026-06-28-RAFT拒绝采样微调]]
- **首次出现**：2026-06-28
- **最近更新**：2026-07-06
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：RAFT 拒绝采样微调

> RAFT（Reward rAnked FineTuning, 2023, LMFlow 团队）是个对齐框架，目标和 RLHF 的 PPO 一样（让输出对齐某 reward），但用 SFT 方式实现而非策略梯度。三步迭代：Sample（从当前模型采一批） → Rank/Filter（用 reward 过滤出高分子集） → Fine-tune（在子集上 SFT） → 重复直到收敛。相对 PPO 的卖点：更稳更鲁棒（无训练不稳定、不需要 value model/critic）、超参少好调（几乎只有 K 和温度 λ）、数据生成与模型更新解耦（可并行缓存分布式）。本质分界：reward 在 RAFT 里只做**接受/拒绝的过滤阈值**，选完即弃、无信用分配、纯 CE loss 无 reward 项、不用负样本；PPO 里 reward 是嵌进梯度的学习信号（算 advantage 逐 token 缩放梯度、用负样本）。补一档连成光谱：**RAFT（硬 0/1 选择） → RWR（reward 当软权重） → PPO（reward 经 advantage 进每步梯度）**，越往右 reward 越走进梯度核心。STaR（2022）是它的推理域前身——二值 reward + 带 rationalization 兜底（失败题给答案当 hint 反向造 rationale）。
