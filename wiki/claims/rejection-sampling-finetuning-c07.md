---
title: "demo 把 RAFT 退化成 K=1 greedy 二值 reward 非累积版，丢了\"K 大→收敛快\"红利"
id: rejection-sampling-finetuning-c07
tags:
  - wiki
  - claim
---

### Claim: demo 把 RAFT 退化成 K=1 greedy 二值 reward 非累积版，丢了"K 大→收敛快"红利
- **ID**：rejection-sampling-finetuning-c07
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[2026-06-28-RAFT拒绝采样微调]]
- **首次出现**：2026-06-28
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 确认——依据：[RAFT（arXiv 2304.06767v4 全文）](https://arxiv.org/abs/2304.06767)：K=16 与 K=32 约 10~12 轮收敛、K=8 约 15~18 轮；agent-lightning 0.3.1 demo（[`archive/agl` 分支 examples/unsloth](https://github.com/microsoft/agent-lightning/tree/archive/agl/examples/unsloth)）：每条数据只 `enqueue_rollout` 一次、`temperature` 默认 0.0、`compute_reward` 返回 1.0 / 0.0、`all_triplets` 每轮新建。该示例已在 2026-08-12 随 v1.0 前的 legacy 清理从 main 移除

> 论文用 K∈{8,16,32} + 温度 λ=1.0，K 大收敛快（K=16/32 约 10~12 轮，K=8 约 15~18 轮）。但 agent-lightning demo 把 RAFT 退化成最朴素版本：① **K=1 + temperature=0（greedy）**——每题只采一次，退化成 pass@1，没有 RAFT 赖以工作的采样多样性；② **二值 reward**——`compute_reward` 返回 0/1，sort 几乎没用（留下全是 1.0），更像 STaR 而非用 reward model 的 RAFT；③ **非累积**——每轮空列表重建，不像论文可累积扩充数据集。这解释了实测的"慢爬"：退化成 K=1 greedy 只能一阶一阶收割"贪心路径刚翻对"的题。要复现论文曲线就得把 K 拧上去（temp 0.7~1.0 + 每题采 K 次）——采样数才是数据增长主杠杆。`K` 来自重复采样次数不是温度，温度只负责让这 K 次分叉。
