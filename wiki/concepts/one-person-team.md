---
title: "One Person Team"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - ai-productivity
  - architect
aliases:
  - "一人团队"
  - "One Person Team"
related:
  - "[[ai-skill-formation]]"
  - "[[forward-deployed-engineer]]"
  - "[[oh-my-claude-code]]"
---

# One Person Team

## 摘要

AI 正在重新定义技术角色的能力边界，一个掌握 AI 编排能力的架构师可以借助工具链独立完成之前需要多人团队协作的工作。核心技能从手动编码转变为 Prompt Engineering / AI Orchestration / Skill-Flow Design / Context Engineering。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[one-person-team-c01]] AI 重新定义了 Cloud Solution Architect 的角色边界（待验证 · active）
- [[one-person-team-c02]] 架构师核心价值从"亲自写代码"转变为"驾驭 AI 的能力"（待验证 · active）
- [[one-person-team-c03]] GSD + Superpowers 是 L2 项目中社区最推荐的个人开发者组合（待验证 · active）
- [[one-person-team-c04]] 团队形态收敛为 2-3 人精英组 + AI Agent 编队——协调通过 Spec 不通过会议（待验证 · active）
- [[one-person-team-c05]] AI Native 是结构性条件而不是技术选型——人才密度高、决策链短、容错承受力强、协调开销低四个条件缺一不可；技术服务团队往这个方向走，按认知、文化、工程、组织四层递进，层与层之间是乘法（待验证 · active）
- [[one-person-team-c06]] AI Native Team 的前提是每个成员先成为 AI Native Person——用 AI 学习而不是用 AI 免学；三个特征是保持认知主权、把学到的东西编译沉淀、持续扩展能力边界；个人这一项为零，后面的工程体系和组织模式都是零（待验证 · active）
- [[one-person-team-c07]] 推进团队 AI 化要"不教工具、教范式"——在真实交付里把约束工程化，每做一个项目约束系统就积累一层；交付物从代码扩展到客户能自己运行的 harness（待验证 · active）
- [[one-person-team-c08]] 对技术服务团队，"毛利率"实际是人才单位时间的产出价值——AI 化是把现有架构师升级的内生进化，不是外部抢人才的军备竞赛；落地先从高频、模式化的交付环节突破（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽第二批：构建 AI-Native CSU Team +3（AI Native Person 三特征、不教工具教范式、技术服务团队的"毛利率"）。
- 2026-11-16：完备性补抽 [[构建AI-Native-CSU-Team]]，新增 1 条 Claim。
- 2026-08-04：从 FDE 职业进化论补充团队形态收敛证据（2-3 人精英组 + Agent 编队、Spec 代替会议），页面获得新活跃证据。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、长效 3
- 2026-12-13：/loop-revalidate（Loop⑥）——待定 1（GSD + Superpowers 社区推荐，连续两轮无一手来源，建议裁决）

## 关联概念

- [[oh-my-claude-code]] — `uses` OMC 的 Autopilot 模式助力一人团队（候选）
- [[ai-skill-formation]] — `contrasts` AI 技能形成的放大器效应与一人团队模式的张力（候选）

## 来源日记

- [[构建AI-Native-CSU-Team]] — AI Native 的结构性条件与技术服务团队的四层递进
- [[Vibe-Coding系列02：架构师视角的Harness实践|Vibe Coding系列02]] — 架构师角色转变
- [[Vibe-Coding系列04：流程框架选择指南|Vibe Coding系列04]] — 框架组合实践
- [[FDE职业进化论]] — 2-3 人精英组 + Agent 编队、Spec 代替会议（2026-05-30）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 one-person-team `extends` forward-deployed-engineer｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a51430f2
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 one-person-team `contrasts` ai-skill-formation｜—｜改为候选 [[one-person-team]] `contrasts` [[ai-skill-formation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6aba659d
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 one-person-team `uses` oh-my-claude-code｜—｜改为候选 [[one-person-team]] `uses` [[oh-my-claude-code]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e3913109
