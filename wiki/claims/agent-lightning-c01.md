---
title: "框架是一条 9 模块数据流脊柱 + 控制反转（0.3.1 源码；v1.0 简化为 Trainer / API Gateway / Rollout Controller）"
id: agent-lightning-c01
tags:
  - wiki
  - claim
---

### Claim: 框架是一条 9 模块数据流脊柱 + 控制反转（0.3.1 源码；v1.0 简化为 Trainer / API Gateway / Rollout Controller）
- **ID**：agent-lightning-c01
- **关于**：[[agent-lightning]]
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
- **复核**：2026-11-07 修订——依据：依据：Agent Lightning README（v1.0）架构 https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **修订说明（2026-11-07 修订）**：'9 模块脊柱基于 0.3.1 源码'；v1.0 起架构简化为 Trainer（verl+vLLM）/ API Gateway / Rollout Controller 三件，需补一句版本对照，控制反转思想不变
>
> 以下为原记录：
> litagent → runner → tracer → store → adapter → reward → algorithm 是一条单向数据流，trainer 编排、types 做契约（基于 0.3.1 源码逐模块带 `file:line` 拆解）。控制反转：你定义「什么算好」的静态零件（agent 逻辑 + reward grader + 数据集），框架拥有「把好坏变成可迭代优化循环」的动态机制。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2aa0df04
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 174ee548
