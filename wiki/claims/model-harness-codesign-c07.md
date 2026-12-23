---
title: "多 agent 编排的路线对垒是\"显式图 vs 隐式图\"——图的运维才是护城河，历史经验站在显式一边"
id: model-harness-codesign-c07
tags:
  - wiki
  - claim
---

### Claim: 多 agent 编排的路线对垒是"显式图 vs 隐式图"——图的运维才是护城河，历史经验站在显式一边
- **ID**：model-harness-codesign-c07
- **关于**：[[model-harness-codesign]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows)
  - 官方文档｜2026-11-24｜支持｜[Multi-agent | OpenAI API](https://developers.openai.com/api/docs/guides/responses-multi-agent)
  - 推断｜2026-08-07｜支持｜[[Graph-Engineering的三重含义]]
- **复核**：2026-11-24 确认——依据：[Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows)（脚本落盘、可编辑重跑、可暂停续跑，脚本内禁用 `Date.now()` / `Math.random()` 以保证重跑时重复同样的 `agent()` 调用）；[Multi-agent | OpenAI API](https://developers.openai.com/api/docs/guides/responses-multi-agent)（multi-agent 已成为 Responses API 托管能力，`agent_message` 以加密内容传递，指南写明"需要固定、确定性执行图"时不适用）；两份都是官方一手文档，置信度 +0.1

> 两家第一方 harness 在多 agent 编排上路线截然相反：**Claude Code dynamic workflows 走显式图**——模型现写 JavaScript 编排脚本由运行时确定性执行，脚本可检查、可 git 提交、可重跑、可断点 resume，人能看到、改、重放整张图；**Codex Multi-agent V2 走隐式图**——图存在于运行时动态委派中（Symphony 规范："给 agent 目标而非严格转移"），且 2026-07 OpenAI 把 agent 间指令**加密**，本地 rollout 历史、trace、父侧审计面全部失去人类可读文本（The Register 报道）。上一轮框架竞争的教训直接适用：AutoGen vs LangGraph 的胜负手不在图的表达力（都能表达），而在生产运行时——LangGraph 赢在 durable execution、类型化状态、human-in-the-loop、可观测性四件与"图"无关的事。**图好画，图的运维才是护城河**；Codex V2 的加密恰在牺牲上一轮的获胜要素，是其战略风险。另一共同新特征：图的作者从开发者变成模型本身（graph-max 技巧、模型现写编排脚本），图从"软件资产"变成"随用随弃的中间产物"——画图成本坍缩到接近零，生命周期从项目级缩到任务级。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c60f772f
