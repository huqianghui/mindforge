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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[claude-code-memory-system-c01]] Claude Code 记忆体系分为六层，每层职责不同（可用 · active）
- [[claude-code-memory-system-c02]] Auto Memory 是 Claude Code 最独特的跨 Session 记忆机制（可用 · active）
- [[claude-code-memory-system-c03]] CLAUDE.md 最佳实践——精简行为规则 + 引用详细文档（可用 · active）
- [[claude-code-memory-system-c04]] Subagent Memory 为 Agent 提供独立的跨 Session 记忆空间（可用 · active）
- [[claude-code-memory-system-c05]] 两家从不同方向得出同一分层——会过时、可被核对的事实放记忆，必须遵守的规则放进 git 里的指令文件；Dreaming 仓库定制是把"记忆提权"自动化（待验证 · active）
- [[claude-code-memory-system-c06]] 压缩之后不是所有指令都还在——根目录 CLAUDE.md、MEMORY.md 索引与无 paths 的 rules 从磁盘重新注入；子目录 CLAUDE.md、带 paths 的 rules 会丢到下次按需重载，必须长期生效的规则不能放在后者（可用 · active）
- [[claude-code-memory-system-c07]] Memory 加载进上下文也不等于会被遵守——系统给 CLAUDE.md 的 framing 是"必须照做、覆盖默认行为"，给 Memory 的是"可能相关也可能不相关"；行为规则放 Memory 会输给模型的默认策略，所以行为规则要提权到 CLAUDE.md，Memory 只放背景知识（已验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 2 条：修订 2（c06 c07）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 4

## 关联概念

- [[claude-code-agent-subagent]] — `uses` Subagent Memory 依赖 Agent/Subagent 进程隔离架构（候选）
- [[personal-knowledge-compiler]] — `grounds` PKC 的 Auto Memory 和 Agent 记忆是知识编译系统的持久化基础（候选）
- [[context-engineering]] — `implements` 压缩后从磁盘重新注入规则，是"不删原件、只换工作集"的上下文压缩做法
- [[global-workspace-llm]] — `contrasts` 外置记忆（文件/上下文）与模型内生工作空间（J-space）是两种不同层次的"状态保持"（候选）
- [[agent-memory-lifecycle]] — `implements` 
- [[agent-harness]] — `part-of` 一个具体 harness（Claude Code）的记忆与指令加载子系统

## 来源日记

- [[Claude-Code系列05：六层记忆体系]] — 六层记忆体系的原文：加载策略、压缩存活规则、Memory 与 CLAUDE.md 的 framing 差异
- [[2026-04-13-周一]] — Claude Code 记忆全景文章创作、Memory 文件结构分析
- [[GitHub-Copilot系列02：Memory、Dreaming与自我改进]] — Copilot 文档与 Claude Code 踩坑得出同一"事实 vs 规则"分层（2026-11-03）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 claude-code-memory-system `part-of` agent-harness；去掉关系 claude-code-memory-system `extends` claude-code-extension-system｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a776fb07
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜新增关系 claude-code-memory-system `implements` agent-memory-lifecycle；去掉关系 claude-code-memory-system `contrasts` agent-memory-lifecycle｜—｜改类型 contrasts → implements，新增关系 [[claude-code-memory-system]] `implements` [[agent-memory-lifecycle]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 47f4ef80
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claude-code-memory-system]] `implements` [[agent-memory-lifecycle]]｜—｜批准关系 [[claude-code-memory-system]] `implements` [[agent-memory-lifecycle]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 47f4ef80
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 claude-code-memory-system `contrasts` global-workspace-llm｜—｜改为候选 [[claude-code-memory-system]] `contrasts` [[global-workspace-llm]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e55bf23b
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 claude-code-memory-system `grounds` personal-knowledge-compiler｜—｜改为候选 [[claude-code-memory-system]] `grounds` [[personal-knowledge-compiler]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 49114ade
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claude-code-memory-system]] `implements` [[context-engineering]]｜—｜批准关系 [[claude-code-memory-system]] `implements` [[context-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 49114ade
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 claude-code-memory-system `uses` claude-code-agent-subagent｜—｜改为候选 [[claude-code-memory-system]] `uses` [[claude-code-agent-subagent]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f2c7d166
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 claude-code-memory-system `uses` terminal-multiplexer-for-ai｜—｜改为候选 [[claude-code-memory-system]] `uses` [[terminal-multiplexer-for-ai]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3cd9ee8a
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 claude-code-memory-system `uses` terminal-multiplexer-for-ai｜—｜退役 [[claude-code-memory-system]] `uses` [[terminal-multiplexer-for-ai]]：说明是互补不是依赖：一个是模型侧信息持久化，一个是进程侧会话保活（2026-12-28 /evolve-wiki 逐条确认）｜校验 647e89bc
