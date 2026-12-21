---
title: "更细的判据是「学到的知识存在哪」——存储位面"
id: online-learning-c06
tags:
  - wiki
  - claim
---

### Claim: 更细的判据是「学到的知识存在哪」——存储位面
- **ID**：online-learning-c06
- **关于**：[[online-learning]]
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 比二值的"改没改参数"更有信息量的轴是「**学到的知识存哪、什么范围生效、是否持久化、跟权重耦不耦合**」。按这根"存储位面"轴排开：prompt/in-context reflection（存 context window，出窗口即丢，解耦）< RAG/长期记忆（外部向量库，持久，全局，解耦）< JitRL memory（外部 $(s,a,G)$ 库，持久，全局但只在相似 state 局部生效，解耦）< LoRA（adapter 权重，持久，全局改分布，绑 base 架构）< 全量微调/在线 policy gradient（base 权重，永久，绑死这个模型）。JitRL 那些"看起来神奇"的性质——可移植（换 base 模型 memory 照用）、可外科式删除坏经验、无灾难性遗忘（append 不 overwrite）——全都来自"知识存外部持久库、与权重解耦"这一个事实。这根轴把 JitRL / XSkill / CURATOR / LifeSkill 连成一张图：前三者在"外部库"一侧（各管存原始经验 / 双粒度技能 / 记忆治理），LifeSkill 跳到"权重"一侧（内化，故不可移植、有遗忘风险，但能内化全新能力）。
