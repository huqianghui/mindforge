---
title: "method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）"
id: agent-lightning-c02
tags:
  - wiki
  - claim
---

### Claim: method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）
- **ID**：agent-lightning-c02
- **关于**：[[agent-lightning]]、[[method-agnostic]]
- **关于关系**：[[agent-lightning]] `implements` [[method-agnostic]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列02：框架全景]]
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning v1.0 README 以 API Gateway 把交互转成训练数据，未再强调 adapter 接缝：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **修订说明（2026-11-07 降级）**：限定为 0.x 架构的描述并注明 v1.0 由 Gateway 承担
>
> 以下为原记录：
> 同一份 trace，APO 走 `TraceToMessages`（看对话），RL/SFT 走 `TraceToTriplet`（取训练样本）。algorithm 是「消费者」，只通过 store 与 runner（生产者）解耦通信——换优化方法 = 换 algorithm 出口槽位，rollout / reward / store 一行不改。这是 method-agnostic 的兑现处，也是它区别于纯 prompt 工具（DSPy）的差异化价值。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 85b53e60
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 05ba01c2
- 2026-12-25 14:23｜/edge-claims｜关于 agent-lightning→agent-lightning、method-agnostic；关于关系 （无）→agent-lightning `implements` method-agn…｜不变｜边 Claim 归位：method-agnostic 的接缝是 adapter（2026-12-25 第三轮，用户确认准则）｜校验 d1725d57
