---
title: "核心哲学是训练与采样彻底解耦、用 Data Buffer 连成数据流闭环"
id: slime-rl-framework-c01
tags:
  - wiki
  - claim
---

### Claim: 核心哲学是训练与采样彻底解耦、用 Data Buffer 连成数据流闭环
- **ID**：slime-rl-framework-c01
- **关于**：[[slime-rl-framework]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/THUDM/slime](https://github.com/THUDM/slime)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Slime与VERL架构对比]]
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README：Training(Megatron)/rollout(SGLang+router)/Data Buffer 数据流，自定义数据生成接口 https://github.com/THUDM/slime

> 三大组件构成闭环：Training（Megatron）→ weight update → Data Buffer（连接训练与采样的数据流中枢）→ rollout data → Rollout（SGLang）→ 回到 Training。最关键的设计理念是 **"Agent workflow = data generation"**：把 Agent RL 直接当作"数据生成问题"处理，而非像 VERL 那样建模成一套 RL workflow 编排系统。这是它出现的动机——作者认为 VERL 过于系统化/抽象，Slime 的解法是统一成单一数据流 pipeline。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5deebea1
