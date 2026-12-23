---
title: "Exa MCP Server 只是协议适配器"
id: agent-search-tools-c03
tags:
  - wiki
  - claim
---

### Claim: Exa MCP Server 只是协议适配器
- **ID**：agent-search-tools-c03
- **关于**：[[agent-search-tools]]、[[model-context-protocol]]
- **来源**：[[Agent搜索三剑客：Exa、Tavily与Context7]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Agent搜索三剑客：Exa、Tavily与Context7]]
- **复核**：2026-11-24 确认——依据：[exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server)（官方仓库：托管 MCP 端点调用 Exa API，需 API key）；新的独立一手来源，置信度 +0.1

> **修订说明（2026-11-24 确认）**：官方仓库印证 MCP server 只是接入层，搜索、抓取与研究能力都在 Exa 的云端 API 后面（需要 API key，可连官方托管的远程 MCP 端点，也可以作为 Claude、Codex 插件安装）。工具面比原记录多了：`web_search_exa`、`web_fetch_exa`、`web_search_advanced_exa`，以及多步研究的 `agent_run`。
>
> 原记录：真正的搜索能力是 Exa 专有的云端 crawler + index + embedding + ranking 系统。

## 修改记录

- 2026-12-23 11:52｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1f9dd87c
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 c9ea1762
