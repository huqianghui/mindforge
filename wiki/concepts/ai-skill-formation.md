---
title: "AI Impact on Skill Formation"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - ai-impact
  - education
  - skill
aliases:
  - "AI 对技能形成的影响"
related:
  - "[[one-person-team]]"
  - "[[spec-driven-development]]"
  - "[[harness-engineering]]"
  - "[[human-ai-collaboration]]"
  - "[[judgment-ledger]]"
  - "[[critical-thinking]]"
---

# AI Impact on Skill Formation

## 摘要

研究表明 AI 辅助编程在提升完成速度的同时降低了约 17% 的技能形成——AI 交互时间抵消了编码速度增益。对常规知识工作，AI "拉高下限"（低技能者受益最多）；对复杂决策工作，AI "放大差距"（高手提升、新手反降）。AI 是现有能力的放大器而非均衡器。

这些研究测到的多是"新能力没长出来"，不是已有能力退化。应对的思路是一间"健脑房"：分清可以放手的"脚力"和必须自己保持的"核心力量"，把"先判断、再被结果纠正"单独拿出来练，让 AI 当教练、不当代练。本页是 [[human-ai-collaboration]] 里人这一侧的部分。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-skill-formation-c01]] AI 辅助编程降低约 17% 的技能形成（可用 · active）
- [[ai-skill-formation-c02]] AI 对不同复杂度工作的影响截然不同（可用 · active）
- [[ai-skill-formation-c03]] Vibe Coding 超越了论文实验设定（待验证 · active）
- [[ai-skill-formation-c04]] 论文的六种 AI 使用模式不是六种人，而是同一个工作流里不同阶段的选择——问题不是"你是哪种人"，而是"什么时候用什么模式"（待验证 · active）
- [[ai-skill-formation-c05]] 当 agent 能写全部代码时，论文保留的三个评估维度要重新定义——概念理解用来写 Spec，代码阅读改成设计验证体系，调试改成诊断 Prompt 与 Spec 的偏差（待验证 · active）
- [[ai-skill-formation-c06]] 监督扩展的护栏可以分层工程化，人只守最后一层——但新人、新领域、安全关键系统、商业建议四种情况下论文的警告仍然直接成立（待验证 · active）
- [[ai-skill-formation-c07]] Trio 实验说明的是新能力没长出来，不是已有能力在退化——它测的是学一个陌生库后的短期掌握，调试题差距最大；长期会怎样、能否迁移到架构判断，这项实验没有测（可用 · active）
- [[ai-skill-formation-c08]] AI 时代需要一间"健脑房"——像健身房把劳动里长肌肉的刺激单独拿出来练，健脑房练的是"先自己做判断、再被结果纠正"那一下，而不是回去从零手写代码（待验证 · active）
- [[ai-skill-formation-c09]] 能力分"脚力"和"核心力量"——记 API、写样板、排版、搬运资料、心算可以放手；专注、先想后看、定义问题、估算、表达、品味和对自己判断的觉察必须自己保持，因为驾驭 AI 本身就靠它们（待验证 · active）
- [[ai-skill-formation-c10]] 先自己做一遍再看 AI 讲解，学到的最多——1200 人的预注册实验里，LLM 讲解比只看正确答案学得更多，先尝试后看讲解的那组收益最大，先看讲解再做的也有收益但小一些（可用 · active）
- [[ai-skill-formation-c11]] 让 AI 当教练、不当代练——"举重的是谁，肌肉就长在谁身上"；训练按先举再看、逐步加量、能计量、有乐趣四条设计（待验证 · active）
- [[ai-skill-formation-c12]] 被 AI 超越的领域，人不一定退场，也可能被带着往前走——AlphaGo 之后职业棋手的着法质量显著提高，没人下过的新着法变多，且新着法与高质量相关联（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-13：/extract-knowledge 收入《与 AI 相处之道 系列 03：AI 时代的健脑房》：新增 6 条（Trio 的读法、健脑房、脚力与核心力量、先做后看、教练不代练、围棋）；三项外部研究逐篇对照摘要核对。上挂伞形页 [[human-ai-collaboration]]。
- 2026-11-24：/extract-knowledge 补抽论文笔记（按书、论文、文章按同一标准提取的原则补抽偏薄内容）：stale 的"不同复杂度工作"一条修订为"论文引用的已有研究"并恢复 active；新增六种模式按阶段使用、三个评估维度重新定义、护栏分层与警告仍成立的场景三条。

- **2026-08-16**：全部 3 条 Claims 证据停在 2026-04-13（frontmatter `updated` 07-07 但未更新证据），维护标 stale，等新证据复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 1、长效 1

## 关联概念

- [[spec-driven-development]] — `uses` 概念理解的新用途是写出精准的 Spec，代码阅读让位于 Spec 驱动的验证体系（候选）
- [[harness-engineering]] — `constrains` 新人、新领域、安全关键场景下不能把验证全部交给 harness
- [[human-ai-collaboration]] — `part-of` 人机协作里人这一侧：协作中人的能力会不会流失、怎么练
- [[critical-thinking]] — `uses` 核心力量里的先想后看、定义问题、对自己判断的觉察，练法在思考训练那边

## 关联方法

- [[judgment-ledger]] — `uses` 健脑房里"能计量"那一条的具体做法

## 来源日记

- [[2026-03-18-How-AI-Impacts-Skill-Formation]] — 论文精读笔记
- [[与AI相处之道系列03：AI时代的健脑房]] — 健脑房类比、脚力与核心力量、教练不代练、三项外部研究

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ai-skill-formation `part-of` human-ai-collaboration｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 47f86a66
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[ai-skill-formation]] `constrains` [[harness-engineering]]｜—｜批准关系 [[ai-skill-formation]] `constrains` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 47f86a66
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-skill-formation `contrasts` one-person-team｜—｜改为候选 [[ai-skill-formation]] `contrasts` [[one-person-team]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5ec156f5
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[ai-skill-formation]] `uses` [[critical-thinking]]｜—｜批准关系 [[ai-skill-formation]] `uses` [[critical-thinking]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5ec156f5
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[ai-skill-formation]] `uses` [[judgment-ledger]]｜—｜批准关系 [[ai-skill-formation]] `uses` [[judgment-ledger]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 5ec156f5
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-skill-formation `uses` spec-driven-development｜—｜改为候选 [[ai-skill-formation]] `uses` [[spec-driven-development]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 608424ac
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 ai-skill-formation `contrasts` one-person-team｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 ebb7f39d
