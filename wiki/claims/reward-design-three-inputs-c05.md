---
title: "Judge Reliability 偏差清单是 σ_noise 的具体来源——降噪决策从经验对症升级为按病灶选药"
id: reward-design-three-inputs-c05
tags:
  - wiki
  - claim
---

### Claim: Judge Reliability 偏差清单是 σ_noise 的具体来源——降噪决策从经验对症升级为按病灶选药
- **ID**：reward-design-three-inputs-c05
- **关于**：[[reward-design-three-inputs]]、[[llm-as-a-judge]]
- **关于关系**：[[llm-as-a-judge]] `grounds` [[reward-design-three-inputs]]
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 reward/judge（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章
- **支持**：[[llm-as-a-judge-c04]] — 同一判断两页各记：Judge Reliability 偏差清单是 σ_noise 的具体来源

> 本方法中抽象的"judge 噪声 σ_noise"可拆成八类可测偏差（Consistency 漂移、Position、Verbosity、Self-Preference、Style、Prompt Sensitivity、Calibration 错位、Agreement with Humans，见 [[llm-as-a-judge]]）。降噪杠杆与病灶对应：多次采样取中位数治 Consistency；拆分字段 + rubric 锚点治 Prompt Sensitivity 与 Calibration；盲选 ≥85% 一致率直接测 Agreement。Step 1 校准跑测 σ_noise 时可按此清单分项归因，而非只拿到一个总量。
