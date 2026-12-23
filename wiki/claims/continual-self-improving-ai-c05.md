---
title: "CL-RL 四篇全景——一刀切在「改不改 base 参数」"
id: continual-self-improving-ai-c05
tags:
  - wiki
  - claim
---

### Claim: CL-RL 四篇全景——一刀切在「改不改 base 参数」
- **ID**：continual-self-improving-ai-c05
- **关于**：[[continual-self-improving-ai]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-07｜支持｜[arxiv.org/abs/2601.18510](https://arxiv.org/abs/2601.18510)｜论文原文；阅读笔记见来源
  - 实验论文｜2026-11-07｜支持｜[arxiv.org/abs/2606.04815](https://arxiv.org/abs/2606.04815)｜论文原文；阅读笔记见来源
  - 推断｜2026-07-07｜支持｜[[2026-07-06-CL-RL全景与JitRL]]
- **复核**：2026-11-07 确认——依据：arXiv 2601.18510 标题 'Continual Learning in LLM Agents Without Gradient Updates'（JitRL 不改参数）；arXiv 2606.04815 'Learning While Acting...' 存在：https://arxiv.org/abs/2601.18510 ；https://arxiv.org/abs/2606.04815 。XSkill/CURATOR 与 LifeSkill 改权重一点本轮未逐篇核

> 「持续学习 × LLM Agent」的一批 arXiv 前沿论文共享一个动机：**离线训完的模型部署后不再进化，浪费了部署期海量真实交互的学习信号**。差别全在"怎么把信号用起来"，最锋利的一刀切在**改不改 base 模型参数**。四篇里只有 LifeSkill 真动权重：JitRL（2601.18510，外部 $(s,a,G)$ 经验库 → kNN advantage 重排 logits，不改参数）、XSkill（2603.12056，经验流+技能流双库，不改参数）、CURATOR（2606.25115，预算受限记忆治理+抗投毒，不改参数）都把学到的东西存外部持久记忆；LifeSkill（2606.04815，verifier 引导 + 在线内化，**refines the policy model's parameters**）内化回权重。摆到二维平面看：X 轴=改不改参数、Y 轴=何时适应，"部署后+改参数"这个历来空着的象限被 LifeSkill 独占，"部署后+不改参数"象限则由前三者证明远不止朴素 memory/RAG（还能做 RL-style 策略改进）。（详见 [[online-learning]] 的"存储位面"与"适应延迟"两条判据 Claim。）

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 05dad513
