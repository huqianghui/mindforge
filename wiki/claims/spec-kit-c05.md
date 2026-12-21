---
title: "Scope 粒度——一个 User Value 一个 Spec，Task 约等于可独立提 PR 单元"
id: spec-kit-c05
tags:
  - wiki
  - claim
---

### Claim: Scope 粒度——一个 User Value 一个 Spec，Task 约等于可独立提 PR 单元
- **ID**：spec-kit-c05
- **关于**：[[spec-kit]]
- **来源**：[[Spec-Kit系列01：整体认识]]
- **首次出现**：2026-07-20
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者给出的粒度经验值（20~80 tasks），库内无矛盾；非产品事实

> Spec 的粒度锚点是"一个用户价值"（经验值 20~80 个 tasks）；太大则 clarify/analyze 阶段失控，太小则流程开销大于收益。Task 粒度锚点是"可独立提 PR 的单元"，这直接决定了 taskstoissues 多 Agent 分发的可行性。
