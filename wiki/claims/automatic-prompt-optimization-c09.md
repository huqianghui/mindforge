---
title: "语感类主观评估的降噪三件套——pairwise 差分、BARS 锚定样例、受控改写实验"
id: automatic-prompt-optimization-c09
tags:
  - wiki
  - claim
---

### Claim: 语感类主观评估的降噪三件套——pairwise 差分、BARS 锚定样例、受控改写实验
- **ID**：automatic-prompt-optimization-c09
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[与AI相处之道二：内容工程师]]
- **首次出现**：2026-07-28
- **最近更新**：2026-08-04
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：pairwise BARS

> 语感/品味类维度天然噪声大，与 APO 摆动是同一问题（评估噪声是第一大不稳定源）的主观评估版。对策：① pairwise 差分代替绝对打分——人类对"A 好于 B"的一致性远高于绝对分数，维度从偏好对中归纳（"把 B 改到 A 最少动什么"）；② BARS 锚定量表——每个维度配分档真实样例 + 边界反例，锚定样例是把 taste 压进 few-shot（规则是对品味的有损压缩，样例保留未显式化的维度）；③ 维度成立的硬检验——多专家独立打分算 Cohen's kappa，一致性低说明维度没操作化好；受控改写实验（只改一个维度看偏好率是否移动）测因果而非相关。
