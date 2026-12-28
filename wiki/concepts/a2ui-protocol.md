---
title: "A2UI Protocol"
created: "2026-10-24"
updated: "2026-12-27"
tags:
  - wiki
  - concept
  - agent
  - protocol
  - generative-ui
aliases:
  - "A2UI 协议"
  - "A2UI"
  - "Agent-to-User Interface"
  - "声明式 Generative UI"
related:
  - "[[agent-protocol-stack]]"
  - "[[ag-ui-protocol]]"
  - "[[a2a-protocol]]"
  - "[[mcp-vs-cli]]"
---

# A2UI Protocol（A2UI 协议）

## 摘要

A2UI（Agent-to-User Interface，Google 发起）让 Agent 用**声明式 JSON 描述界面**，由客户端只用自己注册过的组件渲染，不执行任何来自 Agent 的代码。它介于"前端写死页面"和"LLM 直接生成 HTML/JS"之间——**Agent 决定需要什么界面，客户端决定哪些界面可以被安全地渲染和操作**。四个核心概念：Surface（一块独立管理的 UI 区域）、Component（扁平列表 + id 引用的组件树）、Catalog（客户端允许 Agent 使用的组件契约）、Data Model（与结构分离、按路径绑定的数据），外加 Renderer 回传给 Agent 的 Action。

在四协议拼图中：A2UI 描述界面应该是什么样子，AG-UI 处理 Agent 与用户应用之间的交互（也是 A2UI 消息的主要承载通道），A2A 处理 Agent 之间的协作，MCP 处理 Agent 对工具与数据的调用。生产稳定版为 v0.9.1，v1.0 处于 Candidate。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[a2ui-protocol-c01]] A2UI 传界面描述而非界面代码——UI 灵活性由 Catalog 决定，安全审查重点从生成代码转到组件白名单与操作授权（可用 · active）
- [[a2ui-protocol-c02]] 结构与数据分离——组件扁平列表 + id 引用便于流式与局部更新，Data Model 改动只发数据不动结构（可用 · active）
- [[a2ui-protocol-c03]] Renderer 是协议运行时而非组件库——有组件库 ≠ 有 A2UI Renderer，协议追求交互语义互操作而非像素一致（可用 · active）
- [[a2ui-protocol-c04]] 展示 ≠ 授权——UI 的 Data Model 不是业务数据的权威来源，客户端回传的数据不可信（可用 · active）
- [[a2ui-protocol-c05]] A2UI 与传输无关，AG-UI 是最常见的承载——装了 AG-UI ≠ 有 A2UI Renderer，反之亦然（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ag-ui-protocol-c05]] 第四块拼图是 A2UI——A2UI 描述"画什么"，AG-UI 处理"怎么交互"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A（可用 · active）
- [[agent-protocol-stack-c01]] 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具（待验证 · active）
- [[agent-protocol-stack-c03]] 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[a2a-protocol]]：[[agent-protocol-stack-c01]]
- 本页 `contrasts` [[ag-ui-protocol]]：[[a2ui-protocol-c05]]、[[ag-ui-protocol-c05]]
- 本页 `part-of` [[agent-protocol-stack]]：[[agent-protocol-stack-c01]]
- [[ag-ui-protocol]] `contrasts` 本页：[[a2ui-protocol-c05]]、[[ag-ui-protocol-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-10-24：建页（用户 AskUserQuestion 裁决）。深入定义只在 A2UI 协议解析一文，A2A 与 AG-UI 两文引用其定位，补全 MCP / A2A / AG-UI / A2UI 四协议拼图（与 08-04 AG-UI 破例单篇建页同理）。基于官方规范与文档整理，未经自建项目验证，置信度 0.7~0.8。版本快速演进（v1.0 Candidate），版本相关 Claim 需在官方 Renderer 支持 v1.0 后复核。
- 2026-12-27：Loop⑥ 复核——5 条：确认 2（c03、c04），修订（细节）3（c01、c02、c05：按 2026-12 成为 Current 的 v1.0 更新函数执行位置、`createSurface` 的 `catalogId` 改为可选并可一条消息建完界面、传输通道状态）；结构与数据分离、传输无关等判断不变

## 关联概念

- [[agent-protocol-stack]] — `part-of` agent 协议栈的一层
- [[ag-ui-protocol]] — `contrasts` A2UI 管"画什么"（组件、结构、数据绑定），AG-UI 管"怎么交互"（运行生命周期、文本流、工具调用、状态同步），并承载 A2UI 载荷
- [[a2a-protocol]] — `contrasts` 四协议按方向分工：A2UI 让 agent 描述界面，A2A 横向连 agent；A2UI 与传输无关

## 来源日记

- [[2026-10-20-周二]] — 熟悉和对比 A2UI，成文 A2UI 协议解析
- [[A2UI协议解析]] — 核心概念与 v0.9 消息、Renderer 与 Catalog、Top 10 柱状图案例、A2UI vs AG-UI 边界、三协议发起方与组合（2026-10-20）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 a2ui-protocol `part-of` agent-protocol-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6ad38e50
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 a2ui-protocol `contrasts` mcp-vs-cli｜—｜退役关系 [[a2ui-protocol]] `contrasts` [[mcp-vs-cli]]：同上（2026-12-25 用户确认）｜校验 83cdeac2
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜新增关系 a2ui-protocol `contrasts` a2a-protocol；去掉关系 a2ui-protocol `uses` a2a-protocol｜—｜改类型 uses → contrasts，新增关系 [[a2ui-protocol]] `contrasts` [[a2a-protocol]]：用户 2026-12-25 指出 uses 不对；由 agent-protocol-stack-c01 支撑｜校验 79c0ffbe
