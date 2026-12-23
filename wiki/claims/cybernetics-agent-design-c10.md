---
title: "判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后"
id: cybernetics-agent-design-c10
tags:
  - wiki
  - claim
---

### Claim: 判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后
- **ID**：cybernetics-agent-design-c10
- **关于**：[[cybernetics-agent-design]]、[[agent-harness]]、[[online-learning]]
- **关于关系**：[[online-learning]] `part-of` [[cybernetics-agent-design]]；[[cybernetics-agent-design]] `grounds` [[agent-harness]]
- **来源**：[[控制论相关概念澄清]]
- **首次出现**：2026-04-17
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-17｜支持｜[[控制论相关概念澄清]]

> 四条规则：改参数是学习、不改是控制；即时纠偏是控制、长期优化是学习；有稳定性保证是控制、没有是学习或优化；目标是当前任务成功是控制、是模型变强是学习。训练看起来也是"输出 → 误差 → 修正"，但它是优化问题（最小化 loss）而不是控制问题（稳定输出）：修正的是参数而不是输入，跨数据分布而不是当前 step，通常离线，也不保证稳定（可能发散、过拟合）。理论上训练可以建模为最优控制（参数为状态、梯度为控制量、loss 为代价），但工程上这个统一视角反而误导设计。统一起来是三层：控制层（运行时、不改参数：prompt、tool、eval、retry、memory、guardrails）、在线学习层（运行时、改参数、双回路，见 [[online-learning]]）、训练层（离线、改参数：预训练、SFT、RLHF、DPO）。当前绝大多数 LLM agent 只工作在控制层、偶尔用离线训练，极少做在线学习，这是务实而不是落后；所以优先级是 Harness-First > 离线训练 > 在线学习 > RL，不要连 harness 都没做好就想用 RL 学策略。这是 2026-04 的判断，之后 wiki 里 [[reinforcement-learning]] 与 agent-lightning 一线积累了不少 RL 实践，"RL 最后"指的是投入顺序，不是 RL 没用。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b9c4dec5
