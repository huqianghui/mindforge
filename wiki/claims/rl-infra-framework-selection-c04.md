---
title: "agent-lightning 与 rllm 在同为 verl 后端时训练内核一致，收敛稳定性的差异在算法配方层而非基础设施"
id: rl-infra-framework-selection-c04
tags:
  - wiki
  - claim
---

### Claim: agent-lightning 与 rllm 在同为 verl 后端时训练内核一致，收敛稳定性的差异在算法配方层而非基础设施
- **ID**：rl-infra-framework-selection-c04
- **关于**：[[rl-infra-framework-selection]]、[[agent-lightning]]、[[verl]]
- **关于关系**：[[rl-infra-framework-selection]] `produces` [[agent-lightning]]
- **来源**：[[2026-11-01-周日]]、[[2026-11-16-周一]]
- **首次出现**：2026-11-01
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-01｜支持｜[[2026-11-01-周日]]
  - 推断｜2026-11-01｜支持｜[[2026-11-16-周一]]
  - 官方文档｜2026-12-28｜限定｜[rllm-org/rllm README](https://github.com/rllm-org/rllm)｜rllm 支持 verl、tinker、fireworks 多后端，默认安装走 tinker；"底层都是 verl"只在选 verl 后端时成立
  - 官方文档｜2026-12-28｜支持｜[microsoft/agent-lightning README](https://github.com/microsoft/agent-lightning)｜v1.0 的 Trainer 运行 verl 与 vLLM
  - 官方文档｜2026-12-28｜支持｜[DeepCoder-14B-Preview 模型卡](https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview)｜GRPO+ 配方：无熵损失、无 KL 损失、超长过滤、Clip High、迭代拉长上下文
- **复核**：2026-12-28 修订——依据：[rllm-org/rllm README](https://github.com/rllm-org/rllm)、[microsoft/agent-lightning README](https://github.com/microsoft/agent-lightning)、[DeepCoder-14B-Preview 模型卡](https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview)

> **原论断**：agent-lightning 与 rllm 的 RL 内核都是 VERL，收敛稳定性的差异在算法配方层而非基础设施
>
> **修订说明（2026-12-28 修订）**：原来说两者"RL 内核都是 VERL"；现在 rllm 是 verl / tinker / fireworks 多后端，默认是 tinker，故把前提限定为"同用 verl 后端"。
>
> 以下为原记录：
>
> 背景是客户侧 APO 摆动大，担心换成 RL 摆动更大。agent-lightning 的训练器基于 verl；rllm 是多后端框架（verl 分布式、tinker 单机、fireworks 平台，默认安装走 tinker），选 verl 后端时两者底层一致，区别在上面那层：agent-lightning 是 method-agnostic 桥接层，不改算法，稳定性要自己调参，好处是 APO→SFT→RL 阶梯能复用现有 agent 和 reward 资产；rllm 内置 Agentica 的实战配方 GRPO+（去掉 KL 和 entropy loss、clip-high、超长序列过滤、离线难度过滤、迭代拉长上下文，DeepCoder 上验证过；rllm 同时支持 RLOO 等其他估计方式）。所以"rllm 是否更稳"要比的是配方，配方原则上可以手工搬回 VERL 配置复用。两者共同的前提是先把 reward / eval 做稳（扩大评估集、同 prompt 多次采样取均值）：APO 摆动的主因是评估噪声，同一个 reward 进 RL 后噪声仍是第一大不稳定源。尚未实跑对照，计划在 calc_x 上用同一 reward 比两框架的收敛曲线后回填。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.3→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dc9e2748
- 2026-12-28 16:48｜/revalidate｜论断 agent-lightning 与 rllm 的 RL 内核都是 VERL，收…→agent-lightning 与 rllm 在同为 verl 后端时训练内核…；最近更新 2026-11-21→2026-12-28；复核 （无）→2026-12-28 修订——依据：[rllm-org/rllm README…；新增证据 官方文档/限定、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：agent-lightning 的训练器确实基于 verl（官方 README 核到）；但 rllm 现在是多后端框架，默认安装的是 tinker 单机后端，verl 只是其中之一（另有 fireworks），"两者都是 VERL"不再是一般性事实，只在 rllm 选 verl 后端时成立。"配方在算法层、可搬回 VERL"这一判断仍有依据，但 GRPO+ 的官方配方清单里没有 leave-one-out advantage。｜校验 f015008a
