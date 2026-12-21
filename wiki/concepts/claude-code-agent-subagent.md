---
title: "Claude Code Agent/Subagent/Teammate Architecture"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - claude-code
  - agent
  - architecture
  - teammate
aliases:
  - "Agent/Subagent 架构"
  - "Teammate 架构"
related:
  - "[[agent-loop-architecture]]"
  - "[[claude-code-extension-system]]"
  - "[[code-reuse-in-agent-era]]"
  - "[[harness-engineering]]"
  - "[[model-routing]]"
---

# Claude Code Agent/Subagent/Teammate Architecture

## 摘要

Claude Code 中 Agent 和 Subagent 是同一事物的两面——在 `.claude/agents/` 定义时叫 agent，被 Agent 工具调用运行时叫 subagent。Subagent 的 Context 与主 session 完全隔离且不可配置为共享，仅传递 prompt 参数，返回时中间过程全部丢弃仅返回摘要。"Process isolation gives context isolation for free" 是最关键的架构洞察。2026 年 Claude Code 进一步引入 Teammate 架构——具有名字、独立收件箱（JSONL）和持久 Agent Loop 的长期协作者，通过 TeamConfig + MessageEnvelope 实现结构化通信，形成 Subagent（一次性委派）→ Runtime Task（后台槽位）→ Teammate（长期协作）的三层 Agent 架构。

## Claims

### Claim: Agent 和 Subagent 是同一个东西的两面
- **ID**：claude-code-agent-subagent-c01
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents：同一份 subagent 定义，委派时在独立 context 运行、只返回摘要

> 在 .claude/agents/ 定义时叫 agent，被 Agent 工具调用运行时叫 subagent，没有两个独立概念。

### Claim: Subagent Context 与主 session 完全隔离
- **ID**：claude-code-agent-subagent-c02
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents；Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **现行结论（2026-11-07 修订）**：核心成立（独立 context、只返回摘要）。补充：官方现在区分 fork，fork 继承父对话而非空白启动；另外被命名的 subagent 之间可互发消息。正文加「fork 例外」
>
> 以下为原记录：
> 仅传递 prompt 参数，无对话历史、无主 session 上下文，返回时中间过程全部丢弃仅返回摘要。

### Claim: "Process isolation gives context isolation for free"
- **ID**：claude-code-agent-subagent-c03
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents：每个 subagent 起始是全新隔离 context，不见父对话历史

> Parent 维持持久 messages，Child 从空 messages 开始，交互极其克制。这是最关键的架构洞察。

### Claim: Teammate 是具有名字、收件箱和独立 Agent Loop 的长期协作者
- **ID**：claude-code-agent-subagent-c04
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **现行结论（2026-11-07 修订）**：Claude Code 官方已有 Agent teams：队友有独立 context、可直接互发消息、共享任务列表，由 lead 协调；官方机制并非原文的 JSONL inbox / .team/config.json（那是 learn-claude-code 教学实现）。正文标明「教学实现」与「官方 Agent teams」两个层次
>
> 以下为原记录：
> Teammate 与 Subagent 的本质区别：Subagent 是一次性委派（fire-and-forget），执行完即销毁；Teammate 有持久身份（name）、独立收件箱（JSONL inbox）和长期运行的 Agent Loop，通过 TeamConfig（`.team/config.json`）注册，通过 MessageEnvelope（type/from/content/timestamp）通信。

### Claim: Claude Code 形成三层 Agent 架构——Subagent / Runtime Task / Teammate
- **ID**：claude-code-agent-subagent-c05
- **来源**：[[Claude-Code系列03：Agent、Subagent与Teammate]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：Claude Code 官方文档 Create custom subagents https://code.claude.com/docs/en/sub-agents；Claude Code 官方文档 Agent teams https://code.claude.com/docs/en/agent-teams

> **现行结论（2026-11-07 修订）**：三层仍可用作分析框架，但官方现在是 subagent（含 fork）/ Agent teams 两档，后台任务属 subagent 的运行方式。正文注明 Teammate 对应官方 Agent teams，Runtime Task 不是官方独立层
>
> 以下为原记录：
> 三层对比：① Subagent——一次性助手，空白 context 启动，仅返回摘要；② Runtime Task——后台槽位，异步执行长时间任务（npm install/pytest），完成后通知；③ Teammate——长期协作者，有名字和收件箱，可被 SendMessage 唤醒，支持 Shutdown/Plan Approval 等 FSM 协议。三者分别对应 learn-claude-code 的 S04、S08、S09-S12。

### Claim: Subagent 是对上下文膨胀的架构级回答——与其让一个上下文不断变大再压缩，不如把子任务放进独立上下文，只带回摘要；摘要也是有损的，要完整结果就让它写文件
- **ID**：claude-code-agent-subagent-c06
- **来源**：[[Claude-Code系列01：核心概念与设计哲学]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论

> 典型用法是搜索与探索交给 subagent，主 agent 的上下文不被搜索过程污染；多个 subagent 可以并行查不同方向。这被称为"上下文防火墙"，GSD 这类框架把它推到极致：每个执行单元都从项目制品重建一个全新的上下文，而不是继承累积的聊天历史。代价有三：每次创建新上下文有启动开销；只有摘要回到主 agent，中间过程丢掉；看不到主对话历史（官方后来区分了继承父对话的 fork）。需要完整结果时让 subagent 写入文件，主 agent 再读。

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 01：新增"subagent 是对上下文膨胀的架构级回答"一条。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念

- [[agent-loop-architecture]] — `uses` Subagent 和 Teammate 都运行独立的 Agent Loop 实例
- [[harness-engineering]] — `part-of` Context 隔离是 Harness 设计的重要机制
- [[claude-code-extension-system]] — `uses` Agent 是扩展体系的第三层
- [[code-reuse-in-agent-era]] — `constrains` Subagent 上下文隔离加剧了复用困难
- [[model-routing]] — `contrasts` Claude Code 的 `model` 参数是 Agent 级分级，MCP 模型路由是 task 级细粒度控制

## 来源日记

- [[Claude-Code系列03：Agent、Subagent与Teammate]] — 架构解析（含 Teammate 详解）
- [[Claude-Code系列02：learn-claude-code|learn-claude-code]] — 进程隔离洞察
- [[2026-04-16-周四]] — 再次学习 Claude Code 原理，Teammate 概念补充
- [[Claude-Code系列01：核心概念与设计哲学]] — subagent 作为上下文防火墙的取舍
