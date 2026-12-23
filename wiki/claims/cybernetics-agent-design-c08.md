---
title: "Cybernetics 与 Kubernetes 同出\"舵手\"，Harness 出自\"马具\"——前者讲调节一个可观测的系统，后者讲利用一股不完全可控的力量；所以 harness 是柔性控制，要多层防线叠加"
id: cybernetics-agent-design-c08
tags:
  - wiki
  - claim
---

### Claim: Cybernetics 与 Kubernetes 同出"舵手"，Harness 出自"马具"——前者讲调节一个可观测的系统，后者讲利用一股不完全可控的力量；所以 harness 是柔性控制，要多层防线叠加
- **ID**：cybernetics-agent-design-c08
- **关于**：[[cybernetics-agent-design]]、[[agent-harness]]
- **关于关系**：[[cybernetics-agent-design]] `grounds` [[agent-harness]]
- **来源**：[[控制论相关概念澄清]]
- **首次出现**：2026-04-17
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-17｜支持｜[[控制论相关概念澄清]]

> Cybernetics 和 Kubernetes 共享古希腊词根 κυβερνήτης（舵手），核心隐喻是"在复杂环境中保持航向"，不是控制世界。Kubernetes 可以看作控制论在软件工程里的实现形态：controller 是"观察当前状态 → 对比目标状态 → 调整"的反馈闭环，声明式 API（如 `replicas: 3`）是"设定约束 + 反馈调节"而不是直接操作，自愈是稳态维持（homeostasis）。Harness 的本义是给马套上装备拉车，引申为把已有的力量利用起来，前提是系统可以不理解但要能用。两者在 agent 工程里的差别：经典控制面对确定性系统、控制回路可靠、精确纠偏；harness 面对概率性的模型、反馈不稳定，只能"限制 + 引导 + 利用"。因为每一层（prompt、tool、eval、retry、memory、guardrails）都不是 100% 可靠，才需要多层叠加达到工程可用的稳定性。Kubernetes 一侧的具体机制见 [[reconciliation-loop]]。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fc474382
