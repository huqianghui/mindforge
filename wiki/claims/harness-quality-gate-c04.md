---
title: "质量门禁延伸到运行时决策门控——\"该不该执行\"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本"
id: harness-quality-gate-c04
tags:
  - wiki
  - claim
---

### Claim: 质量门禁延伸到运行时决策门控——"该不该执行"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本
- **ID**：harness-quality-gate-c04
- **关于**：[[harness-quality-gate]]、[[confidence-calibration]]、[[cost-per-task]]
- **关于关系**：[[confidence-calibration]] `grounds` [[harness-quality-gate]]；[[confidence-calibration]] `grounds` [[cost-per-task]]
- **来源**：[[TypeSafe-Jev：可校准的决策原语]]、[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-27｜支持｜[[TypeSafe-Jev：可校准的决策原语]]
  - 推断｜2026-09-27｜支持｜[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]

> 本页此前三条 Claims 都是开发期静态门禁（Lint → 架构约束 → 模块化 → AI Review）。Jev 文把同一"生成与门控分离"思路搬到运行时：生成归 LLM，判断该不该执行归一个专门决策层（[[system-one-model]]），交接点是 confidence 阈值。阈值不能拍脑袋：`if confidence >= 0.98` 的 0.98 要从可靠性表反推（[[confidence-calibration]]），且同一个 0.99 自动推荐 FAQ 够用、自动删生产库不行——所以门控策略 = f(校准后概率, 错误成本, 人工复核成本)，这正是 [[cost-per-task]] 迁栏阈值在单条决策上的形态：AUTO / REVIEW / HUMAN 三档。实践形态（Computer Use 系列八）：执行器入口限制步数与时长、低置信度交回、验收器独立给 `verified_success` 而不直接接受模型 DONE、有 stakes 动作一律人工确认——门禁的通过/失败标准从"代码是否合规"扩展到"这次判断是否值得放行"。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 70c8ad9f
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 confidence-calibration `grounds` harnes…→confidence-calibration `grounds` harnes…｜不变｜补「关于关系」：这条 Claim 说明了 confidence-calibration grounds cost-per-task｜校验 c7896aaa
