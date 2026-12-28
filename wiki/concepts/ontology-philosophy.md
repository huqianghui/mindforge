---
title: "Ontology (Philosophy)"
created: "2026-04-13"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - philosophy
  - ontology
  - metaphysics
aliases:
  - "本体论（哲学）"
related:
  - "[[enterprise-ontology]]"
  - "[[owl]]"
---

# Ontology (Philosophy)

## 摘要

本体论（Ontology）是哲学中研究"存在本身"的分支，从 Parmenides 将"Being"本身作为核心研究对象开始，到 Aristotle 的范畴论与"Primary Substance / Secondary Substance"层级，再经共相之争、康德的批判转向和海德格尔的存在论差异。计算机科学把它收窄为"某个领域知识的形式化规范"（Gruber 1993、OWL），共相、性质、第一实体、本质定义、范畴关系分别成为类、属性、实例、约束和关系。另一条线索是当代转折：存在主义把焦点从宇宙的客观本源转向个体的处境，在虚无主义之后回答"人怎样为自己的存在赋予意义"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ontology-philosophy-c01]] 哲学三个递归层次映射"灵魂三问"（待验证 · active）
- [[ontology-philosophy-c02]] Aristotle 的 Substance 层级预示了计算机的 instance vs class（待验证 · active）
- [[ontology-philosophy-c03]] Parmenides 将"Being"本身作为哲学探究的核心对象（待验证 · active）
- [[ontology-philosophy-c04]] 中国哲学倾向整体非二元思维（待验证 · active）
- [[ontology-philosophy-c05]] 计算机本体论是把"关于一切存在的追问"收窄成"关于某个领域知识的形式化规范"——Gruber 的定义四个词各有哲学对应（待验证 · active）
- [[ontology-philosophy-c06]] 五组哲学范畴对应五种建模元素——共相到类、性质与偶性到属性、第一实体到实例、本质定义到约束、范畴关系到关系；没有关系，类只是孤立的标签（待验证 · active）
- [[ontology-philosophy-c07]] 设计本体时要带着四条哲学教训——不要把模型当成现实（康德），分类依赖视角（海德格尔），定义要严格（亚里士多德），抽象有价值也有局限（柏拉图）（待验证 · active）
- [[ontology-philosophy-c08]] 本体论向外问"世界作为整体是什么"，存在主义向内问"我作为一个人的存在意味着什么"——后者是前者在人的主体性上的演变与反叛（待验证 · active）
- [[ontology-philosophy-c09]] 纯存在和纯虚无单独都无法定义，只有在相互转化的"变易"里意义才浮现——这也暴露了非此即彼的二元思维的局限（待验证 · active）
- [[ontology-philosophy-c10]] "存在先于本质"对人成立，对人造物反过来，对自然物则要以人为标尺；去掉造物主假设后，"预先设定的本质"只能由人的意识来设定（待验证 · active）
- [[ontology-philosophy-c11]] 西方本体论的当代转折是从"认识存在者"回到"领会存在"——传统哲学遗忘了存在，近代理性主义把人变成了上帝，转折的方案是回到生存与存在的显现（待验证 · active）
- [[ontology-philosophy-c12]] 旧的意义体系崩塌之后，存在主义给出的安身立命顺序是——接受世界无意义、自我创造意义、经过骆驼到狮子到婴儿的进阶、把自由当作绝对责任、像西西弗斯一样反抗（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[enterprise-ontology-c08]] Palantir Ontology 的四类构件分语义层与动力层——Object Type、Link Type、Interface 描述"有什么、怎么关联、有什么共性"，Action Type 与 Function 描述"能做什么、怎么变"；能读也能写，是它与 BI 语义层的根本区别（可用 · active）

**说明本页关联的 Claim**

- [[enterprise-ontology]] `implements` 本页：[[enterprise-ontology-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4
- 2026-11-24：/extract-knowledge 补抽两篇读书笔记（按书、论文、文章按同一标准提取的原则补抽偏薄内容）：《本体论：从哲学到计算机科学》+3（Gruber 定义与 OWL、五组范畴到建模元素的映射、设计本体的四条哲学教训），《西方本体论的当代转折》+5（本体论与存在主义、存在与虚无、存在先于本质、当代转折、安身立命的顺序）

## 关联概念

- [[owl]] — `grounds` 计算机本体论把"关于存在的追问"收窄成某个领域的形式化规范，OWL 是写这份规范的语言

## 来源日记

- [[西方本体论的当代转折]] — 当代哲学转向
- [[本体论：从哲学到计算机科学]] — 概念迁移

## 修改记录

- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[ontology-philosophy]] `grounds` [[enterprise-ontology]]｜—｜批准关系 [[ontology-philosophy]] `grounds` [[enterprise-ontology]]：本体论是企业本体的认知前提（2026-12-25 第三轮）｜校验 64baa2f6
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[ontology-philosophy]] `grounds` [[owl]]｜—｜批准关系 [[ontology-philosophy]] `grounds` [[owl]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 64baa2f6
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 ontology-philosophy `grounds` enterprise-ontology｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 cbac812a
