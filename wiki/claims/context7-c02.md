---
title: "Context7 的 MCP 仍只有 2 个工具，另有不走 MCP 的 CLI+Skills 模式"
id: context7-c02
tags:
  - wiki
  - claim
---

### Claim: Context7 的 MCP 仍只有 2 个工具，另有不走 MCP 的 CLI+Skills 模式
- **ID**：context7-c02
- **关于**：[[context7]]、[[model-context-protocol]]
- **关于关系**：[[context7]] `implements` [[model-context-protocol]]
- **来源**：[[Context7：实时获取最新文档的MCP-Server]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/upstash/context7](https://github.com/upstash/context7)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Context7：实时获取最新文档的MCP-Server]]
- **复核**：2026-11-07 修订——依据：Context7 官方仓库 https://github.com/upstash/context7

> **原论断**：架构极简——仅 2 个工具
>
> **修订说明（2026-11-07 修订）**：MCP 工具仍是 resolve-library-id 与 query-docs（两参数现均要求 query）；但现在另有 CLI+Skills 模式（ctx7 library / ctx7 docs），无需 MCP。正文补「也可走 CLI」
>
> 以下为原记录：
> resolve-library-id 和 query-docs，检索排序在服务端完成，不消耗 LLM 推理 tokens。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 73e0e8d2
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 架构极简——仅 2 个工具→Context7 的 MCP 仍只有 2 个工具，另有不走 MCP 的 CLI…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 441dc692
- 2026-12-25 14:23｜/edge-claims｜关于 context7→context7、model-context-protocol；关于关系 （无）→context7 `implements` model-context-pro…｜不变｜边 Claim 归位：Context7 的 MCP 仍只有 2 个工具，另有 CLI+Skills 模式（2026-12-25 第三轮，用户确认准则）｜校验 87944559
