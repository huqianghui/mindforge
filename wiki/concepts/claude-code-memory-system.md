---
title: "Claude Code Memory System"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - claude-code
  - memory
  - persistence
aliases:
  - "Claude Code 记忆系统"
  - "Claude Code 六层持久化"
related:
  - "[[claude-code-agent-subagent]]"
  - "[[claude-code-extension-system]]"
  - "[[personal-knowledge-compiler]]"
  - "[[terminal-multiplexer-for-ai]]"
  - "[[context-engineering]]"
  - "[[global-workspace-llm]]"
  - "[[agent-memory-lifecycle]]"
---

# Claude Code Memory System

## 摘要

Claude Code 拥有一套完整的六层记忆与持久化体系——从硬性的 Settings（强制配置）到柔性的 CLAUDE.md（行为指导），从 Claude 自主积累的 Auto Memory 到完整的 Session Transcripts（对话历史），再到按需加载的 Skills/Agents/MCP（扩展能力）和 App State（全局状态）。每层解决不同的问题，有不同的写入者、执行方式、生命周期和共享范围。理解这套分层架构是高效利用 Claude Code 进行知识管理的基础。

## Claims

### Claim: Claude Code 记忆体系分为六层，每层职责不同
- **ID**：claude-code-memory-system-c01
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Memory https://code.claude.com/docs/en/memory 说明 CLAUDE.md 与 Auto memory 分工；Settings 与 Skills/MCP 层未逐层核对，六层为作者自己的分类

> 六层架构：Settings（强制配置，客户端执行）→ CLAUDE.md + Rules（行为指导，Claude 遵循）→ Auto Memory（Claude 自主笔记，跨 Session）→ Session Transcripts（对话历史，支持续接）→ Skills/Agents/MCP（扩展能力，按需加载）→ App State（全局配置）。关键区分：Settings 机械执行，CLAUDE.md 理解遵循，Memory 按需回忆。

### Claim: Auto Memory 是 Claude Code 最独特的跨 Session 记忆机制
- **ID**：claude-code-memory-system-c02
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Memory https://code.claude.com/docs/en/memory ：MEMORY.md 启动加载前 200 行或 25KB，worktree 间共享，topic 文件按需读取；四类分法（user/feedback/project/reference）本轮未核对

> Auto Memory 存储于 `~/.claude/projects/<project-path>/memory/`，MEMORY.md 索引文件启动时加载前 200 行/25KB，主题文件按需读取。记忆分 4 类：user（用户画像）、feedback（行为纠正/确认）、project（项目进展）、reference（外部指针）。同一 git repo 的所有 worktree 共享 memory 目录。

### Claim: CLAUDE.md 最佳实践——精简行为规则 + 引用详细文档
- **ID**：claude-code-memory-system-c03
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Memory https://code.claude.com/docs/en/memory ：CLAUDE.md 超 200 行消耗更多上下文并可能降低遵循度，建议路径规则或精简

> CLAUDE.md 每次对话完整加载占用上下文窗口。最佳实践：只保留行为规则摘要和 Agent 路由表，详细格式规范/工作流程通过 reference 指向 agent 文件和项目文档。本 vault 从 176 行精简到 98 行后效果更好。

### Claim: Subagent Memory 为 Agent 提供独立的跨 Session 记忆空间
- **ID**：claude-code-memory-system-c04
- **来源**：[[Claude-Code系列05：六层记忆体系]]、[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Claude Code Docs: Create custom subagents https://code.claude.com/docs/en/sub-agents ：memory 字段取值 user/project/local，启动时注入 MEMORY.md 前 200 行或 25KB

> Agent 定义文件中配置 `memory:` 字段可获得独立记忆：`project`（提交到 git）、`local`（gitignored）、`user`（跨项目）。每个 Subagent 启动时加载自己的 MEMORY.md 前 200 行。适用于需要跨 Session 追踪状态的 Agent（如知识提取器追踪已处理的日记）。

### Claim: 两家从不同方向得出同一分层——会过时、可被核对的事实放记忆，必须遵守的规则放进 git 里的指令文件；Dreaming 仓库定制是把"记忆提权"自动化
- **ID**：claude-code-memory-system-c05
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **置信度**：0.8
- **状态**：active

> Claude Code 一侧：auto memory 以"可能相关、酌情参考"的语气注入，写在里面的行为规则会被忽略，所以行为规则要提权到 CLAUDE.md 或 rules。Copilot 一侧：官方文档明说存储的事实经模型判断后才使用、citations 核对不是系统保证，需要稳定执行的用 custom instructions。Copilot Dreaming 分析历史会话后对 instructions / skills 开 PR，就是把"记忆提权到指令文件"自动化，门控是 PR 人审；本库的 memory-review 定期审查并手动提权，相当于手工版 Dreaming，门控是本人。通用的记忆核对、投票、过期机制见 [[agent-memory-lifecycle]]。

### Claim: 压缩之后不是所有指令都还在——根目录 CLAUDE.md、用户级 CLAUDE.md、MEMORY.md 索引与无 paths 的 rules 从磁盘重新注入；子目录 CLAUDE.md、带 paths 的 rules、skill 描述列表会丢，必须长期生效的规则不能放在后者
- **ID**：claude-code-memory-system-c06
- **来源**：[[Claude-Code系列05：六层记忆体系]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 加载策略：CLAUDE.md 全文常驻、`@import` 启动时全量展开（最多 5 层）；MEMORY.md 只加载前 200 行 / 25KB，主题文件不加载，由模型用 Read 按需读；skill 启动时只加载一行描述（合计约 450 tokens），调用时才展开全文。压缩时：根目录与用户级 CLAUDE.md、MEMORY.md 索引、无 `paths:` 的 rules 从磁盘重新注入；子目录 CLAUDE.md 与带 `paths:` 的 rules 丢失，下次读到匹配文件才重载；skill 描述列表丢失；已调用的 skill 正文重新注入但有上限（每个 5K、合计 25K，最旧的先丢）。多层 CLAUDE.md 是拼接而不是语义合并——确定性优于智能性，代价是没有去重、没有条件加载。产品行为会随版本变化，具体数字以官方文档为准。

### Claim: Memory 加载进上下文也不等于会被遵守——系统给 CLAUDE.md 的 framing 是"必须照做、覆盖默认行为"，给 Memory 的是"可能相关也可能不相关"；行为规则放 Memory 会输给模型的默认策略，所以行为规则要提权到 CLAUDE.md，Memory 只放背景知识
- **ID**：claude-code-memory-system-c07
- **来源**：[[Claude-Code系列05：六层记忆体系]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> 亲历案例：Memory 里写着"认证网页用 Playwright、不要先试 WebFetch"，模型仍按默认策略先试 tavily、再试 WebFetch、最后才用 Playwright，浪费两次。根因不在加载机制而在 framing：模型按"MUST follow"与"may or may not be relevant"自动设定优先级，Memory 规则与默认行为冲突时默认行为胜出。由此得出两类信息的放法——行为规则（遇到 X 必须做 Y）需要强约束，放 CLAUDE.md / rules，绝对禁止类再评估 hook；背景知识（用户画像、项目上下文、资源指针）只需被了解，留在 Memory。提权触发：反馈含"必须 / 不要 / 禁止"、Memory 规则被违反过一次、用户说"绝对不要"。本库的记忆提权协议即源于此。

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 4

## 关联概念

- [[claude-code-extension-system]] — `extends` Memory 系统与 Skills/Agents/Commands 扩展层协同工作
- [[claude-code-agent-subagent]] — `uses` Subagent Memory 依赖 Agent/Subagent 进程隔离架构
- [[personal-knowledge-compiler]] — `grounds` PKC 的 Auto Memory 和 Agent 记忆是知识编译系统的持久化基础
- [[context-engineering]] — `implements` 压缩后从磁盘重新注入规则，是"不删原件、只换工作集"的上下文压缩做法
- [[terminal-multiplexer-for-ai]] — `uses` tmux 持久会话与 Session 记忆互补
- [[global-workspace-llm]] — `contrasts` 外置记忆（文件/上下文）与模型内生工作空间（J-space）是两种不同层次的"状态保持"
- [[agent-memory-lifecycle]] — `contrasts` 前者靠分层与人工提权管理记忆，本页靠核对、投票、过期自动管理

## 来源日记

- [[Claude-Code系列05：六层记忆体系]] — 六层记忆体系的原文：加载策略、压缩存活规则、Memory 与 CLAUDE.md 的 framing 差异
- [[2026-04-13-周一]] — Claude Code 记忆全景文章创作、Memory 文件结构分析
- [[GitHub-Copilot系列02：Memory、Dreaming与自我改进]] — Copilot 文档与 Claude Code 踩坑得出同一"事实 vs 规则"分层（2026-11-03）
