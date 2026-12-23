---
title: "exploration 的三个搜索空间与\"采样太贵→离线复用\"母题——Dream-RSI 是 off-policy evaluation 的退化特例"
id: reinforcement-learning-c11
tags:
  - wiki
  - claim
---

### Claim: exploration 的三个搜索空间与"采样太贵→离线复用"母题——Dream-RSI 是 off-policy evaluation 的退化特例
- **ID**：reinforcement-learning-c11
- **关于**：[[reinforcement-learning]]、[[recursive-self-improvement]]
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-22｜支持｜[[2026-09-22-Dream-RSI]]

> "exploration"在 RL 里至少有三个搜索空间：状态-动作序列空间、策略参数空间、经验-数据空间——含义各不同；Dream-RSI 的 exploration policy 属第一个（=搜索控制策略），优化它本身可形式化为 meta-MDP（state=discovery tree/action=扩哪个分支+预算/reward=发现质量），落进 learning to search / metareasoning 传统。OPE（off-policy evaluation，属 offline RL）：用已记录轨迹评估未跑过的策略，经典方法需 importance sampling 修正随机转移（IS/WIS/DR/FQE，偏差-方差权衡）；Dream-RSI 是其退化特例——确定性转移免 IS、零估计误差、只剩 coverage 约束（对应 offline RL 的 OOD action，CQL/IQL 用悲观主义处理）。母题："采样太贵所以离线复用已有轨迹"在权重层与搜索策略层是同一件事——PPO ratio+clip 就是 off-policy 修正、GRPO 组内复用同理、agent-lightning/verl 的存在动机一字不差，区别只在优化对象（模型权重 vs 搜索策略代码）。（论文初读，replay objective/防作弊机制未精读，置信度留低）

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 315ad99b
