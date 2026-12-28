---
title: "RAG Staged Rollout"
aliases:
  - "RAG 分阶段演进"
  - "按失效加部件"
created: "2026-12-09"
updated: "2026-12-09"
tags:
  - wiki
  - method
  - rag
  - evaluation
method_type: "pipeline"
related_concepts:
  - "[[rag-architecture-comparison]]"
  - "[[agentic-rag]]"
  - "[[graphrag]]"
  - "[[pike-rag]]"
  - "[[llm-as-a-judge]]"
related_methods:
  - "[[ontology-coverage-testing]]"
---

# RAG Staged Rollout（RAG 分阶段演进）

## 摘要

没有"最好的 RAG"，只有"对这类问题最合适、代价可以接受"的 RAG。这个方法把 RAG 选型从"挑一种架构"改成"按失效加部件"：先给问题分级、数清各类占比，建一份 30~50 条的黄金集并在动手前定好上线标准；之后从 Hybrid + 重排的基线出发，每加一个部件（查询侧路由与子查询、知识侧字段、结构侧 GraphRAG）都在同一份黄金集上做 A/B，只看路由过去的那类问题，并事先写明"满足什么条件就不再往下走"。

它的前提判断是"路由比替换划算"：新方案在企业里应该是多一条分支、多几个字段，而不是推倒重来。每一步的产出（问题分级、黄金集、索引字段）都留给下一步，即使停下来也不浪费。RAG 系列 01 给出整条路线，03、04 分别给 GraphRAG 与 PIKE-RAG 各写了一版三步落地。

## 适用条件

- **前置依赖**：有可追溯的真实问题来源（工单、FAQ、培训题库、合规咨询邮件、查询日志）；有一个在线或可搭的基线检索系统
- **适用场景**：企业知识问答从基础 RAG 往上演进；评估要不要上 GraphRAG / PIKE-RAG / Agentic 检索；已有基线投入、不想推倒重来
- **不适用场景**：文档少、一次性的任务（长上下文即可）；要改的是风格、格式、术语用法这类"怎么说"（微调的分工）；找不到任何真实问答记录时——先补日志，不启动

## 步骤

### Step 1: 问题分级与占比

- **输入**：查询日志、业务访谈、工单与 FAQ
- **操作**：按 L1~L4（PIKE-RAG 论文 3.3 节）打标，L1、L2 再细分：L1 事实型、L1 术语不匹配、L2 多条件、L2 多跳依赖、L2 全局与关联、非文本；估每类的量和答错的代价
- **输出**：问题分类与占比表
- **判断标准**：能说出每类大约占多少、哪类答错代价最高；这份表同时是 Agentic RAG、GraphRAG、PIKE-RAG 选题的依据

### Step 2: 黄金集与上线标准

- **输入**：Step 1 的分类；真实问题来源
- **操作**：整理 30~50 条"问过、知道答案、知道出处"的问题；检索层看命中率、NDCG，答案层看 LLM 判定与标准答案是否一致、引用是否正确；全局型问题没有唯一答案，按全面性、多样性、赋能性两两比较，可加人工抽样
- **输出**：黄金集 + 事先写定的上线标准
- **判断标准**：上线标准在加任何部件之前定好；同一份问答对也可作 PIKE-RAG 学"问法 ↔ 术语"映射的样本

### Step 3: 基线——Hybrid + 重排 + 文档解析

- **输入**：现有索引
- **操作**：向量 + BM25 两路用 RRF 合并，再加交叉编码器重排（AI Search 的语义排序器）；图表与带版面的 PDF 先解析成结构化文本
- **输出**：基线成绩
- **判断标准**：多数 L1 问题达标就停在这里

### Step 4: 查询侧——路由与子查询并行

- **输入**：基线 + 多条件问题集
- **操作**：多知识库路由、子查询并行（托管的 agentic retrieval，见 [[agentic-rag]]）
- **输出**：多条件问题上的 A/B 结果
- **判断标准**：多条件问题占比低就不上

### Step 5: 知识侧——字段写进现有索引

- **输入**：Step 1 里术语不匹配、多跳依赖的问题
- **操作**：结构化切分 + 出处路径、术语标签、原子问题，作为字段或子文档写进现有索引（PIKE-RAG 前三种手段，见 [[pike-rag]]）；多跳依赖问题再试点迭代分解
- **输出**：同一黄金集上的命中率与准确率对比
- **判断标准**：命中率提升达不到门槛就停，保留分析结论；分解的增益覆盖不了在线成本（每问 3~6 次调用），就只保留字段

### Step 6: 结构侧——GraphRAG 作为路由分支

- **输入**：全局型、关联型问题
- **操作**：选一个主题域小语料试建，Standard 与 Fast 各建一次，可视化检查图的质量，对全局型问题做两两比较；通过后只作路由下"全局型问题"的工具，监控每问成本（见 [[graphrag]]）
- **输出**：试建结论；或一条在线分支
- **判断标准**：全局 + 关联型不到一成、答错代价也不高就不建图；比较结果不优于基线、或图质量差到要大量调 prompt 就停；实际路由到的问题太少、单问太贵，就降级为按需生成的离线报告

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 新方案混在全部问题里评分不优于基线 | 不下结论，只对它擅长的那类问题路由后再评 | 问题集以精确事实型为主时，混评会把擅长类的提升稀释掉 |
| 问题主要是 L1 | 停在 Step 3 | Hybrid + 重排是收益最稳的一步，往上加部件代价递增 |
| 答案出错的代价集中在少数问题类型 | 按"这类问题数量 × 每次答错的代价"算 ROI，而不是按平均准确率 | 最有价值的往往正是那一小部分问题 |
| 要的是确定答案 vs 帮我理解这批资料 | 前者走知识侧字段与分解；后者路由到 GraphRAG Global | GraphRAG 的答案是综述式，EM 接近 0 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rag-staged-rollout-c01]] 路由比替换划算——一个客户案例里，全部问题混评时 GraphRAG 不优于基线 RAG，只把它擅长的全局型、关联型问题和基线得分偏低的问题交给它，两类都有提升（已验证 · active）
- [[rag-staged-rollout-c02]] 每加一个部件就在同一份黄金集上做一次 A/B，只看对应的那类问题——加 Hybrid 看字面精确项的召回，加重排看 Top-5 命中，加路由、图或知识侧加工只看路由过去的那类问题（待验证 · active）
- [[rag-staged-rollout-c03]] 每一步都事先写明停下的条件，产出（问题分级、黄金集、索引字段）留给下一步——停在任何一步都不浪费，知识侧字段写进现有索引，不绑定某个方案的运行时（待验证 · active）

**说明本页关联的 Claim**

- [[graphrag]] `part-of` 本页：[[rag-staged-rollout-c01]]
- 本页 `implements` [[rag-architecture-comparison]]：[[rag-staged-rollout-c01]]
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-12-08 — 一个客户的 GraphRAG 对照评估

- **应用场景**：同一组真实问题，基线 RAG 与 GraphRAG 等三套方案作答，LLM 打分（RAG 系列 01、03 记录）
- **实际结果**：部分成功——混评不优于基线；按问题类型路由后，擅长类问题有提升
- **偏差与调整**：评估最初是混评，改成只评路由过去的问题后才看到差别，对应 Step 2 与决策点第一行
- **经验教训**：问题分级要先于方案评估；混评结论不能用来否定一个方案
- **置信度影响**：支持"路由比替换划算"，该条按实测给 0.6；单一案例，暂不上调

## 关联概念

- [[rag-architecture-comparison]] — `implements` RAG 选型落地的演进方法：七种架构都是基础 RAG 加一个部件，按失效决定先加哪个
- [[llm-as-a-judge]] — `uses` 答案层判定与全局型问题的两两比较都靠 LLM 裁判；判官本身的错误率要用人工小样本校准

## 关联方法


## 来源

- [[RAG系列01：基础RAG的三个前提]] — 问题分级表、黄金集与 A/B、四步演进与停止条件
- [[RAG系列03：GraphRAG的适用边界]] — GraphRAG 三步与停止条件、客户案例、全局型问题怎么评
- [[RAG系列04：PIKE-RAG把专业知识写进知识库]] — PIKE-RAG 三步与停止条件、ROI 算法

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 rag-staged-rollout `implements` rag-architecture-comparison；去掉关系 rag-staged-rollout `part-of` rag-architecture-comparison｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 bb805df0
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 rag-staged-rollout `contrasts` ontology-coverage-testing｜—｜改为候选 [[rag-staged-rollout]] `contrasts` [[ontology-coverage-testing]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0670e0b5
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rag-staged-rollout]] `uses` [[llm-as-a-judge]]｜—｜批准关系 [[rag-staged-rollout]] `uses` [[llm-as-a-judge]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0670e0b5
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 rag-staged-rollout `contrasts` ontology-coverage-testing｜—｜退役 [[rag-staged-rollout]] `contrasts` [[ontology-coverage-testing]]：不是二选一，用户判断层面不同：共享"按类型统计"原则是相似，测的对象不同（2026-12-28 /evolve-wiki 逐条确认）｜校验 3847e678
