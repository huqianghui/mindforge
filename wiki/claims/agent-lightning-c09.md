---
title: "对 VERL 是架构锁定而非简单依赖——Agent RL 是系统问题"
id: agent-lightning-c09
tags:
  - wiki
  - claim
---

### Claim: 对 VERL 是架构锁定而非简单依赖——Agent RL 是系统问题
- **ID**：agent-lightning-c09
- **关于**：[[agent-lightning]]、[[verl]]
- **关于关系**：[[agent-lightning]] `uses` [[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]、[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/microsoft/agent-lightning（v1.0](https://github.com/microsoft/agent-lightning（v1.0)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列08：RL实战]]
- **复核**：2026-11-07 确认——依据：依据：Agent Lightning v1.0 README 'Trainer: Runs verl and vLLM' https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> agent-lightning 的 RL 这一级只有一条内置路径——`algorithm` 槽位里的 [[verl]]。它不是「兼容 VERL」而是「建立在 VERL 类架构假设之上」，隐式依赖四项能力：多步 Agent→trajectory RL、工具调用→async rollout、高吞吐→分布式 rollout worker、RLVR/自动奖励→自定义 reward pipeline。这套「rollout abstraction + reward pipeline + actor/critic/rollout/reward worker + Ray runtime」正是 Triplet 轨迹、reward span、store 控制平面在 RL 级能落地的前提。本质：Agent 时代 RL 是分布式系统问题而非算法问题，VERL 被选中是因它解决「系统级 RL」瓶颈（框架选型详见 [[rl-infra-framework-selection]]）。**补充（系列08 实战暴露）**：这层架构锁定不是抽象的、而是钉在具体版本上的紧耦合——agentlightning 0.3.1 按老路径 import `verl.workers.fsdp_workers`，verl 0.8.0 已删该模块，故 0.3.1 只能配 verl ≤0.7.0。跨库 import 契约会随 VERL 版本演进而破裂，"架构建立在假设之上"的代价是版本窗口很窄（详见 [[verl]] 版本锁定 Claim）。

> 2026-12-23 合并重复 Claim：verl-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 92cbd6cf
- 2026-12-23 12:01｜Claude Code（合并重复）｜引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 39495a91
