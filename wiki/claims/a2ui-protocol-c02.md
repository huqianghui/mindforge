---
title: "结构与数据分离——组件扁平列表 + id 引用便于流式与局部更新，Data Model 改动只发数据不动结构"
id: a2ui-protocol-c02
tags:
  - wiki
  - claim
---

### Claim: 结构与数据分离——组件扁平列表 + id 引用便于流式与局部更新，Data Model 改动只发数据不动结构
- **ID**：a2ui-protocol-c02
- **关于**：[[a2ui-protocol]]
- **来源**：[[A2UI协议解析]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 规范｜2026-10-20｜支持｜[A2UI Protocol v0.9](https://a2ui.org/specification/v0.9-a2ui)
  - 规范｜2026-12-27｜支持｜[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)｜updateComponents 仍是“flat list … adjacency list”；updateDataModel 单独更新数据
  - 规范｜2026-12-27｜支持｜[A2UI v1.0 Evolution Guide](https://a2ui.org/specification/v1.0-evolution-guide/)｜catalogId 在 createSurface 上保留为可选默认值；组件与初始数据可直接放进 createSurface；新增双向函数调用消息
- **复核**：2026-12-27 修订（细节）——依据：[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)、[A2UI v1.0 Evolution Guide](https://a2ui.org/specification/v1.0-evolution-guide/)；补 v1.0 的消息变化，结构与数据分离的判断不变

> v0.9 消息：`createSurface`（强制 `catalogId`）、`updateComponents`、`updateDataModel`、`deleteSurface`，回传 `action`；v0.8 消息名完全不同（`beginRendering`、`surfaceUpdate`、`userAction`），不同版本示例不能混用。当前版本 v1.0（2026-12 标为 Current）保留这四条消息，`createSurface` 的 `catalogId` 改为可选、作为该 Surface 的默认 Catalog，并允许一条消息带上组件和初始数据，另加 `callRendererFunction` / `callAgentFunction` 双向函数调用；组件仍是扁平列表加 id 引用。组件以邻接表形式下发，可逐个流式、局部更新而不必重发整棵树；用户输入只改本地 Data Model、不触发网络请求，直到 action 触发时 `context` 按 path 取值发回。Top 10 柱状图案例里"只看上海团队"只需再发 `updateDataModel`，图表就地刷新；排序切换这类纯展示交互留在前端，不必绕回 Agent。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7fc1923e
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 修订（细节）——依据：[A2UI Protocol v1…；新增证据 规范/支持、规范/支持；引文改写｜状态 stale→active｜修订（细节）：按官方规范与文档复核（2026-12-27）｜校验 e15fe39e
