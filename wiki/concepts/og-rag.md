---
title: "OG-RAG"
created: "2026-12-15"
updated: "2026-12-15"
tags:
  - wiki
  - concept
  - og-rag
  - rag
  - ontology
  - hypergraph
aliases:
  - "本体指导检索"
  - "Ontology-Grounded RAG"
  - "OG-RAG"
  - "超图检索"
related:
  - "[[rag-architecture-comparison]]"
  - "[[enterprise-ontology]]"
  - "[[graphrag]]"
  - "[[pike-rag]]"
  - "[[oa-rag]]"
  - "[[ontology-learning]]"
---

# OG-RAG（本体指导检索）

## 摘要

OG-RAG（Ontology-Grounded Retrieval-Augmented Generation）是微软研究院 2024 年 12 月提出的 RAG 方法（EMNLP 2025）。它先用本体规定"一条事实由哪些字段组成"，让 LLM 按这个模板把文档抽成 JSON-LD，再把每条事实展平成一组键值对——论文叫超边；查询时用向量找相关键值对，再贪心选出覆盖它们的几组事实整组交给模型，查询阶段不调用 LLM。

它和 [[graphrag]]、[[pike-rag]] 一样重做知识加工这一环，区别在**结构由谁定**：GraphRAG、PIKE-RAG 让 LLM 从语料里归纳结构，OG-RAG 让人用本体事先定好、LLM 只往栏目里填。它的"本体"只是嵌套的实体—属性模板，没有公理和推理，和 [[oa-rag]] 查询的 OWL 本体不是一类东西。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[og-rag-c01]] OG-RAG 的本体只是一份嵌套的实体—属性模板（三元组的值要么指向另一实体、要么留给文档填），没有公理和推理；构建分三步——本体定字段、LLM 按本体把文档填成 JSON-LD 事实块、程序把嵌套路径拼成键、展平成键值对集合（可用 · active）
- [[og-rag-c02]] 超边说穿了是"共同描述同一条事实的一组键值对"——图论里简单图的边恰好包含两个节点，超边放宽为任意多个；完全可以实现成"事实记录 + 倒排索引"。普通图给每条规则建一个节点也能保留同样的搭配，OG-RAG 真正起作用的差别是检索单位：整组事实，而不是单个实体或社区摘要（可用 · active）
- [[og-rag-c03]] OG-RAG 没有查询语言——问题和每个超节点的"键""值"各算一次向量相似度、各取 top-k，再每轮选覆盖最多未覆盖相关节点的超边直到覆盖完或达到 L 条；执行它的是公开仓库里的 Python 类 OntoHyperGraphQueryEngine，不是标准中间件（可用 · active）
- [[og-rag-c04]] 论文称最少超边覆盖"在拟阵约束下线性、贪心解最优"说过头了——用最少的集合覆盖给定元素是经典集合覆盖问题，一般情况下贪心只保证近似；实际影响不大，因为每次只选几条超边（待验证 · active）
- [[og-rag-c05]] 实验里上下文召回明显高于 RAG、RAPTOR、GraphRAG，但题目、标准答案和评分都由 LLM 生成，农业数据是专有的，GraphRAG 用默认抽取提示词，而且没有消融——测到的是"本体指导抽取 + 超边检索"整条管线的效果，超边本身贡献多少不知道（可用 · active）
- [[og-rag-c06]] 论文的规则推理是把规则和检索到的超边拼进提示词、由 LLM 一次完成"判断证据是否适用"和"代入公式计算"；今天可以拆成三步——OG-RAG 找证据、决策模型判断适用 / 不适用 / 证据不足、代码执行公式。核心假设（把关联事实整组召回能给下游更完整的依据）仍成立，但收益要用新基线重测（待验证 · active）
- [[og-rag-c07]] OG-RAG、GraphRAG、PIKE-RAG 都出自微软，但来自不同团队，不是一条演进线——GraphRAG（微软研究院，2024-04）先打底，OG-RAG（微软研究院西雅图，2024-12）与 PIKE-RAG（微软亚洲研究院，2025-01）都拿 GraphRAG 做基线，彼此没有引用、代码也不互相依赖，是对 GraphRAG 专业领域短板的两种独立回应：一个让人用本体定结构，一个让 LLM 从语料里归纳结构（可用 · active）
- [[og-rag-c08]] 本体审过了，LLM 按本体填出来的值仍可能错或漏，抽取质量要单独验收——从留出文档反查三件事：抽得对不对（金额、单位、日期对且挂在正确的条款上）、符不符合业务（政策含义由业务负责人验算）、覆盖够不够（按关键类别单看）；漏项还要分清是本体缺了关系还是抽取漏了（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ontology-learning-c09]] 半自动构建是现实起点——OG-RAG 的农业本体由专有本体学习模块生成、多位作物栽培专家审核，新闻本体在现成的 SNaP 本体上裁剪；作者明说本体学习的意义是给专家一个可修改的初稿，而不是从零构建（可用 · active）
- [[rag-architecture-comparison-c13]] OG-RAG 是改知识加工的第四种做法——结构由人用本体事先定好、实例交给 LLM 按结构填，检索时整组召回；它和 GraphRAG、PIKE-RAG 出自微软不同团队，前后差几个月，后两者都拿 GraphRAG 做基线却互不引用，是对 GraphRAG 专业领域短板的两种独立回应（可用 · active）

**说明本页关联的 Claim**

- [[graphrag]] `contrasts` 本页：[[og-rag-c05]]、[[og-rag-c07]]
- 本页 `contrasts` [[graphrag]]：[[og-rag-c05]]、[[og-rag-c07]]
- 本页 `contrasts` [[pike-rag]]：[[og-rag-c07]]
- 本页 `is-a` [[rag-architecture-comparison]]：[[rag-architecture-comparison-c13]]
- [[ontology-learning]] `contrasts` 本页：[[ontology-learning-c09]]
- [[pike-rag]] `contrasts` 本页：[[og-rag-c07]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-15：/extract-knowledge 建页（与 [[graphrag]]、[[pike-rag]] 同级的 RAG 方法页）。收入 OG-RAG 论文笔记 8 条；"本体从哪来"的半自动构建一条放在 [[ontology-learning]]。

## 关联概念

- [[rag-architecture-comparison]] — `is-a` 一种重做知识加工、由本体事先定结构的 RAG
- [[enterprise-ontology]] — `uses` 本体在这里只当抽取模板：规定一条事实由哪些字段组成
- [[graphrag]] — `contrasts` 结构由人定 vs LLM 通用抽取；整组事实召回 vs 实体邻域与社区报告
- [[pike-rag]] — `contrasts` 同为对 GraphRAG 短板的回应：人用本体定结构 vs LLM 从语料归纳结构；彼此无引用
- [[oa-rag]] — `contrasts` 用本体整理文档事实、一次检索 vs Agent 多轮查询 OWL 本体与推理结果

## 来源日记

- [[2026-12-14-OG-RAG]] — 构建三步、超边即键值对集合、检索与执行器、贪心最优说过头、实验读法、决策模型、微软三条线、抽取验收
- [[RAG系列02：三种方案各改了哪一环]] — OG-RAG 作为第四种改法、三份工作的时间与关系
- [[2026-12-14-周一]] — OG-RAG 论文笔记成文

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 og-rag `is-a` rag-architecture-comparison；去掉关系 og-rag `part-of` rag-architecture-comparison｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 97b598bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[og-rag]] `contrasts` [[oa-rag]]｜—｜批准关系 [[og-rag]] `contrasts` [[oa-rag]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 97b598bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[og-rag]] `uses` [[enterprise-ontology]]｜—｜批准关系 [[og-rag]] `uses` [[enterprise-ontology]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 97b598bd
