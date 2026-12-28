---
title: "Agent Zero"
created: "2026-05-07"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - agent
  - autonomy
  - ai-os
aliases:
  - "agent0"
  - "Agent Zero Framework"
related:
  - "[[cybernetics-agent-design]]"
  - "[[harness-engineering]]"
  - "[[hermes-agent]]"
  - "[[openclaw-agent-gateway]]"
  - "[[skill-hub-ecosystem]]"
---

# Agent Zero

## 摘要

Agent Zero 是 agent0ai 开源的自主 AI Agent 框架，核心理念为 **prompt-defined autonomous computer operator**——最大化 Agent 自由度而非 Harness 可控性。它代表 "AI OS / autonomous runtime" 一派（与 Devin、Manus、Open Interpreter 同属极端自主路线）。其真正价值不在于学习如何构建 Agent，而在于**暴露了无约束 Agent 的失败模式**——context drift、endless loops、token explosion、memory corruption——从反面论证了 Harness 的必要性。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-zero-c01]] Agent Zero 代表 Agent 设计哲学中的"极端自主"端（可用 · active）
- [[agent-zero-c02]] 三种 Agent 设计哲学形成光谱——自主性 vs 确定性 vs 自我改进（待验证 · active）
- [[agent-zero-c03]] Agent Zero 的核心问题是 Harness 太弱——自由 ≠ 稳定（待验证 · active）
- [[agent-zero-c04]] Agent Zero 的真正学习价值是"暴露问题"而非"提供方案"（待验证 · active）
- [[agent-zero-c05]] SKILL.md 已成多家主流 agent/IDE 采纳的跨平台开放标准（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、长效 3
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 1（"极端自主"端按官方 README，0.7→0.8）

## 关联概念

- [[harness-engineering]] — `grounds` Agent Zero 从反面论证了 Harness 必须存在（候选）
- [[hermes-agent]] — `contrasts` 三种 Agent 哲学之一：self-improving cognitive loop
- [[openclaw-agent-gateway]] — `contrasts` 三种 Agent 哲学之一：stable runtime + enterprise gateway

## 来源日记

- [[2026-05-07-周四]] — 学习和对比 Agent Zero，与 ChatGPT 讨论得出三种 Agent 哲学框架

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-zero `extends` skill-hub-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 437a0627
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-zero]] `contrasts` [[hermes-agent]]｜—｜批准关系 [[agent-zero]] `contrasts` [[hermes-agent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 437a0627
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-zero]] `contrasts` [[openclaw-agent-gateway]]｜—｜批准关系 [[agent-zero]] `contrasts` [[openclaw-agent-gateway]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 437a0627
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-zero `grounds` cybernetics-agent-design｜—｜改为候选 [[agent-zero]] `grounds` [[cybernetics-agent-design]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 9b994849
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-zero `grounds` harness-engineering｜—｜改为候选 [[agent-zero]] `grounds` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 51d2e2c8
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 agent-zero `grounds` cybernetics-agent-design｜—｜退役 [[agent-zero]] `grounds` [[cybernetics-agent-design]]：Agent Zero 缺负反馈约束是反例不是依据，产品与设计理论层面不同（2026-12-28 /evolve-wiki 逐条确认）｜校验 372657e4
