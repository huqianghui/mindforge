---
title: "纯 prompt 调优首选 DSPy，不推荐 agent-lightning"
id: prompt-optimization-tool-selection-c01
tags:
  - wiki
  - claim
---

### Claim: 纯 prompt 调优首选 DSPy，不推荐 agent-lightning
- **ID**：prompt-optimization-tool-selection-c01
- **关于**：[[prompt-optimization-tool-selection]]、[[agent-lightning]]
- **关于关系**：[[agent-lightning]] `constrains` [[prompt-optimization-tool-selection]]
- **来源**：[[Prompt优化系列01：工具选型]]
- **首次出现**：2026-06-24
- **最近更新**：2026-06-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-06-24｜支持｜[[Prompt优化系列01：工具选型]]
- **复核**：2026-11-07 待定——依据：本轮未对 DSPy 与 agent-lightning 最新版本能力做一手核查（只检索了 prompt-optimizer），无法下结论

> 如果主要目标是 prompt 调优、寻找最优 prompt 且明确不碰权重微调，首选 DSPy。agent-lightning 的差异化价值是 method-agnostic（APO↔RL↔SFT 可换）+ RL 级 rollout 基础设施——只做 prompt 优化时这两个最大卖点完全用不上，等于付出"装一个偏 RL 训练框架"的复杂度却拿不到值钱的部分。agent-lightning 只在一种情况值得提前押注：客户预期会从 prompt 调优走向权重微调，需要"一套 reward / rollout 复用到多种优化方法"。一句话：只做 prompt → DSPy；既调 prompt 又要 RL 微调 → agent-lightning。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2f5434c2
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜关于关系 prompt-optimization-tool-selection `con…→agent-lightning `constrains` prompt-opt…｜不变｜「关于关系」随边的方向修正一起改：关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 a1460789
