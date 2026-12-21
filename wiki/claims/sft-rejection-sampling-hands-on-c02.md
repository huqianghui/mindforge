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
- **最近更新**：2026-06-29
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 SFT（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> train_loss 0.0151→0.0069 只是「模型对自己筛出的正确轨迹拟合多好」——这些本就是它分布内能复现的东西，loss 低到接近过拟合是自然的。loss 低 ≠ 没见过的题答得更对。唯一真实能力指标是 holdout 上的 pass@1/pass@8。盯 loss 只为确认训练没崩（不 NaN、不剧震）。
