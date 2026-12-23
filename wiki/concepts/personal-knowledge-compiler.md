---
title: "Personal Knowledge Compiler"
created: "2026-04-13"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - knowledge-management
  - obsidian
  - omc
aliases:
  - "Knowledge Management"
  - "知识管理"
  - "个人知识编译器"
  - "PKC"
related:
  - "[[llm-wiki]]"
  - "[[notion-as-ai-layer]]"
  - "[[spatial-intelligence]]"
  - "[[graph-engineering]]"
  - "[[graphrag]]"
---

# Personal Knowledge Compiler

## 摘要

个人知识编译器（PKC）是将日记/笔记/文章通过 LLM 编译为结构化知识库的实践。核心洞察：日记按时间线写但按主题消费，存在根本性结构错配。Karpathy 的 LLM Wiki 模型将 LLM 视为知识维护者（像 Wikipedia 编辑）而非问答者——"RAG = search, LLM Wiki = writing a book"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[personal-knowledge-compiler-c01]] 日记存在写入与消费的结构错配（0.5 · active）
- [[personal-knowledge-compiler-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（0.75 · active）
- [[personal-knowledge-compiler-c03]] 知识碎片化问题及解法（0.5 · active）
- [[personal-knowledge-compiler-c04]] PKC 四层知识模型——Concept/Method/Decision/Typed Relations（0.5 · active）
- [[personal-knowledge-compiler-c05]] 五项高维度改进构成 PKC 持续演进机制（0.5 · active）
- [[personal-knowledge-compiler-c06]] 知识图谱可视化让 PKC 从文本走向交互式图谱（0.5 · active）
- [[personal-knowledge-compiler-c07]] 一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零（0.5 · active）
- [[personal-knowledge-compiler-c08]] PKC 站在全球空白的 gap 中——typed edges + 时间演替都在做，缺的是类型化边 linter 与 typed vs untyped 检索 eval（0.5 · active）
- [[personal-knowledge-compiler-c09]] 获取前端与编译后端分离——Codex 管拿回来、Claude Code 管知识化，交接走落盘协议（0.5 · active）
- [[personal-knowledge-compiler-c10]] Spatial Memory 的数据库式消费与"编译一次、持续查询"同构——知识编译原则的空间域实例（0.5 · active）
- [[personal-knowledge-compiler-c11]] PKC 的风险是让 AI 替我消化——要防三件事：确认偏差（批准了却讲不出来）、只记录不应用、先问 AI 再思考；对策是无参考解释测试、记录知识在哪里被用过、先写下自己的判断再让 AI 补盲区（0.5 · active）
- [[personal-knowledge-compiler-c12]] wiki 图谱的边全部来自自己写过的东西，只能反映"已经想到的联系"——这是编译式知识库的结构性局限，补法是让外部文献共现提示候选边、由自己定关系类型（0.5 · active）

**也关于本页的 Claim**（主页面在别处）

- [[context-engineering-c07]] 把上下文当一条供应链来看——取料、加工、库存、即时检索、最后装配五段，任何一段出问题都会传到输出，最后一段的提示模板补不了前面的过期数据或错误检索（0.6 · active）

**说明本页关联的 Claim**

- [[graphrag]] `contrasts` 本页：[[personal-knowledge-compiler-c07]]
- 本页 `contrasts` [[graphrag]]：[[personal-knowledge-compiler-c07]]
- 本页 `implements` [[llm-wiki]]：[[personal-knowledge-compiler-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-06：与新建的 [[graphrag]] 互指 `contrasts`；"边只来自自己写过的东西"一条漂移复核，结论不变。
- 2026-12-02：《Obsidian 里的三种知识图谱》补"边只来自自己写过的东西"这一局限；"知识图谱可视化"Claim 补 12-01 时点数字。
- 2026-11-16：完备性补抽 [[与AI相处之道系列01：从工具到认知伙伴]]，新增 1 条 Claim。
- 2026-08-30：注入获取/编译分工 Claim（Computer Use 系列五 + inbox/codex 协议实际走通）。
- 2026-08-16：Graph Engineering 讨论把 PKC 置入 GraphRAG 坐标系——wikilink vault=80% 图索引、PKC 位于 linter+eval 全球空白 gap 中。4 月的基础 Claims 维持 stale，等 PKC 系列新文复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1、确认 1

## 关联概念

- [[llm-wiki]] — `implements` PKC 是 LLM Wiki 的实践方法论
- [[notion-as-ai-layer]] — `contrasts` Notion 在知识管理中的替代方案
- [[graphrag]] — `contrasts` 九类关系各带描述、自己写出来的图 vs 模型抽取、关系无类型的图
- [[spatial-intelligence]] — `contrasts` Spatial Memory 的"数据库式消费"与 PKC"编译一次持续查询"是同一原则在空间域与知识域的两个实例

## 来源日记

- [[与AI相处之道系列01：从工具到认知伙伴]] — 用 AI 学习还是用 AI 偷懒，以及 PKC 自评
- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践文章
- [[2026-04-13-周一]] — 四层知识模型演进、五项高维度改进实施
- [[Graph-Engineering的三重含义]] — wikilink vault=80% GraphRAG 索引、实体消解从构造上解决、linter+eval 全球空白 gap
- [[Obsidian里的三种知识图谱]] — 与 Graph View、autograph 的分层对比，图谱现状数字与结构性局限
