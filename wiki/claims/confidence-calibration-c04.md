---
title: "企业落地是两层校准加一层业务策略——模型层校准（RLCD）不能替代应用层校准；阈值从可靠性表反推并带上错误成本"
id: confidence-calibration-c04
tags:
  - wiki
  - claim
---

### Claim: 企业落地是两层校准加一层业务策略——模型层校准（RLCD）不能替代应用层校准；阈值从可靠性表反推并带上错误成本
- **ID**：confidence-calibration-c04
- **关于**：[[confidence-calibration]]、[[cost-per-task]]
- **关于关系**：[[confidence-calibration]] `grounds` [[cost-per-task]]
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

> 绝不能从"Jev 说 0.97"跳到"生产是安全的"。可靠性表示例：0.90~1.00 桶 20,000 样本实际正确率 94% 是校准；同桶实际 71% 是严重过度自信，阈值 0.95 自动执行会大量出错——只有前者成立 confidence 才有资格作自动化阈值信号。验证校准的前提是**结果标签**：七字段 `input · prediction · confidence · calibrated probability · decision · human override · final outcome`，只有预测没有结果的历史只能观察模型行为不能验证校准（与 [[cost-per-task]] 的任务级七字段是同一套东西的两面：那边算成本，这边算校准）。阈值 `if confidence >= 0.98` 里的 0.98 从可靠性表反推，且策略函数至少三个输入——校准后概率、错误成本、人工复核成本（同一个 0.99，自动推荐 FAQ 够用，自动删生产库不行）——这是 FinOps 迁栏阈值在单条决策上的形态。校准函数应条件化 `P(correct | task, confidence, customer_segment, state)`（同样 0.95：意图识别 97% 对、欺诈判断 89%、法律风险 71%），并需持续监测漂移与定期重校准（2025 客群验证过的 0.95 不保证 2026 新客群成立）——做到位已接近一个 AI 控制平面。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7fdf245f
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→confidence-calibration `grounds` cost-p…｜不变｜补「关于关系」：这条 Claim 说明了 confidence-calibration grounds cost-per-task｜校验 71105d1e
