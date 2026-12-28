---
title: "AG-UI 协议：Agent 三大协议的最后一环"
created: "2026-08-04"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent
  - protocol
  - frontend
aliases:
  - "AG-UI"
  - "Agent-User Interaction Protocol"
related:
  - "[[agent-protocol-stack]]"
  - "[[agent-framework]]"
  - "[[mcp-vs-cli]]"
  - "[[azure-copilot-ecosystem]]"
  - "[[voice-live-agent]]"
  - "[[a2a-protocol]]"
  - "[[a2ui-protocol]]"
  - "[[model-context-protocol]]"
---

# AG-UI 协议：Agent 三大协议的最后一环

## 摘要

AG-UI（Agent-User Interaction Protocol）标准化 **Agent Backend 与 Frontend 之间的通信**，补上三大 Agent 协议的最后一环：MCP 管 Agent↔Tool（向下），A2A 管 Agent↔Agent（横向），AG-UI 管 Agent↔User/UI（向上）。动机：Agent 早已不是 Request→Response——streaming、tool 调用、HITL 确认、状态同步、长时运行都需要前端持续接收事件；没有统一协议，前端要为每个 Backend（LangGraph/OpenAI/CrewAI）各写一套 Adapter。AG-UI 把这层**双向事件流**标准化（`TextMessageDelta`、`ToolCallStart`、`StateUpdate`、`RunFinished` 等），三层设计：协议（Event 规范）、传输（有意不绑定——SSE/WebSocket/Webhook 皆可）、SDK（`@ag-ui/core`/`@ag-ui/client` + 各 Runtime 适配层）。协议由 CopilotKit 团队提炼推动，Microsoft、Google、AWS、LangChain 等陆续加入。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ag-ui-protocol-c01]] 三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI（可用 · active）
- [[ag-ui-protocol-c02]] 三层设计——协议 / 传输（有意不绑定）/ SDK；关心 Client 而非 View Library（可用 · active）
- [[ag-ui-protocol-c03]] Frontend SDK 生态缺口已部分补上——useAgent 类 hook 仅 CopilotKit 提供，仍缺中立的 `@ag-ui/react`（可用 · active）
- [[ag-ui-protocol-c04]] Voice Agent 本质也是一种 UI——interrupt/partial transcript/barge-in 可放进 AG-UI Event Flow（可用 · active）
- [[ag-ui-protocol-c05]] 第四块拼图是 A2UI——A2UI 描述"画什么"，AG-UI 处理"怎么交互"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[a2ui-protocol-c05]] A2UI 与传输无关，AG-UI 是最常见的承载——装了 AG-UI ≠ 有 A2UI Renderer，反之亦然（可用 · active）
- [[agent-framework-c06]] framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写（可用 · active）
- [[agent-protocol-stack-c01]] 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具（待验证 · active）
- [[agent-protocol-stack-c02]] 协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了（可用 · active）
- [[azure-copilot-ecosystem-c07]] AG-UI 是 Foundry "custom protocols" 之一——Microsoft Agent Framework 已宣布支持（可用 · active）

**说明本页关联的 Claim**

- [[a2a-protocol]] `contrasts` 本页：[[ag-ui-protocol-c01]]
- [[a2ui-protocol]] `contrasts` 本页：[[a2ui-protocol-c05]]、[[ag-ui-protocol-c05]]
- 本页 `contrasts` [[a2a-protocol]]：[[ag-ui-protocol-c01]]
- 本页 `contrasts` [[a2ui-protocol]]：[[a2ui-protocol-c05]]、[[ag-ui-protocol-c05]]
- 本页 `contrasts` [[model-context-protocol]]：[[ag-ui-protocol-c01]]
- 本页 `part-of` [[agent-protocol-stack]]：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
- 本页 `part-of` [[azure-copilot-ecosystem]]：[[azure-copilot-ecosystem-c07]]
- [[agent-framework]] `uses` 本页：[[agent-framework-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c05）
- 2026-08-04：建页。单来源专文但内容完整（定位/分层/生态），且用户明确"为后续 AG-UI 开发做准备"——工程准备型页面。置信度 0.7~0.75（基于官方文档 + ChatGPT 讨论整理，未经自建项目验证）。
- 2026-09-12：evolve-wiki 例行复核——"Voice Agent 本质也是一种 UI"Claim 直接引用 Foundry 官方文档原话，按官方文档置信度下限规则 0.7→0.8。
- 2026-10-24：A2A 与 A2UI 独立建页，补"第四块拼图"Claim 与两条 `contrasts` 关联（A2UI 承载关系、AG-UI ≠ MCP、应用状态 ≠ Data Model 两个边界）。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、确认 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（Voice 与 AG-UI 同属 hosted agent 的自定义协议；补注两者同走 Invocations、传输不同）

## 关联概念

- [[agent-protocol-stack]] — `part-of` agent 协议栈的一层
- [[azure-copilot-ecosystem]] — `part-of` AG-UI 是 Foundry "custom protocols" 之一，Microsoft Agent Framework 已支持
- [[a2ui-protocol]] — `contrasts` AG-UI 管 Agent 与前端的事件交互，A2UI 管界面的声明式描述；AG-UI 是 A2UI 最常见的承载通道
- [[a2a-protocol]] — `contrasts` AG-UI 向上连前端，A2A 横向连其他 Agent
- [[model-context-protocol]] — `contrasts` AG-UI 向上连 UI，MCP 向下连工具与数据

## 来源日记

- [[AG-UI协议解析]] — 三大协议定位、三层设计、生态缺口、Foundry 关系（2026-07-30）
- [[A2UI协议解析]] — A2UI vs AG-UI 边界、AG-UI 事件分类、三协议发起方与组合（2026-10-20）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 ag-ui-protocol `extends` voice-live-agent｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 04756b40
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ag-ui-protocol `part-of` agent-protocol-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 04756b40
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 ag-ui-protocol `contrasts` mcp-vs-cli｜—｜退役关系 [[ag-ui-protocol]] `contrasts` [[mcp-vs-cli]]：同上；ag-ui contrasts model-context-protocol 已另有边（2026-12-25 用户确认）｜校验 9d5da37a
