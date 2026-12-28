---
title: "Graph Engineering"
created: "2026-08-16"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - graph-engineering
  - loop-engineering
  - multi-agent
  - orchestration
  - knowledge-graph
aliases:
  - "Knowledge Graph"
  - "知识图谱"
  - "Graph Engineering"
  - "图工程"
related:
  - "[[agent-framework]]"
  - "[[loop-engineering]]"
  - "[[model-harness-codesign]]"
  - "[[personal-knowledge-compiler]]"
  - "[[wiki-over-rag-for-personal-knowledge]]"
  - "[[graphrag]]"
---

# Graph Engineering

## 摘要

Graph Engineering（图工程，2026 年 7 月因 Peter Steinberger 一条 290 万浏览的推爆火）是一个**一词三义**的伞形概念：① 编排图（把多 agent 系统设计成显式图——LangGraph/AutoGen 的既有地盘，不新）；② 循环之图（自我改进循环互相监督约束的网络——Carlos Perez 的定义，[[loop-engineering]] 的自然延伸）；③ 图结构知识与记忆（类型化节点 + 类型化边，agent 可遍历——名词新、实质有十年积累）。真正的增量有三：**图的作者从开发者变成模型本身**（画图成本坍缩到接近零，图默认按任务现写，值得复用的再存成脚本）、**设计单位从单循环升级为带锚点的循环网络**、**知识层的 typed edges + 时间演替**。何时用有明确判据：任务有 3+ 个互相独立的验证步骤 + 复杂条件路由才上图；单轮通过率 <50% 时图比循环更贵。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[graph-engineering-c01]] graph engineering 一词裂成三个互相竞争的含义，只有"知识图"含义有十年研究与独立基准背书（可用 · active）
- [[graph-engineering-c02]] 与 LangGraph 时代的本质区别是图的作者从开发者变成模型——画图成本坍缩到接近零，图默认是任务级的，值得复用的再存下来（可用 · active）
- [[graph-engineering-c03]] 何时上图的判据——3+ 个独立验证步骤 + 复杂条件路由；治理五要点以可观测性为不可妥协项（待验证 · active）
- [[graph-engineering-c04]] 成本红线与失败模式的量化边界（归口详见 loop-engineering / wiki-over-rag 两页）（待验证 · active）
- [[graph-engineering-c05]] "知识图谱"工具要先分清在哪一层——显示器（Obsidian Graph View，线只表示"有一个链接"）、数据生成器（autograph-obsidian，按论文关键词共现造文件）、生成 + 显示（类型化边 + Claim 的 wiki 图谱）；能拿来比的只有数据层（待验证 · active）
- [[graph-engineering-c06]] 外部文献共现只能产出"候选边"交人审——ABC 模型（A–B、B–C 常共现则 A–C 可能有联系）提示的是"值得看一眼"，不能当证据直接进图（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[personal-knowledge-compiler-c06]] 知识图谱可视化让 PKC 从文本走向交互式图谱（待验证 · active）

**说明本页关联的 Claim**

- [[agent-framework]] `contrasts` 本页：[[graph-engineering-c02]]
- 本页 `grounds` [[personal-knowledge-compiler]]：[[personal-knowledge-compiler-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c02）
- 2026-12-06：含义③（知识图）的 GraphRAG 一支建 [[graphrag]] 子页；漂移复核 2 条（来源文章补 Galaxy View，结论不变）。
- 2026-08-07：《Graph Engineering全景解析》成文，三含义拆分 + 考据（含伪造内容甄别）。
- 2026-08-16：建页（用户裁决突破单篇门槛：与 loop-engineering 直接衔接 + 全文即深度专文）。本页定位为三含义的伞形索引页，量化论断已分散注入 loop-engineering / model-harness-codesign / personal-knowledge-compiler / wiki-over-rag 四页，本页不重复收录，以第 4 条 Claim 作路由。typed-edges 原子概念挂候选等第 2 篇引用。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、长效 2
- 2026-12-02：《Obsidian 里的三种知识图谱》补两条——工具按显示、数据生成、生成 + 显示三层分开比；外部共现只作候选边。`literature-based-discovery`、`autograph-obsidian`、`obsidian-graph-view` 不单独建页（见 LOOP_STATE HOLD 区）。
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（三重含义，Foundation Capital、Gartner 转载与 GraphRAG-Bench）；另 1 条（图的作者变成模型）官方文档强调 workflow 可保存复用，与“随用随弃”有出入，待审区积压未清、按规则未提议，仍为 stale

## 关联概念

- [[loop-engineering]] — `extends` 含义②（循环之图）是 loop engineering 的自然延伸：设计单位从单循环升级为带锚点的循环网络（Perez 文标题即 "From Loop Engineering to Graph Engineering"）
- [[personal-knowledge-compiler]] — `grounds` 含义③（类型化知识图）为 PKC 提供 GraphRAG 坐标系定位：wikilink vault 已是 80% 图索引，缺 linter + eval
- [[wiki-over-rag-for-personal-knowledge]] — `grounds` 图 vs 向量胜负域的独立基准数字为该决策补充"按问题类型路由"的支撑

## 来源日记

- [[Graph-Engineering的三重含义]] — 核心来源：词源考据、三含义拆分、模型写图、决策矩阵、治理要点、GraphRAG 基准综述
- [[2026-08-07-周五]] — graph engineering 研究成文记录
- [[Obsidian里的三种知识图谱]] — Graph View / autograph / wiki 图谱三层分工、外部共现作候选边

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 graph-engineering `part-of` graphrag｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 3665e30a
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 graph-engineering `extends` loop-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 3665e30a
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[graph-engineering]] `grounds` [[wiki-over-rag-for-personal-knowledge]]｜—｜批准关系 [[graph-engineering]] `grounds` [[wiki-over-rag-for-personal-knowledge]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3665e30a
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 graph-engineering `uses` model-harness-codesign｜—｜退役关系 [[graph-engineering]] `uses` [[model-harness-codesign]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 356b236e
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 graph-engineering `contrasts` agent-framework｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 2d5ebba3
