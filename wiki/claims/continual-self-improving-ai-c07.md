---
title: "持续学习的最优架构很可能是 hybrid——短期 JitRL + 长期 LifeSkill"
id: continual-self-improving-ai-c07
tags:
  - wiki
  - claim
---

### Claim: 持续学习的最优架构很可能是 hybrid——短期 JitRL + 长期 LifeSkill
- **ID**：continual-self-improving-ai-c07
- **关于**：[[continual-self-improving-ai]]
- **来源**：[[2026-07-07-LifeSkill]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 非参数（JitRL：即时、低成本、不改参数、能力天花板锁在 base 候选覆盖）与参数化（LifeSkill：延迟、高成本、改参数、能内化全新能力）不是二选一，而可分工到不同时间尺度：**短期适应交给 JitRL**（前台、零延迟、改 logits，把交互结果先写进 memory），**长期沉淀交给 LifeSkill**（后台、异步、把反复复现的模式内化进权重、周期热更新）。JitRL 的 memory 恰好可当 LifeSkill 的训练数据源——两者在数据流上天然衔接。前台负责"现在就变聪明"，后台负责"慢慢真变强"，这是对"AI 应该真正变强（Learning）还是更聪明地用已有能力（Acting）"这个根问题的工程回答：两者兼得。
