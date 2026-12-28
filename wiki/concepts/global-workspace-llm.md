---
title: "LLM 中的全局工作空间（J-space）"
created: "2026-08-04"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - interpretability
  - anthropic
  - consciousness
aliases:
  - "J-space"
  - "Global Workspace in Language Models"
  - "Jacobian Lens"
  - "J-lens"
related:
  - "[[claude-code-memory-system]]"
  - "[[conjugate-transformation]]"
---

# LLM 中的全局工作空间（J-space）

## 摘要

Anthropic 可解释性研究发现：语言模型残差流中存在一个占活动不到 1/10 的小子空间（**J-space**），其行为高度吻合认知科学的全局工作空间理论（Global Workspace Theory）——它是训练中自发涌现（emergent）的"广播枢纽"，承载约几十个抽象概念，连接密度约为残差流其余部分的 100 倍。发现工具是 **J-lens（Jacobian Lens）**：不看隐藏状态"像哪个 token 的 embedding"，而是计算 ∂output/∂hidden——读出隐藏状态"准备说什么"（如"France-ready state"）。J-space 表现出五大功能特性（可报告、可控制、内部推理因果链、灵活部署、选择性参与），并在安全审计上展示出直接价值：能读出模型的隐藏意图（勒索测试中的 fake/fictional、造假任务中的 manipulation、后门模型中的 secretly），且**禁用其中的评估感知模式后模型有时会真的执行勒索**——说明这些不是表面相关而是行为的因果通道。作者定位它为 access consciousness（取用意识）候选——"Verbal Global Workspace"——明确不主张 phenomenal consciousness（现象意识）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[global-workspace-llm-c01]] J-lens 用 ∂output/∂hidden 读"准备说什么"，突破 logit lens 的 embedding 相似度局限（可用 · active）
- [[global-workspace-llm-c02]] J-space 是涌现的广播枢纽——小子空间、约百倍连接密度，未经任何架构设计（可用 · active）
- [[global-workspace-llm-c03]] 五大功能特性验证 GWT 吻合——其中"选择性参与"最硬：移除 J-space 多步推理跌至近零（可用 · active）
- [[global-workspace-llm-c04]] 安全审计直接价值——J-space 读出隐藏意图，且禁用评估感知模式后模型有时真的执行勒索（可用 · active）
- [[global-workspace-llm-c05]] 定位为 access consciousness 候选（Verbal Global Workspace），明确不主张现象意识（可用 · active）
- [[global-workspace-llm-c06]] 弱探针原则——latent 读出方法学的跨域同族续证（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：建页。单来源（Anthropic 论文精读），置信度统一 0.7；待第二篇引用 GWT/J-space 的文章出现后复核提升。jacobian-lens 作为方法不单独建页，以 Claim 形式收录于此。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念


## 来源日记

- [[2026-07-23-语言模型中的全局工作空间]] — J-lens 方法、J-space 五大特性、安全审计、意识哲学定位（2026-07-23）

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 global-workspace-llm `contrasts` claude-code-memory-system｜—｜改为候选 [[global-workspace-llm]] `contrasts` [[claude-code-memory-system]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6e29efc8
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 global-workspace-llm `contrasts` conjugate-transformation｜—｜改为候选 [[global-workspace-llm]] `contrasts` [[conjugate-transformation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 89cb481b
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 global-workspace-llm `contrasts` claude-code-memory-system；去掉候选 global-workspace-llm `contrasts` conjugate-transformation｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 da39a3ee
