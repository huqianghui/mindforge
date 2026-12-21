---
title: "PactFlow AI 能从 OpenAPI spec 自动生成契约测试"
id: contract-testing-c02
tags:
  - wiki
  - claim
---

### Claim: PactFlow AI 能从 OpenAPI spec 自动生成契约测试
- **ID**：contract-testing-c02
- **关于**：[[contract-testing]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-11-07
- **置信度**：0.5
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：PactFlow AI 官网 FAQ https://pactflow.io/ai ；PactFlow MCP Server 博客 https://pactflow.io/blog/pactflow-mcp-server ；Swagger Contract Testing 文档 https://support.smartbear.com/swagger/contract-testing/docs/en/user-guide/features/ai/using-ai.html

> **现行结论（2026-11-07 修订）**：核心成立（可从 OpenAPI、HTTP 流量或源码生成 Pact 测试）。补充三点：产品已更名为 PactFlow AI（原 HaloAI），命令为 pactflow-ai generate，并提供 PactFlow MCP Server；当前仅支持消费者侧 HTTP 交互的契约测试，provider 验证和事件架构仍在规划中；生成结果仍需人工评审。
>
> 以下为原记录：
> PactFlow AI（2025）支持 MCP Server 集成 VS Code/Cursor/Claude Code，从 OpenAPI spec 自动生成契约测试。这是 AI 辅助测试生成的前沿方向。
