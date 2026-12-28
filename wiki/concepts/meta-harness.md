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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[meta-harness-c01]] Meta-Harness 给出了比业界主流更精确的 Harness 定义（可用 · active）
- [[meta-harness-c02]] 实际存在两层 Harness——Platform Harness 和 User Harness（可用 · active）
- [[meta-harness-c03]] 完整执行 trace 是不可替代的诊断信号（可用 · active）
- [[meta-harness-c04]] Harness 优化本质上是一个搜索问题（可用 · active）
- [[meta-harness-c05]] Meta-Harness 落地存在三种路径（可用 · active）
- [[meta-harness-c06]] 全量评测体制溶解"哪些改动敏感"的判断题——门禁从守护 harness 变为驱动 harness（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[feedback-loop-c02]] Meta-Harness 的四步闭环是自动化 Harness 优化的核心（可用 · active）
- [[generation-evaluation-separation-c02]] Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的"proposer 生成、评估集打分"是同一分离（可用 · active）

**说明本页关联的 Claim**

- 本页 `extends` [[agent-harness]]：[[meta-harness-c01]]、[[meta-harness-c02]]、[[meta-harness-c04]]
- 本页 `extends` [[harness-engineering]]：[[meta-harness-c04]]
- 本页 `implements` [[feedback-loop]]：[[feedback-loop-c02]]
- 本页 `implements` [[generation-evaluation-separation]]：[[generation-evaluation-separation-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 与 "Decoding the Configuration of AI Coding Agents"（arxiv 2511.09268v1）论文形成对比：后者仅做描述性统计（CLAUDE.md 配置分布），没有因果分析和效果验证；Meta-Harness 通过消融实验直接证明了 Harness 设计的因果效应。
- 2026-07-14：VS Code 评测门禁的实证（自我申报制）为 Meta-Harness 的全量评测路线提供了现实对照面——选择性 vs 全量是同一评测税的两种缴法，补入"门禁守护→门禁驱动"演化推演 Claim。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 6

## 关联概念

- [[harness-engineering]] — `extends` Meta-Harness 是 Harness Engineering 的自动化演进——从手工设计到搜索优化
- [[agent-loop-architecture]] — `uses` Meta-Harness 的 Proposer 运行在 Agent Loop 之上
- [[context-engineering]] — `implements` 自动搜索"给模型看什么、怎么组织上下文"的存储、检索与呈现策略
- [[claude-code-agent-subagent]] — `uses` 论文选用 Claude Code 作为 Proposer
- [[cybernetics-agent-design]] — `implements` 控制论视角下，Meta-Harness 的搜索循环是负反馈 + 探索的工程实现
- [[feedback-loop]] — `implements` Meta-Harness 是反馈闭环的自动化形式
- [[generation-evaluation-separation]] — `implements` proposer 生成候选 harness、在评估任务上实际运行打分，评估不来自 proposer 自评
- [[model-harness-codesign]] — `contrasts` 选择性评测门禁（人肉标签挑敏感改动）vs 全量评测体制（每个变体都评）；门禁守护 harness vs 门禁驱动 harness（候选）
- [[agent-harness]] — `extends` 把 harness 优化自动化为搜索问题：harness 本身成了被搜索、被改进的对象

## 来源日记

- [[2026-04-16-周四]] — 研读 Meta-Harness 论文并撰写解读文章
- [[2026-04-15-周三]] — 今天主任务中首次提及 Meta-Harness 论文
- [[Agent=Model+Harness]] — 选择性评测 vs 全量评测的经济学对比、门禁演化推演（守护→驱动）、SkillOpt gate 同构印证

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 meta-harness `implements` context-engineering；去掉关系 meta-harness `extends` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 72cdc4fe
- 2026-12-23 22:12｜人工（用户裁决，Claude Code 执行）｜新增关系 meta-harness `extends` agent-harness｜—｜方向写反：按边上的说明（harness 优化被自动化为搜索问题），是 meta-harness 把 agent harness 延伸到自动搜索，不是反过来（2026-12-23 本体实验第二轮发现，用户裁决）｜校验 446ec246
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 meta-harness `contrasts` agent-session-control-plane｜—｜改为候选 [[meta-harness]] `contrasts` [[agent-session-control-plane]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 09ed1dc4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 meta-harness `contrasts` model-harness-codesign｜—｜改为候选 [[meta-harness]] `contrasts` [[model-harness-codesign]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 fd7d9f93
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 meta-harness `contrasts` rtk-token-compression｜—｜退役关系 [[meta-harness]] `contrasts` [[rtk-token-compression]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 bdfe8f19
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 meta-harness `implements` bitter-lesson｜—｜改为候选 [[meta-harness]] `implements` [[bitter-lesson]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dcc1d654
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[meta-harness]] `implements` [[cybernetics-agent-design]]｜—｜批准关系 [[meta-harness]] `implements` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dcc1d654
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[meta-harness]] `uses` [[agent-loop-architecture]]｜—｜批准关系 [[meta-harness]] `uses` [[agent-loop-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dcc1d654
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[meta-harness]] `uses` [[claude-code-agent-subagent]]｜—｜批准关系 [[meta-harness]] `uses` [[claude-code-agent-subagent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dcc1d654
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 meta-harness `implements` bitter-lesson｜—｜退役 [[meta-harness]] `implements` [[bitter-lesson]]：用户裁决改为 bitter-lesson grounds meta-harness（2026-12-28 /evolve-wiki 逐条确认）｜校验 be13025b
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 meta-harness `contrasts` agent-session-control-plane｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 0024725c
