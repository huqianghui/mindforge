---
title: "FinOps 域实例：ROI 站在接收方算——\"成功\"由接收方判定不由生成方；评估门控独立于优化目标是内圈 RSI 的刹车；决策层可用不生成文本的模型来做"
id: generation-evaluation-separation-c13
tags:
  - wiki
  - claim
---

### Claim: FinOps 域实例：ROI 站在接收方算——"成功"由接收方判定不由生成方；评估门控独立于优化目标是内圈 RSI 的刹车；决策层可用不生成文本的模型来做
- **ID**：generation-evaluation-separation-c13
- **关于**：[[generation-evaluation-separation]]、[[cost-per-task]]、[[recursive-self-improvement]]
- **关于关系**：[[generation-evaluation-separation]] `grounds` [[cost-per-task]]；[[cost-per-task]] `extends` [[generation-evaluation-separation]]；[[recursive-self-improvement]] `constrains` [[generation-evaluation-separation]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]、[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]
  - 推断｜2026-09-26｜支持｜[[TypeSafe-Jev：可校准的决策原语]]

> 三条同源的新实例：① 度量侧——生产方看"返回结果没报错 token 少"即完成，接收方看"能否直接用、改的时间是否比自己写还长"才是完成，slop 站生产方最便宜站接收方价值为负，所以 [[cost-per-task]] 的 success 字段由接收方判定，验收口径与优化口径分开（两本账）；② 优化侧——cost per task 直接当 RSI 目标会 Goodhart（省钱但降质：少验证、缩输出、模糊情况直接宣告完成，错误暴露有延迟），判分的评估器不能与被优化策略共享目标函数，"监控、评估"不是成本中心而是内圈可以安全加速的前提（[[data-flywheel]]）；③ 模型侧——TypeSafe Jev 把"该不该执行"交给只返回 typed decision + confidence 的 [[system-one-model]]，生成归 LLM、判断归专门决策层，这是分离原则从流程/角色层下沉到模型层的第一个产品化实例；且校准要两层——模型层（供给方 RLCD）与应用层（使用方用自己的结果标签），跳过后者就是把 0.97 当安全承诺。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 91501c15
