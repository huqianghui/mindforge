---
title: "最大瓶颈在 rollout 而非训练，理想态是 rollout/training overlap"
id: verl-c04
tags:
  - wiki
  - claim
---

### Claim: 最大瓶颈在 rollout 而非训练，理想态是 rollout/training overlap
- **ID**：verl-c04
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[verl.readthedocs.io/en/latest/blog/v0.7.html](https://verl.readthedocs.io/en/latest/blog/v0.7.html)｜verl 官方文档站
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：verl rollout 瓶颈 overlap；verl v0.7/v0.8 路线（fully async、one-step-off）与之一致 https://verl.readthedocs.io/en/latest/blog/v0.7.html

> 经验上 rollout 占 80~90% 时间，training 次要。优化重点是 rollout 是否异步、是否批处理、是否用 vLLM serving；理想状态是"生成第 n+1 批轨迹"与"训练第 n 批"并行（VERL 强项）。三个健康指标：GPU 利用率（rollout/training 是否互相空转）、rollout 吞吐（trajectory/sec）、reward 稳定性（variance 是否发散）。两个典型坑：工具延迟（需 caching/async/mock env）与 reward 设计（Agent 场景 reward 极难设计，重要性甚至高于算法本身）。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8e4428c5
