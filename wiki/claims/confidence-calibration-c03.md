---
title: "probability 与 confidence 是两个量——分布可以很尖但 confidence 很低；后者让\"不知道自己不知道却继续执行\"第一次有可读信号"
id: confidence-calibration-c03
tags:
  - wiki
  - claim
---

### Claim: probability 与 confidence 是两个量——分布可以很尖但 confidence 很低；后者让"不知道自己不知道却继续执行"第一次有可读信号
- **ID**：confidence-calibration-c03
- **关于**：[[confidence-calibration]]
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
- **支持**：[[confidence-calibration-c04]] — min_confidence 未用结果标签校准，正是应用层校准缺位的实例

> probability 回答"在这个答案空间里各选项的相对可能性"，confidence 回答"我对这次判断整体有多确定"。Case A：cancel 0.95 / confidence 0.97 → 明确；Case B：cancel 0.55, refund 0.40 / confidence 0.42 → 模型在说不确定。输入本身模糊或超出训练分布时分布可以尖而 confidence 低。Workflow 需要的正是第二个量。实践佐证（Computer Use 系列八）：Jev 单步返回 `choice: a0, confidence 0.96, probabilities {a0 0.97, a2 0.02, …}`，可按 confidence 做门控与交回；但该文同时明确 "confidence 不是正确率，`min_confidence: 0.4` 是拍脑袋值，尚未用结果标签校准"——正是本页下一条 Claim 所说的应用层校准缺位。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 27e2a936
