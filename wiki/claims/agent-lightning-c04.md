---
title: "store 是训练的控制平面，不只是 trace 存储（0.2~0.3 的 LightningStore 设计）"
id: agent-lightning-c04
tags:
  - wiki
  - claim
---

### Claim: store 是训练的控制平面，不只是 trace 存储（0.2~0.3 的 LightningStore 设计）
- **ID**：agent-lightning-c04
- **关于**：[[agent-lightning]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-11-07
- **置信度**：0.65
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：v1.0 README 架构三件中不再列 Store：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 降级）**：限定为 0.2~0.3 的 LightningStore 设计；v1.0 以 Trainer/Gateway/Controller 重构
>
> 以下为原记录：
> store 自称 "persistent control-plane that coordinates training rollouts"——存队列、attempt、状态机、spans、resources，是 runner（生产者）↔ algorithm（消费者）的中枢。生产选型：负载是「高频小记录读写 + 队列状态机 + 嵌套 JSON spans」，Azure 上用 Cosmos DB for MongoDB API 最省事（协议兼容、0 代码复用现成 mongo 实现）；已有 PostgreSQL 则 pg+JSONB 自己实现接口；MySQL 不推荐（JSON 支持弱）。
