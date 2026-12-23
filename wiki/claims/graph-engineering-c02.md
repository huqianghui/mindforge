---
title: "与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到零，图的生命周期从项目级缩到任务级"
id: graph-engineering-c02
tags:
  - wiki
  - claim
---

### Claim: 与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到零，图的生命周期从项目级缩到任务级
- **ID**：graph-engineering-c02
- **关于**：[[graph-engineering]]、[[agent-framework]]
- **关于关系**：[[graph-engineering]] `contrasts` [[agent-framework]]；[[agent-framework]] `contrasts` [[graph-engineering]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-07｜支持｜[[Graph-Engineering的三重含义]]
- **复核**：2026-11-07 待定——依据：Steinberger 推文、词源与 Claude dynamic workflows 等本轮未查到官方来源

> LangGraph 时代的图是开发者在设计时手写、编译、部署的静态持久图——图是软件资产，进版本库上生产。新范式的图是**模型在运行时针对当前任务现写的一次性编排脚本**：graph-max 技巧（Alex Kotliarskyi，2026-07-22——纸上画张工作流草图发给 Codex "写个 code mode 脚本实现并运行"，没有第三步）；Claude Code dynamic workflows（模型现写 JavaScript 编排脚本，运行时确定性执行）。不是图的表达能力变强了，而是画图的成本坍缩到接近零，图从"软件资产"变成"随用随弃的中间产物"。定位判据（Anthropic 文档与社区共识）：普通 session 处理小而顺序的任务，subagent 提供几个独立视角，**当编排本身需要可重复时才用 workflow**。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d738a35b
