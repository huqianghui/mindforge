---
title: "store 居中解耦——算法与执行靠 5 个 store 动作做生产者消费者"
id: agent-lightning-c07
tags:
  - wiki
  - claim
---

### Claim: store 居中解耦——算法与执行靠 5 个 store 动作做生产者消费者
- **ID**：agent-lightning-c07
- **关于**：[[agent-lightning]]
- **来源**：[[Agent-Lightning系列03：自定义算法与Trainer集成]]
- **首次出现**：2026-06-26
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[Write the First Algorithm（latest）](https://microsoft.github.io/agent-lightning/latest/how-to/write-first-algorithm)
  - 推断｜2026-06-26｜支持｜[[Agent-Lightning系列03：自定义算法与Trainer集成]]
- **复核**：2026-11-22 确认——依据：[Write the First Algorithm（latest）](https://microsoft.github.io/agent-lightning/latest/how-to/write-first-algorithm)：Algorithm 调 enqueue_rollout / update_resources 并查询 spans，Runner dequeue_rollout 回写，二者只经 Store 通信可跨进程跨机器

> 自定义算法不依赖内置 `APO`/`VERL` 类，自己写优化循环，核心接入契约就是一组 store 动作（`enqueue_rollout` 等 5 个）。algorithm 进程（消费者）与 runner 进程（生产者）通过 store 解耦，可分进程跑也可用 Trainer 自带内存 store 一键运行。这印证了 §2.4「store 是控制平面」——它不是被动存储，而是 runner↔algorithm 之间的协调中枢，是 method-agnostic 能成立的物理基础。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 18c33408
