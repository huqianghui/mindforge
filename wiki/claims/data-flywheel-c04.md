---
title: "安全阀——评估门控独立于优化目标；两本账分家；先把 reward 做稳再让轮子转快"
id: data-flywheel-c04
tags:
  - wiki
  - claim
---

### Claim: 安全阀——评估门控独立于优化目标；两本账分家；先把 reward 做稳再让轮子转快
- **ID**：data-flywheel-c04
- **关于**：[[data-flywheel]]
- **来源**：[[FinOps系列02：数据飞轮与RSI]]
- **首次出现**：2026-09-25
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 把任务完成花费直接当内圈优化目标会 Goodhart：agent 学到省钱但降质（少验证、缩输出、模糊情况直接宣告完成），生产方看 cost 在降、接收方看错误成本在升，只是暴露有延迟——RLHF 的 reward hacking 是同一问题最著名实例，reward 含主观分风险就跟着进来。三条对策：① 监控与评估不是优化的附属而是内圈的刹车，评估器不能与被优化策略共享目标函数（[[generation-evaluation-separation]]）；② 两本账分家（[[reward-design-three-inputs]]：验收分逐字节不动，优化 reward 单设可拆 judge/约束饱和/加确定性规则）；③ 客户侧 APO 摆动主因是评估噪声而非算法，同一 reward 进 RL/RSI 后噪声仍是第一大不稳定源——扩大评估集、同 prompt 多次采样取均值、拆 judge 降分母噪声，要在加速内圈之前完成。结论：FinOps 的"监控、评估"环节不是成本中心，是内圈可以安全加速的前提。
