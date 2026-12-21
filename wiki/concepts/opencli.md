---
title: "OpenCLI"
created: "2026-04-13"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - cli
  - specification
  - agent
aliases:
  - "OpenCLI"
  - "OpenCLI Specification"
related:
  - "[[mcp-vs-cli]]"
  - "[[openclaw-agent-gateway]]"
---

# OpenCLI

## 摘要

OpenCLI 之于 CLI 就如 OpenAPI 之于 HTTP API——它是一个接口描述层（不是框架，不是 agent），让机器通过结构化 JSON/YAML schema 理解如何调用任何 CLI 工具。解决了 LLM Agent 成为 CLI 调用者后，缺乏标准化参数 schema、能力发现和类型安全的根本问题。Agent-Reach 和 OpenCLI 在不同层面解决 CLI-Agent 问题。

## Claims

### Claim: OpenCLI 是 CLI 的 OpenAPI
- **ID**：opencli-c01
- **来源**：[[OpenCLI：万物皆可CLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[OpenCLI Specification v0.1](https://opencli.org/)："heavily influenced by the OpenAPI specification"，OpenCLI Description 是单个 JSON 或 YAML 文档，让人和机器不看源码与文档就知道如何调用 CLI；[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli) README 仍标 draft，2026-04-19 起根命令改为 Command Object

> 接口描述层，不是框架不是 agent，让机器通过结构化 JSON/YAML schema 理解如何调用任何 CLI 工具。

### Claim: OpenCLI 解决 Agent 调用 CLI 的标准化缺失
- **ID**：opencli-c02
- **来源**：[[OpenCLI：万物皆可CLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli) README 用途列"Generate clients for interacting with CLI tools""Automate external tools such as MCP servers""Detect changes in CLI APIs"；[规范](https://opencli.org/)以 Command / Option / Argument（含 arity、acceptedValues、required）对象给出参数 schema 与能力发现

> LLM Agent 成为 CLI 调用者后，缺乏标准化参数 schema、能力发现和类型安全使稳定工具调用不可能。

### Claim: OpenCLI 分离描述与执行
- **ID**：opencli-c03
- **来源**：[[OpenCLI：万物皆可CLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[OpenCLI Specification v0.1](https://opencli.org/) 全部对象（Document / CliInfo / Command / Option / Argument / ExitCode / Metadata）都只描述命令、参数、类型与退出码，规范中没有任何执行、编排字段

> spec 层描述 commands/arguments/types，不处理实际工具编排 pipeline。

### Claim: Agent-Reach 与 OpenCLI 在不同层面解决问题
- **ID**：opencli-c04
- **来源**：[[Agent-Reach与OpenCLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) README：统一 `agent-reach <渠道> <动作>` 命令，每个渠道按顺序尝试一组上游工具（如 bili-cli 失败换 B站公开接口、Jina Reader 失败换 Exa），只读抓取，附 skill 说明文件——仍是工具编排与抓取脚手架；OpenCLI 规范仍只是接口描述（见上）。注意：Agent-Reach 致谢里的 OpenCLI 指 jackwener/opencli，与 opencli.org 规范同名不同物

> Agent-Reach 是工具编排 + scraping scaffold，OpenCLI 是标准化接口描述。Agent-Reach 的 SKILL.md 方式等价于 Google Skill Pattern 中的 Tool Wrapper。

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 4
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 4（opencli.org 规范 v0.1 与 spectreconsole/open-cli README、Agent-Reach README 实查；11-07 待定 4 条均因 Tavily 限流未取到资料）

## 关联概念

- [[openclaw-agent-gateway]] — `part-of` Agent 网关的工具调用层
- [[mcp-vs-cli]] — `contrasts` OpenCLI 为 CLI 路线提供标准化接口描述，与 MCP 协议路线互为替代

## 来源日记

- [[OpenCLI：万物皆可CLI]] — OpenCLI 规范解析
- [[Agent-Reach与OpenCLI]] — 两条路线对比
