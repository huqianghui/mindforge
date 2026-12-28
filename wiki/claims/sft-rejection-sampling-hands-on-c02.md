---
title: "train_loss 下降不能当「变强」的证据，只能确认没崩"
id: sft-rejection-sampling-hands-on-c02
tags:
  - wiki
  - claim
---

### Claim: train_loss 下降不能当「变强」的证据，只能确认没崩
- **ID**：sft-rejection-sampling-hands-on-c02
- **关于**：[[sft-rejection-sampling-hands-on]]
- **来源**：[[Agent-Lightning系列06：SFT实战]]
- **首次出现**：2026-06-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-06-26｜支持｜[[Agent-Lightning系列06：SFT实战]]｜步骤：SFT 后 train_loss 下降但评测分数未提升
- **复核**：2026-12-28 确认——依据：[[Agent-Lightning系列06：SFT实战]] 的本人实测（loss 0.0151→0.0069、能力另看 holdout），与产品版本无关；未重跑

> train_loss 0.0151→0.0069 只是「模型对自己筛出的正确轨迹拟合多好」——这些本就是它分布内能复现的东西，loss 低到接近过拟合是自然的。loss 低 ≠ 没见过的题答得更对。唯一真实能力指标是 holdout 上的 pass@1/pass@8。盯 loss 只为确认训练没崩（不 NaN、不剧震）。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 05bf0d00
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-06-29→2026-12-28；复核 2026-11-07 长效——依据：库内无矛盾：grep 过 SFT（Note…→2026-12-28 确认——依据：Agent-Lightning系列06：S…｜状态 stale→active｜确认：结论来自本人实测（loss 0.0151→0.0069 而能力指标另看 holdout），与产品版本无关；官方 SFT 示例本身也只在 loss 上训练、不评估能力。｜校验 e88c0a84
