---
title: "demo 实际按阈值过滤（`reward > 0`），\"零阈值切比例\"的生产坑推断被实跑日志推翻"
id: rejection-sampling-finetuning-c03
tags:
  - wiki
  - claim
---

### Claim: demo 实际按阈值过滤（`reward > 0`），"零阈值切比例"的生产坑推断被实跑日志推翻
- **ID**：rejection-sampling-finetuning-c03
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[sft-rejection-sampling-hands-on]]
- **首次出现**：2026-07-18
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：依据：vault 来源文章 Notes/AI/agent-lightning（SFT 实战篇）git log --since=2026-07-18 无内容修订，实跑日志 'Keeping 80 with reward greater than 0.0' 仍是唯一证据
- **反驳**：[[rejection-sampling-finetuning-c02]] — 实跑日志显示按 reward > 0 阈值过滤，"零阈值切比例、0 分样本进训练集"的子结论不成立

> 读源码阶段曾推断 demo 只按比例切 top 50%、不设 reward 阈值。实跑日志给出直接反证：`Keeping 80 with reward greater than 0.0`——demo 确实先过滤 `reward > 0` 再切比例，若某轮全部 rollout 答错（reward 全 0），这些 0 分轨迹会被阈值挡在切比例之前，不会进入训练集。上一条 Claim 里的"生产坑"子结论因此标记为 outdated，核心结论（算法内核是一行 sorted，与 APO 对称）不受影响、仍 active。
