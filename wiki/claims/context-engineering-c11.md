---
title: "上下文能填满不代表应该填满——长会话有两种失败：上下文耗尽丢掉进度、模型高估完成度提前收工；对策是分层加载、按工作区裁剪 MCP、把插件开关当上下文开关"
id: context-engineering-c11
tags:
  - wiki
  - claim
---

### Claim: 上下文能填满不代表应该填满——长会话有两种失败：上下文耗尽丢掉进度、模型高估完成度提前收工；对策是分层加载、按工作区裁剪 MCP、把插件开关当上下文开关
- **ID**：context-engineering-c11
- **关于**：[[context-engineering]]、[[model-context-protocol]]
- **关于关系**：[[context-engineering]] `uses` [[model-context-protocol]]
- **来源**：[[Agentic-Engineering：质量与成本一体化]]
- **首次出现**：2026-05-31
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-31｜支持｜[[Agentic-Engineering：质量与成本一体化]]

> 原因是注意力不均：模型偏向上下文开头和结尾，中间的信息容易丢；用量超过一半后更偏向末尾，早期指令被"忘掉"。"提前宣布完成"的根因是没有外部验证纠正模型对完成度的高估。对策有三类：一是分层加载——系统指令始终加载、项目指令打开项目时加载、skill 按关键词触发、MCP 工具首次调用时动态发现；二是按工作区裁剪 MCP，文中案例从 15 个 server、187 个工具、每个任务约 26.5 万 token 降到 3 个 server、50 个工具、约 7.5 万 token，schema 开销少 72%（后端不需要设计稿工具，前端不需要数据库 schema）；三是插件的启用与禁用就是上下文开关，禁用后其中的 skill、MCP、hooks、agents 都不进上下文。数字是文中引用的案例，不是我自己的测量。与 [[mcp-vs-cli]] 里"tool search 延迟加载缓解了膨胀"是同一问题的两种解法。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dead3ed5
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→context-engineering `uses` model-contex…｜不变｜边 Claim 归位：论断说明 [[context-engineering]] `uses` [[model-context-protocol]]（2026-12-25 用户确认按预判写回）｜校验 52ded17a
