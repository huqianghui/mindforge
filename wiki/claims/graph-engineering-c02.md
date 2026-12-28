---
title: "与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到接近零，图默认是任务级的，值得复用的再存下来"
id: graph-engineering-c02
tags:
  - wiki
  - claim
---

### Claim: 与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到接近零，图默认是任务级的，值得复用的再存下来
- **ID**：graph-engineering-c02
- **关于**：[[graph-engineering]]、[[agent-framework]]
- **关于关系**：[[agent-framework]] `contrasts` [[graph-engineering]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-07｜支持｜[[Graph-Engineering的三重含义]]
  - 官方文档｜2026-12-28｜支持｜[Dynamic workflows](https://code.claude.com/docs/en/workflows)｜Claude writes the script for the task you describe, and a runtime executes it in the background
  - 官方文档｜2026-12-28｜限定｜[Dynamic workflows](https://code.claude.com/docs/en/workflows)｜脚本可存为 .claude/workflows/ 命令随仓库共享或打进插件分发；触发判据是"需要比一个对话更多的 agent"或"想把编排固化为可读可重跑的脚本"
- **复核**：2026-12-28 修订——依据：[Dynamic workflows](https://code.claude.com/docs/en/workflows)

> **原论断**：与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到零，图的生命周期从项目级缩到任务级
>
> **修订说明（2026-12-28 修订）**：原来说图是随用随弃、判据是"编排需要可重复"；官方文档显示 workflow 可保存复用，触发判据是规模与"计划放进代码"，故收窄。
>
> 以下为原记录：
>
> LangGraph 时代的图是开发者在设计时手写、编译、部署的静态持久图——图是软件资产，进版本库上生产。新范式的图是**模型在运行时针对当前任务现写的一次性编排脚本**：graph-max 技巧（Alex Kotliarskyi，2026-07-22——纸上画张工作流草图发给 Codex "写个 code mode 脚本实现并运行"，没有第三步）；Claude Code dynamic workflows（模型按任务现写编排脚本，由运行时在后台执行；官方文档称这是把计划从对话移进代码，脚本里的循环、分支和中间结果不进模型上下文；跑得满意的脚本还能存成命令，随仓库共享或随插件分发）。不是图的表达能力变强了，而是画图的成本坍缩到接近零，图的默认形态从"软件资产"变成"按任务现写的中间产物"，其中值得复用的可以存下来，重新回到资产的位置。定位判据（Anthropic 文档）：区别在谁持有计划——subagent、skill 由 Claude 逐轮决定下一步，workflow 由脚本决定；任务需要比一个对话更多的 agent，或希望把编排固化成可读可重跑的脚本时，才用 workflow。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d738a35b
- 2026-12-28 16:40｜/revalidate｜论断 与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍…→与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍…；最近更新 2026-08-16→2026-12-28；复核 2026-11-07 待定——依据：Steinberger 推文、词源与 Cl…→2026-12-28 修订——依据：[Dynamic workflows](h…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Claude Code 官方文档确认"Claude 为任务现写脚本、运行时执行"，作者变成模型成立；但文档把 workflow 定位为"计划放进代码、可保存复用"，且触发判据是规模而非"可重复"，"随用随弃""仅任务级"需收窄。｜校验 192a217b
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 graph-engineering `contrasts` agent-fra…→agent-framework `contrasts` graph-engin…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 4954e63e
