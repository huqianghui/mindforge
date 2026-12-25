---
title: "Continually Self-Improving AI"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - ai-research
  - entigraph
  - sbp
  - self-improving
  - continual-learning
  - test-time-adaptation
aliases:
  - "持续自我改进 AI"
  - "EntiGraph"
  - "SBP"
related:
  - "[[advantage-function]]"
  - "[[bitter-lesson]]"
  - "[[online-learning]]"
  - "[[rag-architecture-comparison]]"
---

# Continually Self-Improving AI

## 摘要

当前 LLM 面临三个根本限制：静态权重、有限人类数据依赖、人类设计的训练算法。EntiGraph 通过实体-关系合成语料 + 持续预训练，用比传统 CPT 小约 10,000 倍的源语料实现接近 RAG 的性能。SBP（Synthesis-Based Pretraining）使用高熵训练目标提升跨文档关系建模能力。EntiGraph + RAG 优于纯 RAG，证明知识内化与检索增强互补而非竞争。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[continual-self-improving-ai-c01]] LLM 面临三个根本限制（可用 · active）
- [[continual-self-improving-ai-c02]] EntiGraph 用极小源语料实现接近 RAG 的性能（可用 · active）
- [[continual-self-improving-ai-c03]] EntiGraph + RAG 优于纯 RAG（可用 · active）
- [[continual-self-improving-ai-c04]] SBP 通过学习文档间关系合成新语料（可用 · active）
- [[continual-self-improving-ai-c05]] CL-RL 四篇全景——一刀切在「改不改 base 参数」（可用 · active）
- [[continual-self-improving-ai-c06]] skill 应「用完即消失」——Agent 应「成为技能」而非「依赖技能」（可用 · active）
- [[continual-self-improving-ai-c07]] 持续学习的最优架构很可能是 hybrid——短期 JitRL + 长期 LifeSkill（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[rag-architecture-comparison]]：[[continual-self-improving-ai-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-07-07：从 JitRL / LifeSkill 两篇论文解读补充 CL-RL 四篇全景（一刀切在改不改参数）、skill 内化（用完即消失）、hybrid 最优架构三条 Claim，把本页从 EntiGraph/SBP（离线合成语料）延伸到部署后持续学习的 test-time 前沿。
- 2026-09-06：镜像冗余边清理——删除本页指向 [[reinforcement-learning]] 的 `uses` 行（对方页已声明 `extends`，有向关系单侧保留）。
- 2026-09-28：注入 FinOps 系列 02 Claim——RSI 术语澄清 + 与数据飞轮三维对照 + "进内圈判据=写得出验证器"；RSI 作本页别名收入（维持 09-23 不独立建页裁决），[[data-flywheel]] 建页后本页承接"内圈"一侧。
- 2026-10-24：[[recursive-self-improvement]] 独立建页（解除 RSI 别名 HOLD）。RSI / Recursive Self-Improvement / 递归自我改进三个别名移出；两条 RSI Claim（Dream-RSI 三层正交坐标、FinOps 02 术语澄清与飞轮对照）原样迁到新页。本页回到持续学习主题（EntiGraph/SBP、CL-RL 四篇、skill 内化、hybrid 架构）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、待定 2、确认 2
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 2（EntiGraph 与 LifeSkill OSI，arXiv 2409.07431、2606.04815 全文核对）

## 关联概念

- [[rag-architecture-comparison]] — `contrasts` EntiGraph 合成数据持续预训练与 RAG 的对比
- [[advantage-function]] — `uses` JitRL 用非参数 kNN 估 advantage 做 test-time 策略改进（候选）

## 来源日记

- [[2026-03-22-Continually-Self-Improving-AI]] — 论文精读
- [[FinOps系列02：数据飞轮与RSI]] — RSI 定义与术语边界、飞轮 vs RSI 三维、内圈 = 中圈自动化版本、进内圈判据（2026-09-26；相关 Claim 已于 2026-10-24 迁至 [[recursive-self-improvement]]）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 continual-self-improving-ai `extends` bitter-lesson；去掉关系 continual-self-improving-ai `extends` online-learning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6d9f2c54
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜新增关系 continual-self-improving-ai `contrasts` rag-architecture-comparison；去掉关系 continual-self-improving-ai `uses` rag-architecture-comparison｜—｜改类型 uses → contrasts，新增关系 [[continual-self-improving-ai]] `contrasts` [[rag-architecture-comparison]]：c02/c03 是对比不是使用｜校验 b5f83813
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 continual-self-improving-ai `uses` advantage-function｜—｜改为候选 [[continual-self-improving-ai]] `uses` [[advantage-function]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a48ca34d
