---
title: "Meta-Harness"
created: "2026-04-16"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - ai-engineering
  - harness
  - optimization
  - agent
aliases:
  - "Meta-Harness"
  - "元驾驭工程"
related:
  - "[[agent-loop-architecture]]"
  - "[[bitter-lesson]]"
  - "[[claude-code-agent-subagent]]"
  - "[[context-engineering]]"
  - "[[cybernetics-agent-design]]"
  - "[[feedback-loop]]"
  - "[[generation-evaluation-separation]]"
  - "[[harness-engineering]]"
  - "[[rtk-token-compression]]"
  - "[[model-harness-codesign]]"
  - "[[agent-session-control-plane]]"
---

# Meta-Harness

## 摘要

Meta-Harness 是一种用 Harness 优化 Harness 的递归架构——以 Coding Agent（如 Claude Code Opus 4.6）作为 Proposer，在文件系统中保留完整历史（原始 trace + 分数），通过 Propose → Evaluate → Log → Repeat 的搜索循环自动探索最优 Harness 配置。论文（arxiv 2603.28052）同时给出了比业界主流更精确的 Harness 定义："the code that determines what to store, retrieve, and show to the model"——将 Harness 聚焦于信息管道层，而非泛指"模型之外的一切"。消融实验证明完整 trace 访问（50.0%）远优于仅分数（34.6%）和 LLM 摘要（34.9%），原始执行 trace 是不可替代的诊断信号。

## Claims

### Claim: Meta-Harness 给出了比业界主流更精确的 Harness 定义
- **ID**：meta-harness-c01
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 业界主流（LangChain）定义 Harness 为"模型之外的一切"，边界过于宽泛。Meta-Harness 论文将其精确聚焦为"the code that determines what to store, retrieve, and show to the model"——即控制模型输入输出信息流的那层代码。这个区分在工程实践中至关重要，因为 Meta-Harness 优化的恰恰是这个信息管道。

### Claim: 实际存在两层 Harness——Platform Harness 和 User Harness
- **ID**：meta-harness-c02
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 内置 Harness（Platform Harness）是 Agent 平台方提供的核心能力（如 Claude Code 的 compaction、Git 集成、子 Agent 生成）；外层 Harness（User Harness）是用户定制层（CLAUDE.md、Skills、GSD/Superpowers 等）。Terminal Bench 2.0 数据证实：同一模型换一层 Harness，性能排名可跳跃 28 位。

### Claim: 完整执行 trace 是不可替代的诊断信号
- **ID**：meta-harness-c03
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 消融实验：仅分数 34.6% → 分数 + LLM 摘要 34.9%（几乎无提升）→ 完整接口含原始 trace 50.0%（+15.4）。LLM 生成的摘要无法恢复丢失的因果信息。Proposer 每轮中位数读取 82 个文件、访问最高 1000 万 tokens 的诊断信息，是之前方法（OPRO/TextGrad/AlphaEvolve）的 400~5000 倍。

### Claim: Harness 优化本质上是一个搜索问题
- **ID**：meta-harness-c04
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 手工设计 Harness 是当前 AI 系统的主要瓶颈。HumanLayer 博客结论："it's not a model problem. It's a configuration problem." Meta-Harness 将这个手工试错过程自动化为 Propose → Evaluate → Log → Repeat 的搜索循环，约 20 轮迭代、每轮约 3 个候选、总计约 60 个 Harness 变体。

### Claim: Meta-Harness 落地存在三种路径
- **ID**：meta-harness-c05
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-04-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 场景 A：从裸模型 API 出发构建完整 Agent（搜索空间无限）；场景 B：基于 Coding Agent 的外层 Harness 优化（CLAUDE.md/Hooks/Skills）；场景 C：Agent + 开源 Harness 框架（GSD/Superpowers）+ Meta-Harness 优化层。三种路径的 Harness 架构、优化空间和适用方式截然不同。

### Claim: 全量评测体制溶解"哪些改动敏感"的判断题——门禁从守护 harness 变为驱动 harness
- **ID**：meta-harness-c06
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-14
- **最近更新**：2026-07-14
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 两种评测体制的经济学对比：VS Code 门禁是**选择性评测**（只评打了 `~requires-eval-assessment` 标签的 PR，核心难题是"哪些改动敏感"的人肉判断，漏标=回归上线）；Meta-Harness 是**全量评测**（60 个候选变体每个都评，判断题不存在，代价是评测就是主循环本体）。SkillOpt 的 gate 同构——每次 skill 更新都在 validation split 上评、ties-rejected。**评测税没有消失，只是从"判断谁该交税"变成"人人都交但降低单价"**。推演：人肉标签是"评测昂贵"约束下的过渡产物，成本曲线下行后门禁自然从"标签触发"滑向"默认全评"，评测套件从 merge 关卡转身为 harness 演化的 fitness function。两个前提缺一翻车：① benchmark 保真度（Goodhart 风险——消融已证信号保真度决定优化质量，在线存活率指标是离线分数之外的保真度地锚）；② 爆炸半径控制（沙箱内放任搜索，出沙箱必须 staged rollout）。

## 冲突与演进

- 与 "Decoding the Configuration of AI Coding Agents"（arxiv 2511.09268v1）论文形成对比：后者仅做描述性统计（CLAUDE.md 配置分布），没有因果分析和效果验证；Meta-Harness 通过消融实验直接证明了 Harness 设计的因果效应。
- 2026-07-14：VS Code 评测门禁的实证（自我申报制）为 Meta-Harness 的全量评测路线提供了现实对照面——选择性 vs 全量是同一评测税的两种缴法，补入"门禁守护→门禁驱动"演化推演 Claim。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 关联概念

- [[harness-engineering]] — `extends` Meta-Harness 是 Harness Engineering 的自动化演进——从手工设计到搜索优化
- [[agent-loop-architecture]] — `uses` Meta-Harness 的 Proposer 运行在 Agent Loop 之上
- [[context-engineering]] — `extends` Meta-Harness 优化的核心正是"给模型看什么、怎么组织上下文"
- [[bitter-lesson]] — `implements` Meta-Harness 用搜索替代人工设计，呼应 Bitter Lesson 的核心主张
- [[claude-code-agent-subagent]] — `uses` 论文选用 Claude Code 作为 Proposer
- [[rtk-token-compression]] — `contrasts` RTK 压缩工具输出是手工 Harness 优化，Meta-Harness 将此过程自动化
- [[cybernetics-agent-design]] — `implements` 控制论视角下，Meta-Harness 的搜索循环是负反馈 + 探索的工程实现
- [[feedback-loop]] — `implements` Meta-Harness 是反馈闭环的自动化形式
- [[generation-evaluation-separation]] — `implements` proposer 生成候选 harness、在评估任务上实际运行打分，评估不来自 proposer 自评
- [[model-harness-codesign]] — `contrasts` 选择性评测门禁（人肉标签挑敏感改动）vs 全量评测体制（每个变体都评）；门禁守护 harness vs 门禁驱动 harness
- [[agent-session-control-plane]] — `contrasts` 同称"harness 之外的一层"，meta-harness 是优化 harness 的离线外层搜索，本页是运行时驱动 harness 的平台层

## 来源日记

- [[2026-04-16-周四]] — 研读 Meta-Harness 论文并撰写解读文章
- [[2026-04-15-周三]] — 今天主任务中首次提及 Meta-Harness 论文
- [[Agent=Model+Harness]] — 选择性评测 vs 全量评测的经济学对比、门禁演化推演（守护→驱动）、SkillOpt gate 同构印证
