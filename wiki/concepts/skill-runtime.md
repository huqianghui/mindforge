---
title: "Skill Runtime"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - skill
  - runtime
  - agent
aliases:
  - "Skill Runtime"
  - "Skill 运行时"
related:
  - "[[agent-runtime]]"
  - "[[context-explosion]]"
  - "[[context-projection]]"
  - "[[cybernetics-agent-design]]"
---

# Skill Runtime

## 摘要

Skill Runtime 是解决 Context 爆炸问题的范式方案：从 document-centric（全量拼接）迁移到 capability-centric（按需投影）。核心流程是"query → intent parse → skill match → context projection → execution"。Context 是声明式的（YAML schema 定义 I/O/依赖），而非全量拼接的文档。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[skill-runtime-c01]] 行业缺失的方案是 Skill Runtime 模式（待验证 · active）
- [[skill-runtime-c02]] Skill Runtime 的 context 是声明式的（待验证 · active）
- [[skill-runtime-c03]] 评估 Agent system 能否 scale 的 5 个自检问题（待验证 · active）
- [[skill-runtime-c04]] SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化（可用 · active）
- [[skill-runtime-c05]] Agent Skills 规范只定义包格式不定义执行环境——scripts 层是 skill 可移植性的隐藏断层（可用 · active）
- [[skill-runtime-c06]] 托管 runtime 下 skill 脚本的四条实操策略——最小公分母、降级路径、重依赖走 MCP、探针实测（待验证 · active）
- [[skill-runtime-c07]] 纯 skill 意味着约束力从 L1 降到 L2/L3——硬门禁场景仍需 hook 兜底（待验证 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[context-projection]]：[[skill-runtime-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：SEP-2640 提供协议层证据——skill=MCP Resource + progressive disclosure 三步，本页"按需投影"范式获得标准化路径，页面由 stale 注入新活跃证据。
- 2026-08-30：注入系列14 约束力分级 Claim（skill=L2/L3 说服、hook=L1 强制，载体决定强制力上限）。
- 2026-08-10：从 Copilot Studio 三 harness 讨论补充 scripts 层可移植性断层——规范只管包格式不管执行环境，与 SEP-2640 的约束同构（指令层依赖 harness 实现注入点，脚本层依赖 runtime 提供解释器）；沉淀托管 runtime 下的四条实操策略。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、长效 5

## 关联概念

- [[context-explosion]] — `addresses` Skill Runtime 是 Context 爆炸的解法方向
- [[context-projection]] — `implements` Skill Runtime 的 Selection Layer 实现上下文投影
- [[cybernetics-agent-design]] — `contrasts` 控制论框架中 Skill Runtime 对应缺位的 L5 状态观测层（候选）

## 来源日记

- [[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]] — Skill Runtime 范式提出
- [[Foundry-Toolbox与Skills解析]] — SEP-2640、skill=MCP Resource、progressive disclosure 三步（2026-07-30）
- [[2026-08-10-周一]] — skill scripts 可移植性断层、各托管 runtime 环境差异实测、四条实操策略（2026-08-10）

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[skill-runtime]] `addresses` [[context-explosion]]｜—｜批准关系 [[skill-runtime]] `addresses` [[context-explosion]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 99791c5b
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[skill-runtime]] `contrasts` [[agent-runtime]]｜—｜批准关系 [[skill-runtime]] `contrasts` [[agent-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 99791c5b
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 skill-runtime `contrasts` cybernetics-agent-design｜—｜改为候选 [[skill-runtime]] `contrasts` [[cybernetics-agent-design]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c425d1cc
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 skill-runtime `contrasts` agent-runtime｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 823b46eb
