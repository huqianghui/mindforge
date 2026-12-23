---
title: "SFT 与 RL 是两个独立入口，RL 冷启动靠配置 `model.path` 而非自动 SFT"
id: verl-c05
tags:
  - wiki
  - claim
---

### Claim: SFT 与 RL 是两个独立入口，RL 冷启动靠配置 `model.path` 而非自动 SFT
- **ID**：verl-c05
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/verl-project/verl/releases/tag/v0.8.0](https://github.com/verl-project/verl/releases/tag/v0.8.0)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[verl.readthedocs.io/en/latest/workers/engine_worke](https://verl.readthedocs.io/en/latest/workers/engine_workers.html)｜verl 官方文档站
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-07 修订——依据：依据：verl v0.8.0 release https://github.com/verl-project/verl/releases/tag/v0.8.0 ：main_ppo.py 已弃用，改用 main_ppo_sync.py；旧 FSDP/Megatron worker 并入统一 engine https://verl.readthedocs.io/en/latest/workers/engine_workers.html

> **修订说明（2026-11-07 修订）**：入口名更新：main_ppo 已弃用为 main_ppo_sync；'SFT 与 RL 独立入口、冷启动靠 model.path'的结论保留，fsdp_sft_trainer 路径需按 0.8+ 重新核对
>
> 以下为原记录：
> VERL 的 SFT Trainer 与 RL Trainer 是平级、独立的入口（`verl.trainer.fsdp_sft_trainer` vs `verl.trainer.main_ppo`），共享下层 Model Engine（FSDP/Megatron/VeOmni）与 CheckpointEngine，但 RL 启动时**不会自动先做 SFT**。所谓"SFT 冷启动"不是开关而是配置：把 `actor_rollout_ref.model.path` 指向一个已 SFT/Instruct 的 checkpoint。该配置组把 actor/rollout/reference 打包共享同一 `model.path`，故 SFT 模型同时充当 actor 初始权重与 reference policy（KL 锚点）。两种来路：① 直接用现成 Instruct 模型（多数实践，如 Qwen2.5-Instruct）；② 先用 fsdp_sft_trainer 产出 checkpoint 再喂给 main_ppo（SFT→RL 两段式，checkpoint 格式天然衔接）。最佳实践：通用任务直接用 Instruct 模型冷启动；domain gap 大或复刻 R1 式推理才自做 SFT，甚至 SFT→RL→SFT→RL 多轮交替。这与 agent-lightning 跨框架解耦 SFT(unsloth)/RL(verl) 同构——VERL 内部本就把两步解耦。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2d715ebe
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 3ba7b93d
