---
title: "数据流飞轮在哲学上与 Slime 同构，反比所绑的 VERL 更近"
id: agent-lightning-c10
tags:
  - wiki
  - claim
---

### Claim: 数据流飞轮在哲学上与 Slime 同构，反比所绑的 VERL 更近
- **ID**：agent-lightning-c10
- **关于**：[[agent-lightning]]、[[slime-rl-framework]]、[[verl]]
- **关于关系**：[[agent-lightning]] `contrasts` [[slime-rl-framework]]；[[slime-rl-framework]] `contrasts` [[verl]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/THUDM/slime](https://github.com/THUDM/slime)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Slime与VERL架构对比]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：slime Data Buffer / agent-lightning 同构；另 THUDM/slime README 仍为 Training/Rollout/Data Buffer 数据流 https://github.com/THUDM/slime

> agent-lightning 的 `runner→store→algorithm` 飞轮与 [[slime-rl-framework]] 的 `Rollout→Data Buffer→Training` 数据流逐项同构（store↔Data Buffer 居中中枢、runner↔Rollout 产数据、algorithm↔Training 吃数据改 prompt/权重），且 method-agnostic 正是 Slime「Agent workflow = data generation」的另一种表述；反而与 VERL 的 Controller+Workers（中央 Driver 逐步编排）范式相反。但关键修正：二者**不在同一层**——agent-lightning 在 RL infra 之上，VERL/Slime 是被填进其 `algorithm` 槽位的引擎。故「与 Slime 更吻合」指「换 Slime 会更统一（数据流包数据流）」，而非「现在选错了」；绑 VERL 是工程选型（生态/多 backend/Server mode）而非哲学错配。本质是 Agent RL「rollout 与优化解耦、用 buffer 连成数据流」这一形状在不同层的殊途同归。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0ac64db3
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 agent-lightning `contrasts` slime-rl-fr…→agent-lightning `contrasts` slime-rl-fr…｜不变｜补「关于关系」：这条 Claim 说明了 slime-rl-framework contrasts verl｜校验 9bc7eba1
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 agent-lightning `contrasts` slime-rl-fr…→agent-lightning `contrasts` slime-rl-fr…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 cb97f733
