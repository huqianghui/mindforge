---
title: "三级阶梯（APO→SFT→RL）共享同一份 reward，只是消费方式不同"
id: method-agnostic-c04
tags:
  - wiki
  - claim
---

### Claim: 三级阶梯（APO→SFT→RL）共享同一份 reward，只是消费方式不同
- **ID**：method-agnostic-c04
- **关于**：[[method-agnostic]]、[[automatic-prompt-optimization]]
- **关于关系**：[[automatic-prompt-optimization]] `part-of` [[method-agnostic]]
- **来源**：[[automatic-prompt-optimization]]、[[rejection-sampling-finetuning]]
- **首次出现**：2026-06
- **最近更新**：2026-07-02
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：APO SFT RL 共享 reward

> method-agnostic 阶梯由轻到重：APO（不动权重，`sorted()[:beam_width]` 用 reward 排序选 prompt）→ SFT/RAFT（用 reward 筛轨迹做微调，改权重）→ RL（用 reward 当梯度信号）。三者共享同一份 grader/reward，差异只在"如何消费 reward"。这证明 method-agnostic 不是三个独立系统的拼接，而是一份 reward 的三种读法。
