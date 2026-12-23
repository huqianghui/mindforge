---
title: "Context7 解决 LLM 使用过时 API 的问题"
id: context7-c01
tags:
  - wiki
  - claim
---

### Claim: Context7 解决 LLM 使用过时 API 的问题
- **ID**：context7-c01
- **关于**：[[context7]]
- **来源**：[[Context7：实时获取最新文档的MCP-Server]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/upstash/context7（注入最新库文档](https://github.com/upstash/context7（注入最新库文档)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Context7：实时获取最新文档的MCP-Server]]
- **复核**：2026-11-07 确认——依据：Context7 官方仓库 https://github.com/upstash/context7（注入最新库文档；两个 MCP 工具）

> LLM 对快速演化 SDK（Azure CLI、Terraform、Bicep）生成的代码经常使用已弃用参数或过时 API 模式。Context7 在推理时注入最新官方文档。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8fd9ad22
