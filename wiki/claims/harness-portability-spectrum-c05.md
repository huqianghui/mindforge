---
title: "\"搬家工具\"成为产品类目——切换成本真实存在但正在被工程化消解，越靠近模型的资产越容易搬"
id: harness-portability-spectrum-c05
tags:
  - wiki
  - claim
---

### Claim: "搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，越靠近模型的资产越容易搬
- **ID**：harness-portability-spectrum-c05
- **关于**：[[harness-portability-spectrum]]
- **来源**：[[Agent-Harness五平台对比]]
- **首次出现**：2026-08-31
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-31｜支持｜[[Agent-Harness五平台对比]]
  - 官方文档｜2026-12-28｜限定｜[Codex App Server：externalAgentConfig](https://developers.openai.com/codex/app-server)｜官方导入支持 skills、MCP、subagents、hooks、plugins、commands、sessions 等九类
  - 官方文档｜2026-12-28｜限定｜[openai/skills migrate-to-codex differences](https://github.com/openai/skills/blob/main/skills/.curated/migrate-to-codex/references/differences.md)｜hooks 部分转换、plugins 仅报告需手工、skill 的若干字段无对应
  - 第三方文章｜2026-12-28｜限定｜[dsh-movein compat.md](https://github.com/sjh9714/dsh-movein/blob/main/docs/compat.md)｜第三方迁移工具，预览加选择性应用；子 agent 转换、PreToolUse/PostToolUse 桥接，其余 hook 与权限需手工
- **复核**：2026-12-28 修订——依据：[Codex App Server：externalAgentConfig](https://developers.openai.com/codex/app-server)、[openai/skills migrate-to-codex differences](https://github.com/openai/skills/blob/main/skills/.curated/migrate-to-codex/references/differences.md)、[dsh-movein compat.md](https://github.com/sjh9714/dsh-movein/blob/main/docs/compat.md)

> **原论断**："搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，可流动的只有可移植层
>
> **修订说明（2026-12-28 修订）**：原来说可流动的只有 skill/MCP、hook/plugin/subagent 锁死；现在官方迁移接口已列出 hooks、subagents、plugins，只是不是 1:1，所以改成"分层仍在，但不是锁死"。
>
> 以下为原记录：
>
> 2026 年市场侧实证：dsh-movein（第三方）预览加选择性迁移 Claude Code/Codex/OpenCode 配置、Codex 官方提供 Claude Code 配置检测与导入、Goose 直连任何为 Claude Desktop 写的 MCP server——"搬家工具"本身成了产品类目，说明切换成本真实存在、且正在被工程化消解。但消解是分层的：**skill/MCP 资产基本可直接流动；hook、subagent、plugin 现在也有官方或第三方导入路径（Codex 官方导入已覆盖 hooks、subagents、plugins），但只是部分对应，语义不一一对齐、需要人工复核**——可移植程度仍随"离模型越近越高"递减，只是线从"锁死"变成了"能搬但要逐项核对"。资产沉淀策略由此获得市场侧背书：优先投资可移植层。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 354d7957
- 2026-12-28 16:57｜/revalidate｜论断 "搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，可流动的只有可…→"搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，越靠近模型的资…；最近更新 2026-09-04→2026-12-28；复核 2026-11-07 待定——依据：dsh-movein/Codex 导入/G…→2026-12-28 修订——依据：[Codex App Server：ext…；新增证据 官方文档/限定、官方文档/限定、第三方文章/限定；引文改写｜状态 stale→active｜修订：搬家工具的存在核到了（Codex 官方导入、dsh-movein），但"只有 skill/MCP 可流动、hook/plugin/subagent 仍锁死"已被推翻——Codex 官方导入现已覆盖 hooks、subagents、plugins、commands，dsh-movein 也桥接 hook 与 subagent，只是语义只部分对应、需人工复核。｜校验 232a5c3e
