---
title: "三级优化阶梯 APO → SFT → RL，SFT 是微调权重最便宜稳的入口"
id: agent-lightning-c05
tags:
  - wiki
  - claim
---

### Claim: 三级优化阶梯 APO → SFT → RL，SFT 是微调权重最便宜稳的入口
- **ID**：agent-lightning-c05
- **关于**：[[agent-lightning]]、[[automatic-prompt-optimization]]
- **关于关系**：[[automatic-prompt-optimization]] `part-of` [[agent-lightning]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列02：框架全景]]
  - 官方文档｜2026-12-28｜限定｜[agent-lightning 仓库](https://github.com/microsoft/agent-lightning)｜v1.0 主线已无 APO 与 prompts 目录，旧版保留在 v0.x 分支；SFT 官方示例也在 v0.x
- **复核**：2026-12-28 修订——依据：automatic-prompt-optimization-c05 / c10 的 12-28 复核依据

> 由轻到重：APO（只改 prompt，推理级，受限基座已有能力）→ SFT（拒绝采样只学正样本，16GB LoRA 可跑，把 pass@k 压成 pass@1）→ RL（正负样本+探索，40GB+，能探出新策略）。SFT 不是可有可无的过渡：① APO 改不动「能不能做对」只改「怎么说」，到顶后动权重最便宜入口是 SFT；② RL 几乎总要 SFT warmup，跳过直接 RL 冷启动易崩；③ reward 干净且 pass@k>0 时 SFT 性价比最优。其「只学正样本不探索」的限制恰是它便宜稳的来源——是 tradeoff 不是缺陷。


> 2026-12-28 版本限定：APO、SFT 示例与 RL 同在一个框架里是 agent-lightning v0.x（核对至 v0.3.0）的口径，v1.0 主线已移除 APO；"先改 prompt、再 SFT、再 RL"作为优化顺序的方法阶梯仍成立，只是不再全是同一框架的内置功能。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e517dccf
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜最近更新 2026-06-29→2026-12-28；复核 2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Note…→2026-12-28 修订——依据：automatic-prompt-opti…；新增证据 官方文档/限定；引文改写｜不变｜修订：冲突 #10：内置 APO 是 v0.x 口径，v1.0 主线已移除；作为优化顺序的方法阶梯仍成立｜校验 4ed5eb29
