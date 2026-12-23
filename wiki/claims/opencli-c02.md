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
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-06｜支持｜[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli)｜官方仓库
  - 规范｜2026-12-06｜支持｜[规范](https://opencli.org/)
  - 推断｜2026-04-13｜支持｜[[OpenCLI：万物皆可CLI]]
- **复核**：2026-12-06 确认——依据：[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli) README 用途列"Generate clients for interacting with CLI tools""Automate external tools such as MCP servers""Detect changes in CLI APIs"；[规范](https://opencli.org/)以 Command / Option / Argument（含 arity、acceptedValues、required）对象给出参数 schema 与能力发现

> LLM Agent 成为 CLI 调用者后，缺乏标准化参数 schema、能力发现和类型安全使稳定工具调用不可能。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、规范/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e7429e10
