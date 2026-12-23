---
title: "必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义"
id: gsd-five-step-workflow-c02
tags:
  - wiki
  - claim
---

### Claim: 必须用 CLAUDE.md 声明式路由消除 skill 匹配歧义
- **ID**：gsd-five-step-workflow-c02
- **关于**：[[gsd-five-step-workflow]]、[[three-layer-plugin-architecture]]
- **来源**：[[Vibe-Coding系列09：开源框架融合实践|Vibe Coding系列09]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列09：开源框架融合实践|Vibe Coding系列09]]
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/skills（路由表有效性属作者实践](https://code.claude.com/docs/en/skills（路由表有效性属作者实践)
- **复核**：2026-12-13 待定——依据：库内较新的 [[Vibe-Coding系列14：Harness框架的Skill化收敛]] 讲触发路径时，把确定性入口归于 slash command（“命令即路由，不靠模型猜”），自然语言触发靠 agent 的 `description` 自动匹配，没有直接验证“CLAUDE.md 路由表消除 skill 匹配歧义”；仍无独立实测。连续两轮待定，建议裁决

> Claude Code 遇到泛指令时按路由表查表执行而非随机匹配。

> 2026-12-23 合并重复 Claim：three-layer-plugin-architecture-c04 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 stale→active｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 68ab8dff
- 2026-12-23 13:07｜Claude Code（合并重复）｜关于 [[gsd-five-step-workflow]]→[[gsd-five-step-workflow]]、[[three-laye…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 ce15fe25
