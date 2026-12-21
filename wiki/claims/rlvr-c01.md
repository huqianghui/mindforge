---
title: "RLVR 的前提是\"解题难、判题易\"的不对称——reward 来自程序化验证器，不需要 learned reward model；覆盖面因此等于\"写得出验证器的任务\""
id: rlvr-c01
tags:
  - wiki
  - claim
---

### Claim: RLVR 的前提是"解题难、判题易"的不对称——reward 来自程序化验证器，不需要 learned reward model；覆盖面因此等于"写得出验证器的任务"
- **ID**：rlvr-c01
- **关于**：[[rlvr]]
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]、[[FinOps系列02：数据飞轮与RSI]]、[[Agent-Lightning系列07：强化学习与VERL入门]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-12-18
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）

> 编程、数学、渲染比对、物理仿真都有自动、便宜、准确的判题器，RL 就能把推理时靠多次采样才找到的好答案在训练时找到并写进权重（与 [[rejection-sampling-finetuning]] 的 pass@k→pass@1 是同一数据哲学，区别只在更新机制）。FinOps 02 把同一条线放到业务上：报税有 accept/reject、数据录入能对源单据，这些"too bad to be useful"栏的任务反而 reward 最充足；"客服回复是否得体"没有验证器，只能退回 [[llm-as-a-judge]]，即 RLHF 的推理时版本。工程上的两个限制（覆盖面、真实信号延迟且稀疏需要近端代理）见 [[process-reward-model]]。
