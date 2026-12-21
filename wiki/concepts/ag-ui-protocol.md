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
---

# AG-UI 协议：Agent 三大协议的最后一环

## 摘要

AG-UI（Agent-User Interaction Protocol）标准化 **Agent Backend 与 Frontend 之间的通信**，补上三大 Agent 协议的最后一环：MCP 管 Agent↔Tool（向下），A2A 管 Agent↔Agent（横向），AG-UI 管 Agent↔User/UI（向上）。动机：Agent 早已不是 Request→Response——streaming、tool 调用、HITL 确认、状态同步、长时运行都需要前端持续接收事件；没有统一协议，前端要为每个 Backend（LangGraph/OpenAI/CrewAI）各写一套 Adapter。AG-UI 把这层**双向事件流**标准化（`TextMessageDelta`、`ToolCallStart`、`StateUpdate`、`RunFinished` 等），三层设计：协议（Event 规范）、传输（有意不绑定——SSE/WebSocket/Webhook 皆可）、SDK（`@ag-ui/core`/`@ag-ui/client` + 各 Runtime 适配层）。协议由 CopilotKit 团队提炼推动，Microsoft、Google、AWS、LangChain 等陆续加入。

## Claims

### Claim: 三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI
- **ID**：ag-ui-protocol-c01
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-22
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[AG-UI Overview](https://docs.ag-ui.com/introduction)：官方三层表——Agent↔User 为 AG-UI、Agent↔Tools & Data 为 MCP、Agent↔Agent 为 A2A

> 官方定位图：User —AG-UI— Agent Runtime —MCP— Tools/Data，—A2A— Other Agents。AG-UI 不是 Agent Framework 也不是 UI 框架，与 MCP、A2A 一样是协议规范（Specification）。与传统 REST 的本质区别：整个交互是双向事件流（RunStarted → MessageDelta → ToolCallStarted → RenderApprovalCard → UserAction(Confirm) → ContinueRun → FinalMessage），而非一次 HTTP Response。

### Claim: 三层设计——协议 / 传输（有意不绑定）/ SDK；关心 Client 而非 View Library
- **ID**：ag-ui-protocol-c02
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：AG-UI README 的 Clients 表：CopilotKit、Terminal、Slack/Teams 渠道、React Native，与「Client 是能接收事件的系统，React 只是实现技术」一致 https://github.com/ag-ui-protocol/ag-ui

> 类比 gRPC 的位置：HTTP/WebSocket/SSE 是传输层，AG-UI 是应用层协议，`@ag-ui/client` 是 SDK，React/Vue 是 UI 框架。官方集成列表没有 React/Vue 不是遗漏而是设计：AG-UI 标准化的链路是 Agent Runtime → Client → UI，真正的 Client 是 CopilotKit、VSCode 扩展、Slack App、CLI 这类"能接收展示并响应 AG-UI Event 的系统"，React 只是 Client 的实现技术。浏览器根本不知道 AG-UI 存在——就像它不知道 MCP 一样。

### Claim: 生态缺口在 Frontend SDK 层——Backend 可互换已基本做到，`@ag-ui/react` 类框架适配层缺失
- **ID**：ag-ui-protocol-c03
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：CopilotKit 文档 useAgent https://docs.copilotkit.ai/reference/v2/hooks/useAgent ；CopilotKit README https://github.com/copilotkit/copilotkit

> **现行结论（2026-11-07 修订）**：缺口已部分补上：CopilotKit v2 提供 `useAgent`（@copilotkit/react-core/v2）直接返回 AG-UI AbstractAgent 并订阅状态；Client 也扩到 React Native、Angular、Slack/Teams。但仍是 CopilotKit 一家，没有中立的 `@ag-ui/react`。正文改为「useAgent 类 hook 已有，但仅 CopilotKit 提供」
>
> 以下为原记录：
> 第一层（Backend 可互换）已基本做到：LangGraph、CrewAI、Microsoft Agent Framework、Google ADK 等逐步支持，前端不改代码即可换 Backend。第二层（Frontend SDK）缺失：理想状态是 `const { messages, sendMessage } = useAgent()`，协议细节被 SDK 隐藏（如 Apollo `useQuery` 之于 GraphQL）；目前 Clients 中只有 CopilotKit 成熟（协议本就出自其团队）。这层缺口是判断 AG-UI 能否像 MCP 一样成为事实标准的关键，也是社区二次开发的机会所在。

### Claim: Voice Agent 本质也是一种 UI——interrupt/partial transcript/barge-in 可放进 AG-UI Event Flow
- **ID**：ag-ui-protocol-c04
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-29 确认——依据：[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) 仍把 hosted agent 适用场景写成"custom protocols (webhooks, voice, AG-UI)"；[Hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) 协议表把 AG-UI 归入 Invocations（raw SSE），实时语音归入 Invocations（WebSocket）——两者同属 Invocations、传输不同，复用的是事件模型而非同一条连接；[Agent Framework AG-UI 入门](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/ui/ag-ui/getting-started) 确认 MAF 支持 AG-UI

> Foundry 文档把 AG-UI 与 voice、webhook 并列为 "custom protocols"，因为它们都是 Agent 对外交互方式而非内部推理机制。Voice UI 需要的事件（interrupt、partial transcript、speaking started/stopped、barge-in）与 AG-UI 的事件流模型同构。Hosted Agent 输出 AG-UI Event 后，React/Blazor/移动端/Voice UI 可复用同一条事件流——Microsoft Agent Framework 已宣布支持 AG-UI。

### Claim: 第四块拼图是 A2UI——A2UI 描述"画什么"，AG-UI 处理"怎么交互"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A
- **ID**：ag-ui-protocol-c05
- **来源**：[[A2UI协议解析]]、[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-10-24
- **置信度**：0.7
- **状态**：active

> 发起方不同：A2A 与 A2UI 由 Google 发起，AG-UI 由 CopilotKit 发起（已集成 LangGraph、CrewAI、Microsoft Agent Framework、Google ADK）。组合示例：React 前端经 AG-UI 与主 Agent 交互，主 Agent 经 A2A 委派独立财务 Agent、经 MCP 访问企业 API，再生成 A2UI 描述交给前端 Renderer。CopilotKit 会自动把 A2UI 消息转成 AG-UI 事件；但"装了 AG-UI ≠ 有 A2UI Renderer"。两个边界：AG-UI 的 Tool Call 事件只是把调用过程展示给前端，≠ MCP，前端不应因收到 `TOOL_CALL_START` 就自己执行工具；AG-UI 的应用状态 ≠ A2UI 的 Data Model，不要默认完全同步。本页摘要里的"三大协议"由此扩为四协议。

## 冲突与演进

- 2026-08-04：建页。单来源专文但内容完整（定位/分层/生态），且用户明确"为后续 AG-UI 开发做准备"——工程准备型页面。置信度 0.7~0.75（基于官方文档 + ChatGPT 讨论整理，未经自建项目验证）。
- 2026-09-12：evolve-wiki 例行复核——"Voice Agent 本质也是一种 UI"Claim 直接引用 Foundry 官方文档原话，按官方文档置信度下限规则 0.7→0.8。
- 2026-10-24：A2A 与 A2UI 独立建页，补"第四块拼图"Claim 与两条 `contrasts` 关联（A2UI 承载关系、AG-UI ≠ MCP、应用状态 ≠ Data Model 两个边界）。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、确认 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（Voice 与 AG-UI 同属 hosted agent 的自定义协议；补注两者同走 Invocations、传输不同）

## 关联概念

- [[agent-protocol-stack]] — `part-of` agent 协议栈的一层
- [[agent-framework]] — `uses` 前端经 AG-UI 对接任意 framework backend
- [[azure-copilot-ecosystem]] — `part-of` AG-UI 是 Foundry "custom protocols" 之一，Microsoft Agent Framework 已支持
- [[mcp-vs-cli]] — `contrasts` MCP 解决 Agent 向下的工具集成，AG-UI 解决向上的 UI 集成——同为协议路线但方向相反
- [[voice-live-agent]] — `extends` Voice UI 的事件需求（barge-in、partial transcript）可纳入 AG-UI 事件流，为语音层提供协议化出口
- [[a2ui-protocol]] — `contrasts` AG-UI 管 Agent 与前端的事件交互，A2UI 管界面的声明式描述；AG-UI 是 A2UI 最常见的承载通道
- [[a2a-protocol]] — `contrasts` AG-UI 向上连前端，A2A 横向连其他 Agent

## 来源日记

- [[AG-UI协议解析]] — 三大协议定位、三层设计、生态缺口、Foundry 关系（2026-07-30）
- [[A2UI协议解析]] — A2UI vs AG-UI 边界、AG-UI 事件分类、三协议发起方与组合（2026-10-20）
