---
title: "适合 MoE/超大模型与高吞吐 Agent RL，不适合已在 HF/vLLM 体系或需多 backend 的团队"
id: slime-rl-framework-c03
tags:
  - wiki
  - claim
---

### Claim: 适合 MoE/超大模型与高吞吐 Agent RL，不适合已在 HF/vLLM 体系或需多 backend 的团队
- **ID**：slime-rl-framework-c03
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
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README：Megatron+SGLang 绑定，GLM-5.x 系列所用框架 https://github.com/THUDM/slime

> 适合：Agent RL（多轮）、MoE 大模型训练、高吞吐 rollout、已有 Megatron 体系的团队。不适合：已在 HF/vLLM 体系、需要多 inference backend、想做通用 RL 平台。一句话画像——Slime 是"server-first + dataflow-first"框架，通过将训练/rollout/agent 交互统一到一个数据流水线实现高吞吐大模型 RL；相比 VERL 牺牲部分通用性，换取更简单的系统结构与更强性能。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f3ee84e2
