---
title: "VERL→Slime 迁移取决于三个信号——规模/MoE、瓶颈定位、架构同构性"
id: rl-infra-framework-selection-c03
tags:
  - wiki
  - claim
---

### Claim: VERL→Slime 迁移取决于三个信号——规模/MoE、瓶颈定位、架构同构性
- **ID**：rl-infra-framework-selection-c03
- **关于**：[[rl-infra-framework-selection]]、[[slime-rl-framework]]、[[verl]]
- **关于关系**：[[rl-infra-framework-selection]] `produces` [[slime-rl-framework]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README——“focuses deeply on the Megatron + SGLang path… By choosing one rollout backend”，印证“SGLang 唯一后端、Megatron 训练后端”两项前置条件 https://github.com/THUDM/slime

> Slime 非 drop-in replacement，迁移前需核对三项前置条件：能否接受 SGLang 唯一推理 backend、能否接受 Megatron 训练后端（从 FSDP 迁需改模型结构）、能否改造 rollout pipeline 与数据接口。三个判断信号：① 规模与 MoE——上 MoE/100B+/RL scaling 几乎一定向 Megatron 演进，此时 Slime 强绑定反成优势；70B 以下 FSDP 够用则 VERL 更省事。② 瓶颈定位——rollout 吞吐瓶颈在 VERL 内即可解（Ray/vLLM/async）或考虑 Slime 的 SGLang 强吞吐；training 能力瓶颈（大模型放不下）才考虑 Megatron。③ 架构同构性——agent-lightning 的数据流飞轮与 Slime「数据流包数据流」比 VERL「数据流包调度系统」更顺，但这是加分项而非决定项，规模与瓶颈不对齐时同构性收益不足以抵消迁移成本。
