---
title: "外层 Harness 框架 Skill 化收敛——复杂度没有消失，而是沉到宿主与模型两端"
id: harness-engineering-c18
tags:
  - wiki
  - claim
---

### Claim: 外层 Harness 框架 Skill 化收敛——复杂度没有消失，而是沉到宿主与模型两端
- **ID**：harness-engineering-c18
- **关于**：[[harness-engineering]]、[[agent-harness]]、[[skill-pattern]]
- **关于关系**：[[harness-engineering]] `uses` [[skill-pattern]]
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[obra/superpowers](https://github.com/obra/superpowers)｜官方仓库
  - 推断｜2026-08-20｜支持｜[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **复核**：2026-11-22 确认——依据：[obra/superpowers](https://github.com/obra/superpowers) 当前 v7.0.2（2026-11-03）：顶层无 agents/、commands/，skills/ 15 个，hooks/ 只剩 session-start 与 hooks 配置——收敛趋势延续

> Superpowers 三版本目录实证（5.0.2 有 agents/commands/hooks 全家桶 → 6.3.0 只剩 14 个 skill + 1 个极简 SessionStart bootstrap hook），GSD/gstack 同步瘦身。四个收敛原因：① 宿主把基础设施内置了（subagent 体系/plan mode/任务列表/原生 hooks/session 持久化），插件再自带就是在 50 万行内层 Harness 上重复建设；② 模型变强后流程挟持的成本收益倒挂；③ skill 是唯一跨 harness 可移植载体（归口 [[harness-portability-spectrum]]）；④ 纯文本维护成本低一个量级。收敛后三层分工：方法论层（插件=纯 skill）/ 基础设施层（宿主 harness）/ 能力层（模型）。**"变简单"是表象，实质是职责归位**——框架竞争维度从"机制精巧"变成"方法论文本质量"（Superpowers 用 eval campaign 微测试每段文字存废）。选型视角随之更新：过去看机制是否完备，现在看 skill 文本质量与实证方法。用户侧值得亲手维护的只剩三类：领域角色 agent（独有领域知识）、安全 hook（独有安全边界）、方法论 skill（工作流偏好）；深嵌套刻意受限（两层半），角色扮演式流水线（BMAD）按机制需求译成扁平星型而非照搬组织树。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8d15934b
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→harness-engineering `uses` skill-pattern｜不变｜边 Claim 归位：论断说明 [[harness-engineering]] `uses` [[skill-pattern]]（2026-12-25 用户确认按预判写回）｜校验 2eb26965
