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
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[pactflow.io/ai](https://pactflow.io/ai)｜厂商官方
  - 官方文档｜2026-11-07｜支持｜[pactflow.io/blog/pactflow-mcp-server](https://pactflow.io/blog/pactflow-mcp-server)｜厂商官方
  - 官方文档｜2026-11-07｜支持｜[support.smartbear.com/swagger/contract-testing/doc](https://support.smartbear.com/swagger/contract-testing/docs/en/user-guide/features/ai/using-ai.html)｜厂商官方
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
- **复核**：2026-11-07 修订——依据：依据：PactFlow AI 官网 FAQ https://pactflow.io/ai ；PactFlow MCP Server 博客 https://pactflow.io/blog/pactflow-mcp-server ；Swagger Contract Testing 文档 https://support.smartbear.com/swagger/contract-testing/docs/en/user-guide/features/ai/using-ai.html

> **修订说明（2026-11-07 修订）**：核心成立（可从 OpenAPI、HTTP 流量或源码生成 Pact 测试）。补充三点：产品已更名为 PactFlow AI（原 HaloAI），命令为 pactflow-ai generate，并提供 PactFlow MCP Server；当前仅支持消费者侧 HTTP 交互的契约测试，provider 验证和事件架构仍在规划中；生成结果仍需人工评审。
>
> 以下为原记录：
> PactFlow AI（2025）支持 MCP Server 集成 VS Code/Cursor/Claude Code，从 OpenAPI spec 自动生成契约测试。这是 AI 辅助测试生成的前沿方向。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.5→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 114e982c
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 f3ab692a
