---
title: "verl 与 ms-swift/LLaMA-Factory 是\"改权重\"的两个量级——同名 GRPO 不同赛道，按训练规模选型"
id: verl-c08
tags:
  - wiki
  - claim
---

### Claim: verl 与 ms-swift/LLaMA-Factory 是"改权重"的两个量级——同名 GRPO 不同赛道，按训练规模选型
- **ID**：verl-c08
- **关于**：[[verl]]
- **来源**：[[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]]
- **首次出现**：2026-07-14
- **最近更新**：2026-07-14
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-14｜支持｜[[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：ms-swift LLaMA-Factory verl GRPO

> ms-swift（魔搭 ModelScope 官方）与 LLaMA-Factory 同属**轻量微调一站式框架**：命令式入口（`swift sft/rlhf/infer/deploy`）、内置 GRPO/DPO/PPO 等 RLHF 算法、LoRA/QLoRA 默认路径、单机可跑。verl 是**大规模 agentic RL 基础设施**：Ray 集群调度、training/rollout 解耦、多步轨迹。两边都叫 GRPO，但量级不同——ms-swift 的 GRPO 是"单机/小集群上对静态数据集做 RLHF 微调"，verl 的 GRPO 是"分布式 rollout worker 采多步 Agent 轨迹"。选型判据不是算法名而是**改权重的规模与交互形态**：静态数据集 + 单轮生成 + 资源有限 → ms-swift/LLaMA-Factory；多步工具调用轨迹 + rollout 吞吐是瓶颈 → verl。两者不是竞品而是阶梯——领域适配先用轻量框架 SFT/DPO，进入 Agent RL 才需要 verl 级 infra。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ba387848
