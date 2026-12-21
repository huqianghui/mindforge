---
title: "文本梯度会把 prompt 越改越详细，但详细不等于更好——批评的方向要对齐 grader 的评判口径，否则过度工程化反而掉分"
id: automatic-prompt-optimization-c12
tags:
  - wiki
  - claim
---

### Claim: 文本梯度会把 prompt 越改越详细，但详细不等于更好——批评的方向要对齐 grader 的评判口径，否则过度工程化反而掉分
- **ID**：automatic-prompt-optimization-c12
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[Agent-Lightning系列01：用APO做Prompt-Tuning]]
- **首次出现**：2026-06-24
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 第一轮存活的候选都在"过度工程化"：输出 top-3 的 JSON、加打分公式，而 grader 要的是精确选中一个房间，啰嗦的输出反而让 judge 更难对上 `expected_choice`，分数下降，最优始终是种子。种子基线本身不弱（0.655），小数据集加高噪声下空间有限。修法是改 gradient 模板，让批评的方向对齐 reward（精确单选、简洁优先），而不是一味堆细节；或者换一个"啰嗦输出无害"的 grader。这是 reward 设计决定优化方向的一个具体样子。
