---
title: "留用样本数 80→86 是自举飞轮转动的直接实证"
id: sft-rejection-sampling-hands-on-c01
tags:
  - wiki
  - claim
---

### Claim: 留用样本数 80→86 是自举飞轮转动的直接实证
- **ID**：sft-rejection-sampling-hands-on-c01
- **关于**：[[sft-rejection-sampling-hands-on]]
- **来源**：[[Agent-Lightning系列06：SFT实战]]
- **首次出现**：2026-06-26
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：库内无矛盾：git log 与 grep 未发现来源文章 Agent-Lightning系列06 之后有修订该数字的实测；属作者一次实验的具体数字，保持原样

> 同样 64 条题、同样 `reward>0` 阈值，留用样本从 iter0 的 80 涨到 iter1 的 86 = version_1 比 version_0 答对的轨迹更多。这是「模型越训越强 → 正确轨迹越多 → 可训样本越多」的 ReST 飞轮在真实数据上的直接证据，比 train_loss 下降更能反映进步。
