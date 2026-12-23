---
title: "\"把搜索成本内化进权重\"在多轮 agent 上有了量化实证——CodingDINO 同一份权重推理时不看渲染、只生成一次，平均保留多轮版 85.4% 的质量；仍需多轮的是会动的元素与要精确对齐的轮廓"
id: rejection-sampling-finetuning-c10
tags:
  - wiki
  - claim
---

### Claim: "把搜索成本内化进权重"在多轮 agent 上有了量化实证——CodingDINO 同一份权重推理时不看渲染、只生成一次，平均保留多轮版 85.4% 的质量；仍需多轮的是会动的元素与要精确对齐的轮廓
- **ID**：rejection-sampling-finetuning-c10
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **最近核实**：2026-12-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-12-16｜支持｜[arXiv 2611.40817 v2](https://arxiv.org/html/2611.40817v2)｜待确认是否读过全文
  - 推断｜2026-12-16｜支持｜[[GPT-6.3-Astra升级背后的后训练逻辑]]

> 2026-12-18 打开论文 HTML 版核对（[arXiv 2611.40817 v2](https://arxiv.org/html/2611.40817v2)）：CodingDINO-Single 与 CodingDINO 共享权重，12 项主指标上首稿平均保留 85.4%，其中 10 项超过轨迹老师 DeepSeek-V4.1-Flash；反馈仍带来增益的地方是 AnimWeb-Bench 速度 0.241→0.371、DrawAI-Bench 边缘 F1 0.341→0.510；带交互的推理 token 比老师少 5.0~6.9 倍（90 个配对任务上平均 0.528M 对 2.635M）。论文自己的结论是 "training in the loop reduces reliance on the loop at inference"。这是本页"答对了为什么还训练"一条（pass@k→pass@1）在多轮 agentic RL 上的续证：训练时在写、渲染、看图、改的循环里学，推理时大部分能力已在首稿里；更新机制是 GRPO 不是 RAFT，数据哲学相同（见 [[rlvr]]）。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 实验论文→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 20c93263
