---
title: "RLCD 当前的参照物是前沿模型的概率分布而非真实结果——数学上接近软标签蒸馏，Jev 精确继承 teacher 的校准或偏差"
id: confidence-calibration-c02
tags:
  - wiki
  - claim
---

### Claim: RLCD 当前的参照物是前沿模型的概率分布而非真实结果——数学上接近软标签蒸馏，Jev 精确继承 teacher 的校准或偏差
- **ID**：confidence-calibration-c02
- **关于**：[[confidence-calibration]]、[[system-one-model]]
- **关于关系**：[[system-one-model]] `uses` [[confidence-calibration]]
- **来源**：[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-27｜支持｜[[TypeSafe-Jev：可校准的决策原语]]

> TypeSafe 公开做法：假设 workflow 本身正确，用最大最贵的外部前沿模型（公开提到 GPT-6 Astra 与 Claude Fable 5.1）对同一问题给出的概率取平均作 reference，训练 Jev 逼近 reference 而不是输出 cancellation=0.99。所以 RLCD 学到的是"对这类 workflow 决策，什么分布与高质量参考判断一致"，没学到"宇宙真理"：它解决"模型的不确定性是否有意义"，没解决"这个决策本身是否正确"——参考分布错了，Jev 会校准地跟着错；TypeSafe 自己承认 benchmark 因此偏向 OpenAI/Anthropic 模型。不直接用真实结果的两个原因：① 覆盖——问题由调用方运行时定义任意 schema，不可能事先有带结果标注，前沿模型是唯一能对任意问题给分布的信号源；② 单硬标签给不出概率，前沿模型的分布替代了"对大量相似样本求频率"那一步。Jev 独立输出的 confidence 训练目标未公开，合理推断类似 selective prediction（预测"这次答案与参考一致的概率"），同样以参考分布为准。RLCD 与 RLHF 的区别在问的问题（RLHF 问 A/B 哪个好不问概率；RLCD 只问概率）；与 RLVR 的区别在信号来源（RLVR 要可执行验证器，RLCD 只要可信参考分布——覆盖更宽、正确性保证更弱）。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 04cda6c7
