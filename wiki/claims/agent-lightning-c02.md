---
title: "method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）"
id: agent-lightning-c02
tags:
  - wiki
  - claim
---

### Claim: method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）
- **ID**：agent-lightning-c02
- **关于**：[[agent-lightning]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning v1.0 README 以 API Gateway 把交互转成训练数据，未再强调 adapter 接缝：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 降级）**：限定为 0.x 架构的描述并注明 v1.0 由 Gateway 承担
>
> 以下为原记录：
> 同一份 trace，APO 走 `TraceToMessages`（看对话），RL/SFT 走 `TraceToTriplet`（取训练样本）。algorithm 是「消费者」，只通过 store 与 runner（生产者）解耦通信——换优化方法 = 换 algorithm 出口槽位，rollout / reward / store 一行不改。这是 method-agnostic 的兑现处，也是它区别于纯 prompt 工具（DSPy）的差异化价值。
