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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[opencli-c01]] OpenCLI 是 CLI 的 OpenAPI（可用 · active）
- [[opencli-c02]] OpenCLI 解决 Agent 调用 CLI 的标准化缺失（可用 · active）
- [[opencli-c03]] OpenCLI 分离描述与执行（可用 · active）
- [[opencli-c04]] Agent-Reach 与 OpenCLI 在不同层面解决问题（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 4
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 4（opencli.org 规范 v0.1 与 spectreconsole/open-cli README、Agent-Reach README 实查；11-07 待定 4 条均因 Tavily 限流未取到资料）

## 关联概念

- [[mcp-vs-cli]] — `contrasts` OpenCLI 为 CLI 路线提供标准化接口描述，与 MCP 协议路线互为替代

## 来源日记

- [[OpenCLI：万物皆可CLI]] — OpenCLI 规范解析
- [[Agent-Reach与OpenCLI]] — 两条路线对比

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 opencli `part-of` openclaw-agent-gateway｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 5d81631e
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[opencli]] `contrasts` [[mcp-vs-cli]]｜—｜批准关系 [[opencli]] `contrasts` [[mcp-vs-cli]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5d81631e
