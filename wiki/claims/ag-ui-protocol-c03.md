---
title: "Frontend SDK 生态缺口已部分补上——useAgent 类 hook 仅 CopilotKit 提供，仍缺中立的 `@ag-ui/react`"
id: ag-ui-protocol-c03
tags:
  - wiki
  - claim
---

### Claim: Frontend SDK 生态缺口已部分补上——useAgent 类 hook 仅 CopilotKit 提供，仍缺中立的 `@ag-ui/react`
- **ID**：ag-ui-protocol-c03
- **关于**：[[ag-ui-protocol]]
- **来源**：[[AG-UI协议解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[docs.copilotkit.ai/reference/v2/hooks/useAgent](https://docs.copilotkit.ai/reference/v2/hooks/useAgent)
  - 官方文档｜2026-11-07｜支持｜[github.com/copilotkit/copilotkit](https://github.com/copilotkit/copilotkit)｜官方仓库
  - 推断｜2026-07-30｜支持｜[[AG-UI协议解析]]
- **复核**：2026-11-07 修订——依据：CopilotKit 文档 useAgent https://docs.copilotkit.ai/reference/v2/hooks/useAgent ；CopilotKit README https://github.com/copilotkit/copilotkit

> **原论断**：生态缺口在 Frontend SDK 层——Backend 可互换已基本做到，`@ag-ui/react` 类框架适配层缺失
>
> **修订说明（2026-11-07 修订）**：缺口已部分补上：CopilotKit v2 提供 `useAgent`（@copilotkit/react-core/v2）直接返回 AG-UI AbstractAgent 并订阅状态；Client 也扩到 React Native、Angular、Slack/Teams。但仍是 CopilotKit 一家，没有中立的 `@ag-ui/react`。正文改为「useAgent 类 hook 已有，但仅 CopilotKit 提供」
>
> 以下为原记录：
> 第一层（Backend 可互换）已基本做到：LangGraph、CrewAI、Microsoft Agent Framework、Google ADK 等逐步支持，前端不改代码即可换 Backend。第二层（Frontend SDK）缺失：理想状态是 `const { messages, sendMessage } = useAgent()`，协议细节被 SDK 隐藏（如 Apollo `useQuery` 之于 GraphQL）；目前 Clients 中只有 CopilotKit 成熟（协议本就出自其团队）。这层缺口是判断 AG-UI 能否像 MCP 一样成为事实标准的关键，也是社区二次开发的机会所在。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7c5a60ac
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 生态缺口在 Frontend SDK 层——Backend 可互换已基本做到，…→Frontend SDK 生态缺口已部分补上——useAgent 类 hook…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 4b28d5ee
