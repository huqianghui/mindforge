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
- **最近更新**：2026-10-24
- **置信度**：0.8
- **状态**：active

> v0.9 消息：`createSurface`（强制 `catalogId`）、`updateComponents`、`updateDataModel`、`deleteSurface`，回传 `action`；v0.8 消息名完全不同（`beginRendering`、`surfaceUpdate`、`userAction`），不同版本示例不能混用。组件以邻接表形式下发，可逐个流式、局部更新而不必重发整棵树；用户输入只改本地 Data Model、不触发网络请求，直到 action 触发时 `context` 按 path 取值发回。Top 10 柱状图案例里"只看上海团队"只需再发 `updateDataModel`，图表就地刷新；排序切换这类纯展示交互留在前端，不必绕回 Agent。
