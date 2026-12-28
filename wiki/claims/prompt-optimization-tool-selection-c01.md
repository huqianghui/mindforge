---
title: "纯 prompt 调优首选 DSPy（MIPROv2 / GEPA）；agent-lightning v1.0 已移除 APO、只做基于 verl 的 RL 训练，\"一套 reward 同时走 prompt 优化和 RL\"只在 0.x 分支成立"
id: prompt-optimization-tool-selection-c01
tags:
  - wiki
  - claim
---

### Claim: 纯 prompt 调优首选 DSPy（MIPROv2 / GEPA）；agent-lightning v1.0 已移除 APO、只做基于 verl 的 RL 训练，"一套 reward 同时走 prompt 优化和 RL"只在 0.x 分支成立
- **ID**：prompt-optimization-tool-selection-c01
- **关于**：[[prompt-optimization-tool-selection]]、[[agent-lightning]]
- **关于关系**：[[agent-lightning]] `constrains` [[prompt-optimization-tool-selection]]
- **来源**：[[Prompt优化系列01：工具选型]]
- **首次出现**：2026-06-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-06-24｜支持｜[[Prompt优化系列01：工具选型]]
  - 官方文档｜2026-12-28｜支持｜[DSPy Optimizers](https://github.com/stanfordnlp/dspy/blob/main/docs/docs/learn/optimization/optimizers.md)｜原句：If you prefer to do instruction optimization only (i.e. you want to keep your prompt 0-shot), use MIPROv2 configured for 0-shot optimization；另有 GEPA，BootstrapFinetune 可把 prompt 程序蒸馏成权重更新（DSPy 3.5.1）
  - 官方文档｜2026-12-28｜支持｜[Agent Lightning v1.0 documentation](https://microsoft.github.io/agent-lightning/stable/)｜原句：Agent Lightning v1.0 is a completely redesigned and reimplemented version；配置只有 Trainer（verl）、API Gateway、Controller；v1.0.4 的 main 分支代码树无 APO，APO 只在 v0.x 分支 agentlightning/algorithm/apo
- **复核**：2026-12-28 修订——依据：[DSPy Optimizers](https://github.com/stanfordnlp/dspy/blob/main/docs/docs/learn/optimization/optimizers.md)、[Agent Lightning v1.0 documentation](https://microsoft.github.io/agent-lightning/stable/)

> **原论断**：纯 prompt 调优首选 DSPy，不推荐 agent-lightning
>
> **修订说明（2026-12-28 修订）**：前半句更强了：DSPy 官方文档写明只做指令优化就用 MIPROv2（0-shot 配置），另有 GEPA。后半句"既调 prompt 又要 RL 微调 → agent-lightning（method-agnostic，APO↔RL↔SFT 可换）"只对 0.x 成立：v1.0 是重写版本，只有基于 verl 的 RL 训练与 API Gateway / Rollout Controller，main 分支已无 APO。预期要走到 RL 的客户，现在的路径是先用 DSPy 调 prompt，需要 RL 时再上 agent-lightning v1.0；想一套 reward 连贯过渡只能停在 0.x。
>
> 以下为原记录：
>
> 如果主要目标是 prompt 调优、寻找最优 prompt 且明确不碰权重微调，首选 DSPy。agent-lightning 的差异化价值是 method-agnostic（APO↔RL↔SFT 可换）+ RL 级 rollout 基础设施——只做 prompt 优化时这两个最大卖点完全用不上，等于付出"装一个偏 RL 训练框架"的复杂度却拿不到值钱的部分。agent-lightning 只在一种情况值得提前押注：客户预期会从 prompt 调优走向权重微调，需要"一套 reward / rollout 复用到多种优化方法"。一句话：只做 prompt → DSPy；既调 prompt 又要 RL 微调 → agent-lightning。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2f5434c2
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜关于关系 prompt-optimization-tool-selection `con…→agent-lightning `constrains` prompt-opt…｜不变｜「关于关系」随边的方向修正一起改：关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 a1460789
- 2026-12-28 11:33｜/revalidate｜论断 纯 prompt 调优首选 DSPy，不推荐 agent-lightning→纯 prompt 调优首选 DSPy（MIPROv2 / GEPA）；agen…；最近更新 2026-06-24→2026-12-28；复核 2026-11-07 待定——依据：本轮未对 DSPy 与 agent-lig…→2026-12-28 修订——依据：[DSPy Optimizers](htt…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：DSPy 官方明确只做指令优化用 MIPROv2（另有 GEPA）；agent-lightning v1.0 重写后只有 verl RL 训练，APO 只在 0.x 分支，"一套 reward 同时走 prompt 优化和 RL"只对 0.x 成立｜校验 6bea426c
