---
title: "gpt-6-astra 条目显示 Computer Use 是最强模型档的发力方向——治理与运行时围绕最新模型配齐"
id: codex-desktop-architecture-c03
tags:
  - wiki
  - claim
---

### Claim: gpt-6-astra 条目显示 Computer Use 是最强模型档的发力方向——治理与运行时围绕最新模型配齐
- **ID**：codex-desktop-architecture-c03
- **关于**：[[codex-desktop-architecture]]、[[computer-use]]
- **关于关系**：[[codex-desktop-architecture]] `uses` [[computer-use]]
- **来源**：[[Codex-Desktop系列04：Computer-Use藏身之处]]、[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-06
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-29｜支持｜[`models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)｜官方仓库
  - 推断｜2026-09-06｜支持｜[[Codex-Desktop系列04：Computer-Use藏身之处]]
  - 推断｜2026-09-06｜支持｜[[Codex-Desktop系列06：ModelInfo字段手册]]
- **复核**：2026-11-29 确认——依据：openai/codex main（8b2a4a4）[`models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json) gpt-6-astra 条目 `confirmation_policies` 含 browser_use / computer_use 两份全文、`guardian_v2.classifier_instructions` 专判"computer and browser activity"（官方源码作为新的独立来源，置信度 +0.1；11-07 只有第三方博客）；本机 ChatGPT.app 26.1120.50957 `Resources/cua_node/` 内置 `node_repl` 与 `@oai/sky`，unified-computer-use 插件的 MCP server 名为 `cua_repl`，standalone codex-cli 0.154.0 安装目录只有 codex 与 codex-code-mode-host 两个二进制。补充边界：当前带这套治理内容的已是整个 GPT-6 档（6-sol / 6-luna / 6.1 / 6.2），gpt-5.6-sol / terra 与 gpt-5.5 不带——"最新模型档"现应读作 GPT-6 一代

> 从最强模型条目的字段配置能读出能力投资方向：gpt-6-astra 的 ModelInfo 自带 computer/browser use 的**全套治理内容**——`confirmation_policies` 四级确认政策全文、guardian 的 `node_repl_policy.md` 专管 "computer and browser use via node_repl or cua_repl"；运行时侧，`cua_repl`（cua = Computer Use Agent）是与 node_repl 同一 bundled Node.js 24 运行时的 Computer Use 变体（App bundle 内 `cua_node/` 目录），`tool_mode: code_mode_only` 下桌面/浏览器操作与其他工具一样走 JS 编排、收进单一治理入口。结合分发链事实（payload 只随 Apple Silicon 的第一方 App 分发、standalone CLI 与 Intel 构建都不带），可见 **Computer Use 能力栈是围绕"最新模型档 × 第一方 App 形态"优先配齐的**：老模型（mini，`direct`）与 CLI 发行版都不在第一梯队。这与 ChatGPT Work 把 Codex harness 泛化为"通用工作 harness"的产品方向互为表里——通用工作任务需要操作 GUI，Computer Use 就是最新模型档的发力点。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0acd825c
