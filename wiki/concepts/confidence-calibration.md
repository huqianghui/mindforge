---
title: "置信度校准（Confidence Calibration）"
created: "2026-09-28"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - evaluation
  - decision-model
  - finops
aliases:
  - "calibration"
  - "校准"
  - "RLCD"
  - "Reinforcement Learning for Calibrated Decisions"
  - "可靠性表"
  - "reliability diagram"
related:
  - "[[system-one-model]]"
  - "[[cost-per-task]]"
  - "[[harness-quality-gate]]"
  - "[[generation-evaluation-separation]]"
  - "[[reinforcement-learning]]"
---

# 置信度校准（Confidence Calibration）

## 摘要

校准回答的问题是：**模型说 0.9 时，是否真的大约九成对**。它不是模型对自己的一种感觉，而是一种**统计关系**——必须相对于某个"结果"来定义，在整个样本分布上才出现（单条样本上模型永远不知道自己对不对）。工程上用可靠性表（按 confidence 分桶，看每桶实际正确率是否与桶中心一致）来检验；训练上用 proper scoring rule（log loss、Brier score）对大量样本优化——数学上最小化这类损失的唯一办法就是报告真实概率，报 0.99 而实际九成对会被惩罚。传统机器学习的 temperature scaling / Platt scaling / isotonic regression 是针对固定任务固定数据集的事后校准；LLM 的 next-token logit 从未被当作决策概率训练过，且 RLHF 已知会破坏校准（GPT-4 技术报告），让 LLM 在 JSON 里写一个 `"confidence": 0.97` 没有任何训练目标约束它与正确率对应。

校准之所以进入 agent 与 FinOps 讨论，是因为它把 [[cost-per-task]] 公式的第二项"人工验证成本"再拆了一层：一个模型 95% 正确却说不出哪 5% 错，人只能复核 100%；若能可靠标出低置信部分，验证成本降到"复核被标记的 5% 加抽检"，迁栏阈值随之更容易满足。TypeSafe 的 RLCD（Reinforcement Learning for Calibrated Decisions）把校准作为训练目标内建进 [[system-one-model]]，但其参照物是前沿模型的概率分布而非真实结果——所以校准永远是**相对某个参照物**成立，"参照物是否为真"留给拥有结果标签的使用方，这就是企业侧必须做第二层校准的原因。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[confidence-calibration-c01]] 校准是相对参照物的统计性质——proper scoring rule 在群体上让"报告真实概率"成为唯一最优，单条样本上不存在"自信"（待验证 · active）
- [[confidence-calibration-c02]] RLCD 当前的参照物是前沿模型的概率分布而非真实结果——数学上接近软标签蒸馏，Jev 精确继承 teacher 的校准或偏差（待验证 · active）
- [[confidence-calibration-c03]] probability 与 confidence 是两个量——分布可以很尖但 confidence 很低；后者让"不知道自己不知道却继续执行"第一次有可读信号（待验证 · active）
- [[confidence-calibration-c04]] 企业落地是两层校准加一层业务策略——模型层校准（RLCD）不能替代应用层校准；阈值从可靠性表反推并带上错误成本（待验证 · active）
- [[confidence-calibration-c05]] 验证 → 校准 → 后训练顺序不能反；bad-case 挖掘而非全量塞数据；企业自己的"决策 + 结果"标签可构造比前沿共识更好的 RLCD 信号（待验证 · active）
- [[confidence-calibration-c06]] 校准把 FinOps 人工验证项从"复核 100%"降到"复核被标记部分加抽检"——是成功率之外评估环节应追踪的第二个模型侧指标（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[harness-quality-gate-c04]] 质量门禁延伸到运行时决策门控——"该不该执行"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本（待验证 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[cost-per-task]]：[[confidence-calibration-c04]]、[[harness-quality-gate-c04]]
- 本页 `grounds` [[harness-quality-gate]]：[[harness-quality-gate-c04]]
- [[system-one-model]] `uses` 本页：[[confidence-calibration-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-09-28：建页。触发：Jev 文深度定义（2.4 节校准参照物、3.2 可靠性表、四节两层校准）+ FinOps 系列 02/03 以"置信度校准降低验证成本"为机制引用 + Computer Use 系列八实践中"confidence 不是正确率、阈值未校准"的边界——四篇跨 product / Notes/FinOps / Notes/AI 三个目录。RLCD 不独立建页，作本页与 [[system-one-model]] 的别名与 Claims（单一供应商训练目标，机制归校准）。
- 与 [[llm-as-a-judge]] 的"Human 校准锚点"、[[reward-design-three-inputs]] 的"盲选校准 ≥85% 一致率"是同族：那两处校准的对象是评估器与人的一致性，本页校准的对象是模型自报置信度与真实正确率的一致性。

## 关联概念

- [[cost-per-task]] — `grounds` 校准是"人工验证成本"项能从复核 100% 降到复核被标记部分的机制，直接改变迁栏阈值的可达性
- [[harness-quality-gate]] — `grounds` 门控阈值只有在校准成立时才是有意义的信号；阈值策略至少三个输入（校准后概率、错误成本、复核成本）

## 来源日记

- [[2026-09-26-周六]] — FinOps 系列 02 补充 TypeSafe 演讲出处与"95% 正确但说不出哪 5%"→校准降低验证成本机制
- [[2026-09-27-周日]] — 主任务"熟悉和使用 Jev 模型"：TypeSafe Jev 文成文（RLCD 参照物、两层校准、验证→校准→后训练顺序）
- [[TypeSafe-Jev：可校准的决策原语]] — 第二节 RLCD 三对照与 2.4 校准参照物、第三节可靠性表、第四节企业两层校准
- [[FinOps系列02：数据飞轮与RSI]] — 第五节校准进入 FinOps 账本的方式
- [[FinOps系列03：落地提纲]] — 置信度校准待核实项与 verify_minutes 分记
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — confidence 门控实测形态与"阈值未校准"边界

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 confidence-calibration `extends` generation-evaluation-separation；去掉关系 confidence-calibration `extends` reinforcement-learning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 20f9a992
