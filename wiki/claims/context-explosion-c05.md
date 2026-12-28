---
title: "所有框架共享错误假设 context = state"
id: context-explosion-c05
tags:
  - wiki
  - claim
---

### Claim: 所有框架共享错误假设 context = state
- **ID**：context-explosion-c05
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：outdated
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
  - 官方文档｜2026-12-28｜反对｜[GSD Core README](https://github.com/open-gsd/gsd-core)｜原句：running all heavy research, planning, and execution work in fresh-context subagents while keeping your main session lean；structured artifacts like STATE.md and CONTEXT.md survive session boundaries
- **复核**：2026-12-28 退役——依据：[GSD Core README](https://github.com/open-gsd/gsd-core)

> 正确做法应是 state 外部存储 + context 按需投影（projection）。


> **退役说明（2026-12-28）**：GSD 原仓库已归档、以 GSD Core 继续，后者把重活放进全新上下文的 subagent、用 STATE.md / CONTEXT.md 跨会话保存状态，已经是"state 外存 + context 按需投影"，"所有框架都把 context 当 state"不再成立。正确做法这层意思见 [[context-projection]]；GSD 一侧剩下的问题（主协调会话上下文增长）见 [[context-explosion-c02]]。Superpowers、OpenSpec 本轮未单独核对。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b4f49b7d
- 2026-12-28 11:25｜/revalidate｜最近更新 2026-04-13→2026-12-28；复核 2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/…→2026-12-28 退役——依据：[GSD Core README](htt…；新增证据 官方文档/反对；引文改写｜状态 stale→outdated｜退役：GSD 已归档转为 GSD Core，重活在全新上下文的 subagent 里跑、STATE.md / CONTEXT.md 跨会话保存，正是 state 外存加按需投影，"所有框架"不再成立｜校验 b900fcf0
