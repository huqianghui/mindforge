---
title: "MCP 聚合有两面——多个 server 合成一个入口、按工具授权让 tools/list 只露出允许的；但任一目标起不来整个入口初始化失败"
id: ai-gateway-c04
tags:
  - wiki
  - claim
---

### Claim: MCP 聚合有两面——多个 server 合成一个入口、按工具授权让 tools/list 只露出允许的；但任一目标起不来整个入口初始化失败
- **ID**：ai-gateway-c04
- **关于**：[[ai-gateway]]、[[model-context-protocol]]
- **关于关系**：[[ai-gateway]] `uses` [[model-context-protocol]]
- **来源**：[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：2026-11-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]｜步骤：多个 MCP server 聚合成一个入口，按工具授权后 tools/list 只返回被允许的工具
  - 官方文档｜2026-11-15｜支持｜[agentgateway 文档](https://agentgateway.dev/docs/kubernetes/latest)

> 本机实测：两个 stdio MCP server 聚合成 22 个按目标名加前缀的工具（memory_*、everything_*），调用按前缀路由，约 10 毫秒；首次初始化 21.6 秒（npx 冷启动），之后约 3 秒。CEL 规则按 `mcp.tool.target` / `mcp.tool.name` 授权后，tools/list 只返回允许的 2 个，硬调未授权工具返回 HTTP 400。一个目标因依赖装不上没能启动时，客户端 initialize 直接 500，另一个正常的 server 也用不了——不相关的 MCP server 应拆到不同路由。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2b32dafd
