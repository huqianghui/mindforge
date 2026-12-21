---
title: "Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从\"怎么打分\"转向\"分能不能信\""
id: llm-as-a-judge-c04
tags:
  - wiki
  - claim
---

### Claim: Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从"怎么打分"转向"分能不能信"
- **ID**：llm-as-a-judge-c04
- **关于**：[[llm-as-a-judge]]、[[reward-design-three-inputs]]
- **关于关系**：[[llm-as-a-judge]] `grounds` [[reward-design-three-inputs]]
- **来源**：[[Evaluator概念全景]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Judge reliability 偏差

> Consistency（同答案打十次漂移）、Position Bias、Verbosity Bias、Self-Preference（GPT 偏爱 GPT）、Style Bias、Prompt Sensitivity、Calibration 错位、Agreement with Humans——这张清单把 [[reward-design-three-inputs]] 里抽象的"judge 噪声 σ_noise"拆成可对症的病灶。评估噪声顺训练管道放大：APO 摆动第一大原因是评估噪声而非算法（见 [[automatic-prompt-optimization]]），"把 judge 做稳"（多次采样取均值、拆分维度、rubric 锚点）是评估和优化共同的地基。
