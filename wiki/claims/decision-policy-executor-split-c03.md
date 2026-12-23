---
title: "把\"任务需求\"与\"型号选择\"拆成两个问题是设计里最重要的一步——不确定不再等于最强兜底"
id: decision-policy-executor-split-c03
tags:
  - wiki
  - claim
---

### Claim: 把"任务需求"与"型号选择"拆成两个问题是设计里最重要的一步——不确定不再等于最强兜底
- **ID**：decision-policy-executor-split-c03
- **关于**：[[decision-policy-executor-split]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-27｜支持｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]

> 早期版本只问"选哪个模型"，Jev 返回 uncertain 时代码直接用最强模型兜底，一句 "hello, who are you" 也落到 Astra。拆开后"选不准型号"与"任务很难"是两件事：前者按需求（simple/standard/demanding/unknown）分层兜底，后者才需要最强模型。四个问题互相不可见：execution Choice（28 组合 + uncertain，主判断）/ 任务需求 Choice（分层兜底依据）/ 高风险 Noul（只影响选模不授予权限）/ 能力缺口 Noul（已有绑定时是否值得升级的证据）。confidence 是分类的确定程度，不是选中模型的完成率。（已实现、离线 62 项测试通过、归档时共享服务仍是旧版本，"已实现未启用"）

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 779cea15
