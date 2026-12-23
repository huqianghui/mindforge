---
title: "Codex 的 harness 是按模型条目实例化的——Model/Harness 边界不是一条线而是一张按模型索引的表，co-design 证据从论断层升级到字段层"
id: model-harness-codesign-c11
tags:
  - wiki
  - claim
---

### Claim: Codex 的 harness 是按模型条目实例化的——Model/Harness 边界不是一条线而是一张按模型索引的表，co-design 证据从论断层升级到字段层
- **ID**：model-harness-codesign-c11
- **关于**：[[model-harness-codesign]]、[[agent-harness]]
- **关于关系**：[[model-harness-codesign]] `extends` [[agent-harness]]
- **来源**：[[Codex-Desktop系列05：模型条目里的Harness]]、[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-29｜支持｜[`codex-rs/models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)｜官方仓库
  - 官方文档｜2026-11-29｜支持｜[`core/src/session/multi_agents.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/session/multi_agents.rs)｜官方仓库
  - 官方文档｜2026-11-29｜支持｜[`protocol/src/openai_models/reasoning_effort.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models/reasoning_effort.rs)｜官方仓库
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列05：模型条目里的Harness]]
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列06：ModelInfo字段手册]]
- **复核**：2026-11-29 确认——依据：openai/codex main（8b2a4a4）[`codex-rs/models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json) 中 gpt-6-astra 仍是 `multi_agent_version: v2`、`multi_agent_reasoning_effort: xhigh`、`tool_mode: code_mode_only`，`model_messages` 仍带 collaboration_modes / auto_review / multi_agent / guardian_v2 / confirmation_policies 等 harness 层；[`core/src/session/multi_agents.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/session/multi_agents.rs) `effective_multi_agent_mode()` 首行仍判 V2、Ultra 时取 Proactive；Ultra 的 effort 回退现位于 [`protocol/src/openai_models/reasoning_effort.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models/reasoning_effort.rs) `resolve_reasoning_effort()`（原 client.rs:188-200 已迁移，逻辑不变）；当前 models.json 所有条目 shell_type 均为 `shell_command`，与"alias 已归一化"一致

> `gpt-6-astra` 的 catalog 条目九层解剖：真正属于 Model 的只有能力层（context window、modalities、reasoning levels）；完整系统提示词、工具形态（`shell_type`/`tool_mode`/`apply_patch_tool_type`）、治理四件套（auto_review / guardian_v2 / confirmation_policies / collaboration_modes）、多 agent 编排协议（root/subagent 角色 prompt）、上下文管理机制 prompt（truncation/auto-compact）、持久模式规范、商业分发矩阵（22 个 plan）全部是 harness 行为，全部随模型条目分发。推论三条：① Codex"每个模型自带一套 harness 切片"vs Claude Code"一套全局 harness 配多个模型"，是第一方绑定在数据结构层的两种架构哲学；② schema serde 严格校验的本质是**拒绝启动行为未定义的 agent**——条目是行为定义不是元数据，缺字段等于某层行为未定义；③ Ultra 不是更深的推理档，也不是委派开关——选 Ultra 时实际推理档回退到 `multi_agent_reasoning_effort`（client.rs:188-200，astra 配 `xhigh`），且仅当模型 `multi_agent_version=V2` 时才把委派策略从 ExplicitRequestOnly 切到 Proactive（multi_agents.rs `effective_multi_agent_mode()` 首行判 V2）——**委派能力的开关是 `multi_agent_version`，Ultra 是 V2 之下的 effort 回退 + 策略切换器**。关于 `shell_type`：`shell_command`/`local`/`default` 是 `UnifiedExec` 的 serde alias、运行时行为已归一化（源码事实）——co-design 的证据不是"两个模型用两种 shell 工具"；但两点证据边界要守住：mini `shell_command` 的例证出自本机 Azure catalog 快照，官方 rust-v0.153.1 models.json 中 mini 已是 `unified_exec`（快照取值来源待考）；"字段值差异记录各模型当年训练的工具形态、alias 是咬合史化石"是**推测**，无源码注释或文档直接证实。这也回答了"为什么第三方模型接进第一方 harness 总差口气"：接上的只是推理端点，接不上的是九层里剩下的八层。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8（九层解剖与 alias 归一化为 rust-v0.153.1 源码逐字段核实；alias"化石"的历史归因为推测、shell_type 例证与官方源存在快照不一致——2026-09-12 按系列05/06 事实性修订降级）→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 61b2d76c
