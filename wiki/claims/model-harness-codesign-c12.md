---
title: "工具调用形态是一条 Direct → CodeMode → CodeModeOnly 光谱——能力做成「更多的工具」vs 做成「一种语言」"
id: model-harness-codesign-c12
tags:
  - wiki
  - claim
---

### Claim: 工具调用形态是一条 Direct → CodeMode → CodeModeOnly 光谱——能力做成「更多的工具」vs 做成「一种语言」
- **ID**：model-harness-codesign-c12
- **关于**：[[model-harness-codesign]]
- **来源**：[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[openai/codex `openai_models.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models.rs)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[openai/codex `models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)｜官方仓库
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列06：ModelInfo字段手册]]
- **复核**：2026-11-24 修订——依据：[openai/codex `openai_models.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models.rs)（`ToolMode { Direct, CodeMode, CodeModeOnly }` 仍在）；[openai/codex `models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)（内置目录里 GPT-5.6 及之后的 Sol / Terra / Luna / Astra 全部是 `code_mode_only`，只剩 gpt-5.5 不设 tool_mode）

> Codex `tool_mode` 有三个值：`direct`——每个工具独立 function call；`code_mode_only`——工具**只能**通过写 JavaScript 在 node_repl（App bundle 内置的真 Node.js 24 运行时）里 `await` 调用，连 shell 也是被编排者（`await functions.exec(...)`，node_repl 是编排者、exec 是被编排的工具）。设计动机是 CodeAct 论点：JSON function call 只能表达扁平调用串、表达不了控制流，代码一次完成"调 A→过滤→喂 B"省 round-trip 与 token（中间结果留在 JS 变量不进上下文）、`Promise.allSettled` 即原生并行；把 shell 也包进 JS 是为了**单一治理入口**——所有危险操作统一表现为"一段代码"，审批模型只需盯一个咽喉（`node_repl_auto_review_required` 的设计动机）。Claude Code 站在 Direct 端：几十个专用离散工具点名直调、per-tool 权限天然清晰，代价是复杂编排费 round-trip。两端不是对错而是取舍：**Claude Code 把能力做成「更多的工具」，Codex 给最新模型把能力做成「一种语言」**——工具调用形态本身也是 per-model co-design 的对象。分布在变：2026-09 时只有最强的 gpt-6-astra 是 `code_mode_only`、mini 类老模型走 `direct`；到 2026-11，Codex 内置模型目录里 GPT-5.6 及之后的当代模型（Sol / Terra / Luna / Astra 各代）全部标 `code_mode_only`，`direct` 只留给不设 tool_mode 的旧模型（gpt-5.5）——OpenAI 是整代切到 CodeModeOnly 端，而不是只给最强模型开。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ddc87ab7
