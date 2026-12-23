---
title: "Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从\"怎么打分\"转向\"分能不能信\"，降噪可以按病灶选药"
id: llm-as-a-judge-c04
tags:
  - wiki
  - claim
---

### Claim: Judge Reliability 八类偏差是 reward 噪声 σ_noise 的具体来源——研究重心已从"怎么打分"转向"分能不能信"，降噪可以按病灶选药
- **ID**：llm-as-a-judge-c04
- **关于**：[[llm-as-a-judge]]、[[reward-design-three-inputs]]
- **关于关系**：[[llm-as-a-judge]] `grounds` [[reward-design-three-inputs]]
- **来源**：[[Evaluator概念全景]]、[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-12-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-03｜支持｜[[Evaluator概念全景]]
  - 推断｜2026-08-03｜支持｜[[从Evaluator到Reward-Function]]
- **复核**：2026-12-21 合并——并入重复 Claim reward-design-three-inputs-c05（已删除），保留本条

> Consistency（同答案打十次漂移）、Position Bias、Verbosity Bias、Self-Preference（GPT 偏爱 GPT）、Style Bias、Prompt Sensitivity、Calibration 错位、Agreement with Humans——这张清单把 [[reward-design-three-inputs]] 里抽象的"judge 噪声 σ_noise"拆成可对症的病灶。评估噪声顺训练管道放大：APO 摆动第一大原因是评估噪声而非算法（见 [[automatic-prompt-optimization]]），"把 judge 做稳"（多次采样取均值、拆分维度、rubric 锚点）是评估和优化共同的地基。

> 合并自 reward-design-three-inputs-c05（2026-12-21）：降噪杠杆与病灶对应——多次采样取中位数治 Consistency；拆分字段 + rubric 锚点治 Prompt Sensitivity 与 Calibration；盲选 ≥85% 一致率直接测 Agreement。校准跑测 σ_noise 时可按此清单分项归因，而不是只拿到一个总量。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 87f699b6
