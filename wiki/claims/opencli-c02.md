---
title: "OpenCLI 解决 Agent 调用 CLI 的标准化缺失"
id: opencli-c02
tags:
  - wiki
  - claim
---

### Claim: OpenCLI 解决 Agent 调用 CLI 的标准化缺失
- **ID**：opencli-c02
- **关于**：[[opencli]]
- **来源**：[[OpenCLI：万物皆可CLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli) README 用途列"Generate clients for interacting with CLI tools""Automate external tools such as MCP servers""Detect changes in CLI APIs"；[规范](https://opencli.org/)以 Command / Option / Argument（含 arity、acceptedValues、required）对象给出参数 schema 与能力发现

> LLM Agent 成为 CLI 调用者后，缺乏标准化参数 schema、能力发现和类型安全使稳定工具调用不可能。
