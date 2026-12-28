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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[claude-code-agent-subagent-c01]] Agent 和 Subagent 是同一个东西的两面（可用 · active）
- [[claude-code-agent-subagent-c02]] Subagent 的上下文与主 session 隔离、只返回摘要；fork 是例外，继承父对话（可用 · active）
- [[claude-code-agent-subagent-c03]] "Process isolation gives context isolation for free"（可用 · active）
- [[claude-code-agent-subagent-c04]] Teammate 对应官方的 Agent teams：队友有独立上下文、可以互发消息、共享任务列表，由 lead 协调；名字加 JSONL 收件箱的做法是教学实现（可用 · active）
- [[claude-code-agent-subagent-c05]] Claude Code 官方是 subagent 与 Agent teams 两档；Subagent / Runtime Task / Teammate 三层只作分析框架，Runtime Task 是 subagent 的后台运行方式（可用 · active）
- [[claude-code-agent-subagent-c06]] Subagent 是对上下文膨胀的架构级回答——与其让一个上下文不断变大再压缩，不如把子任务放进独立上下文，只带回摘要；摘要也是有损的，要完整结果就让它写文件（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[agent-loop-architecture]]：[[claude-code-agent-subagent-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 01：新增"subagent 是对上下文膨胀的架构级回答"一条。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2

## 关联概念

- [[agent-loop-architecture]] — `uses` Subagent 和 Teammate 都运行独立的 Agent Loop 实例
- [[harness-engineering]] — `implements` 用进程级 Context 隔离、任务委派与结构化通信落实 Harness 设计
- [[claude-code-extension-system]] — `uses` Agent 是扩展体系的第三层
- [[code-reuse-in-agent-era]] — `constrains` Subagent 上下文隔离加剧了复用困难
- [[code-reuse-four-layer-defense]] — `constrains` Subagent 的上下文隔离加剧了复用困难，四层防线要应对这一点

## 来源日记

- [[Claude-Code系列03：Agent、Subagent与Teammate]] — 架构解析（含 Teammate 详解）
- [[Claude-Code系列02：learn-claude-code|learn-claude-code]] — 进程隔离洞察
- [[2026-04-16-周四]] — 再次学习 Claude Code 原理，Teammate 概念补充
- [[Claude-Code系列01：核心概念与设计哲学]] — subagent 作为上下文防火墙的取舍

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 claude-code-agent-subagent `constrains` code-reuse-four-layer-defense｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 fa698618
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 claude-code-agent-subagent `implements` harness-engineering；去掉关系 claude-code-agent-subagent `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ead96674
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claude-code-agent-subagent]] `constrains` [[code-reuse-in-agent-era]]｜—｜批准关系 [[claude-code-agent-subagent]] `constrains` [[code-reuse-in-agent-era]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ead96674
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 claude-code-agent-subagent `contrasts` model-routing｜—｜改为候选 [[claude-code-agent-subagent]] `contrasts` [[model-routing]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e41b629d
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[claude-code-agent-subagent]] `uses` [[claude-code-extension-system]]｜—｜批准关系 [[claude-code-agent-subagent]] `uses` [[claude-code-extension-system]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e41b629d
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜批准关系 claude-code-agent-subagent `contrasts` model-routing｜—｜批准关系 [[claude-code-agent-subagent]] `contrasts` [[model-routing]]：按 agent 固定配模型 vs 按 task 动态路由，两种粒度二选一（2026-12-28 /evolve-wiki 逐条确认）｜校验 ead96674
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 claude-code-agent-subagent `contrasts` model-routing｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 9a00a105
