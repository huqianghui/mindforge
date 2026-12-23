---
title: "MCP 曾有严重的 context 膨胀问题，tool search 延迟加载已大幅缓解"
id: mcp-vs-cli-c01
tags:
  - wiki
  - claim
---

### Claim: MCP 曾有严重的 context 膨胀问题，tool search 延迟加载已大幅缓解
- **ID**：mcp-vs-cli-c01
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]
- **来源**：[[MCP-vs-CLI：重新审视MCP]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.claude.com/docs/en/agent-sdk/tool-search](https://code.claude.com/docs/en/agent-sdk/tool-search)
  - 第三方文章｜2026-11-07｜支持｜[platform.claude.com/docs/en/agents-and-tools/tool-](https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context)
  - 推断｜2026-04-13｜支持｜[[MCP-vs-CLI：重新审视MCP]]
- **复核**：2026-11-07 修订——依据：Claude Code MCP tool search 文档 https://code.claude.com/docs/en/agent-sdk/tool-search ；Claude Platform manage tool context https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context

> **修订说明（2026-11-07 修订）**：Claude Code 现默认延迟加载 MCP 工具定义（工具总量达上下文 10% 触发，可用 ENABLE_TOOL_SEARCH 调节），膨胀问题已大幅缓解。正文改为「早期（2026 年 1 月前）严重，现已有 tool search 缓解」，15-25k token 数字标注为旧数据
>
> 以下为原记录：
> 每个 MCP Server 在每次推理调用时通过 tools/list 注入所有工具定义。70+ 工具消耗 15,000-25,000 tokens，占 context window 10%+。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c867ebf
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 54ddc8b4
