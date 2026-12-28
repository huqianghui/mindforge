---
title: "Agent Protocol Stack"
created: "2026-11-16"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - protocol
  - mcp
  - a2a
aliases:
  - "Agent 协议栈"
  - "agent 协议"
  - "MCP / A2A / AG-UI / A2UI"
related:
  - "[[model-context-protocol]]"
  - "[[a2a-protocol]]"
  - "[[ag-ui-protocol]]"
  - "[[a2ui-protocol]]"
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[agent-framework]]"
  - "[[relationship-based-access-control]]"
---

# Agent Protocol Stack（Agent 协议栈）

## 摘要

agent 对外要连三个方向，每个方向一个协议：向下连工具与数据用 [[model-context-protocol]]（MCP），横向连其他 agent 用 [[a2a-protocol]]（A2A），向上连用户界面用 [[ag-ui-protocol]]（AG-UI 管事件流）与 [[a2ui-protocol]]（A2UI 管 agent 生成的声明式界面，常由 AG-UI 承载）。四个协议定义的都是"怎么连、消息长什么样"，都不定义"谁能做什么"——授权一律落在协议之外的网关、决策点与业务服务上。

本页只讲四个协议怎么分工、和 runtime 怎么接；各协议自身的机制在各自页面。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-protocol-stack-c01]] 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具（待验证 · active）
- [[agent-protocol-stack-c02]] 协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了（可用 · active）
- [[agent-protocol-stack-c03]] 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"（待验证 · active）

**说明本页关联的 Claim**

- [[a2a-protocol]] `part-of` 本页：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
- [[a2ui-protocol]] `part-of` 本页：[[agent-protocol-stack-c01]]
- [[ag-ui-protocol]] `part-of` 本页：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
- 本页 `constrains` [[relationship-based-access-control]]：[[agent-protocol-stack-c03]]
- [[model-context-protocol]] `part-of` 本页：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c02）
- 2026-11-16：层级缺口检查发现 [[a2a-protocol]]、[[a2ui-protocol]] 没有任何上层概念，[[ag-ui-protocol]] 只挂在 framework 上，与新建的 [[model-context-protocol]] 一起补建本伞形页。

## 关联概念

- [[agent-runtime]] — `part-of` runtime 对外、对下的协议面
- [[relationship-based-access-control]] — `constrains` 授权在协议之外

## 来源日记

- [[AG-UI协议解析]] — 三大协议的分工图
- [[A2UI协议解析]] — 声明式界面与展示不等于授权
- [[企业级A2A方案：从微服务治理到Agent互操作层]] — A2A 补的是语义层
- [[03-Model-Context-Protocol]] — MCP 的定义
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 协议到会话 API 的适配

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-protocol-stack `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d51b827c
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-protocol-stack]] `contrasts` [[agent-framework]]｜—｜批准关系 [[agent-protocol-stack]] `contrasts` [[agent-framework]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d51b827c
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-protocol-stack `contrasts` agent-framework｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 dca3b4af
