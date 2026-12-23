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
- **关于关系**：[[rl-infra-framework-selection]] `produces` [[slime-rl-framework]]；[[slime-rl-framework]] `contrasts` [[verl]]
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
- **复核**：2026-11-07 确认——依据：依据：THUDM/slime README——“focuses deeply on the Megatron + SGLang path… By choosing one rollout backend”，印证“SGLang 唯一后端、Megatron 训练后端”两项前置条件 https://github.com/THUDM/slime

> Slime 非 drop-in replacement，迁移前需核对三项前置条件：能否接受 SGLang 唯一推理 backend、能否接受 Megatron 训练后端（从 FSDP 迁需改模型结构）、能否改造 rollout pipeline 与数据接口。三个判断信号：① 规模与 MoE——上 MoE/100B+/RL scaling 几乎一定向 Megatron 演进，此时 Slime 强绑定反成优势；70B 以下 FSDP 够用则 VERL 更省事。② 瓶颈定位——rollout 吞吐瓶颈在 VERL 内即可解（Ray/vLLM/async）或考虑 Slime 的 SGLang 强吞吐；training 能力瓶颈（大模型放不下）才考虑 Megatron。③ 架构同构性——agent-lightning 的数据流飞轮与 Slime「数据流包数据流」比 VERL「数据流包调度系统」更顺，但这是加分项而非决定项，规模与瓶颈不对齐时同构性收益不足以抵消迁移成本。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d89930bf
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 rl-infra-framework-selection `produces`…→rl-infra-framework-selection `produces`…｜不变｜补「关于关系」：这条 Claim 说明了 slime-rl-framework contrasts verl｜校验 00698cad
