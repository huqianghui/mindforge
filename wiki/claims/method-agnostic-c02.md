---
title: "接缝是 adapter——同一份 trace，不同算法用不同消费方式（0.x 版本）"
id: method-agnostic-c02
tags:
  - wiki
  - claim
---

### Claim: 接缝是 adapter——同一份 trace，不同算法用不同消费方式（0.x 版本）
- **ID**：method-agnostic-c02
- **关于**：[[method-agnostic]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning v1.0 README 以 API Gateway 取代 adapter 叙述：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 降级）**：限定为 0.x 版本的 adapter 接缝
>
> 以下为原记录：
> 同一份 trace，APO 走 `TraceToMessages`（看对话），RL/SFT 走 `TraceToTriplet`（取训练样本）。algorithm 是「消费者」，只通过 store 与 runner（生产者）解耦通信——换优化方法 = 换 algorithm 出口槽位，rollout / reward / store 一行不改。这是 method-agnostic 从"口号"变成"接缝"的具体位置。
