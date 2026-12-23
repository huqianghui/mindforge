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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列02：框架全景]]
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning v1.0 README 以 API Gateway 取代 adapter 叙述：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **修订说明（2026-11-07 降级）**：限定为 0.x 版本的 adapter 接缝
>
> 以下为原记录：
> 同一份 trace，APO 走 `TraceToMessages`（看对话），RL/SFT 走 `TraceToTriplet`（取训练样本）。algorithm 是「消费者」，只通过 store 与 runner（生产者）解耦通信——换优化方法 = 换 algorithm 出口槽位，rollout / reward / store 一行不改。这是 method-agnostic 从"口号"变成"接缝"的具体位置。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cb13e9ca
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 1a30dcff
