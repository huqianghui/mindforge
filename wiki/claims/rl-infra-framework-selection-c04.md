---
title: "agent-lightning 与 rllm 的 RL 内核都是 VERL，收敛稳定性的差异在算法配方层而非基础设施"
id: rl-infra-framework-selection-c04
tags:
  - wiki
  - claim
---

### Claim: agent-lightning 与 rllm 的 RL 内核都是 VERL，收敛稳定性的差异在算法配方层而非基础设施
- **ID**：rl-infra-framework-selection-c04
- **关于**：[[rl-infra-framework-selection]]、[[agent-lightning]]、[[verl]]
- **关于关系**：[[rl-infra-framework-selection]] `produces` [[agent-lightning]]
- **来源**：[[2026-11-01-周日]]、[[2026-11-16-周一]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-01｜支持｜[[2026-11-01-周日]]
  - 推断｜2026-11-01｜支持｜[[2026-11-16-周一]]

> 背景是客户侧 APO 摆动大，担心换成 RL 摆动更大。两框架底层都跑 VERL，区别在上面那层：agent-lightning 是 method-agnostic 桥接层，不改算法，稳定性要自己调参，好处是 APO→SFT→RL 阶梯能复用现有 agent 和 reward 资产；rllm 内置 Agentica 的实战配方 GRPO+（去掉 KL 和 entropy loss、clip-high、leave-one-out advantage、迭代拉长上下文，DeepScaleR / DeepCoder 上验证过）。所以"rllm 是否更稳"要比的是配方，配方原则上可以手工搬回 VERL 配置复用。两者共同的前提是先把 reward / eval 做稳（扩大评估集、同 prompt 多次采样取均值）：APO 摆动的主因是评估噪声，同一个 reward 进 RL 后噪声仍是第一大不稳定源。尚未实跑对照，计划在 calc_x 上用同一 reward 比两框架的收敛曲线后回填。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.3→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dc9e2748
