---
title: "Ontology Coverage Testing"
aliases:
  - "本体覆盖测试"
  - "本体分支覆盖"
created: "2026-12-06"
updated: "2026-12-15"
tags:
  - wiki
  - method
  - ontology
  - evaluation
method_type: "quality-gate"
related_concepts:
  - "[[enterprise-ontology]]"
  - "[[fabric-iq]]"
  - "[[graphrag]]"
related_methods:
  - "[[rag-staged-rollout]]"
  - "[[llm-ontology-construction]]"
---

# Ontology Coverage Testing（本体覆盖测试）

## 摘要

本体自己不执行查询，查询由 agent 按绑定生成（见 [[fabric-iq]]），于是"本体里的关系和规则是否都被正确执行到了"既没法靠平台保证，也没法靠模型证明。这个方法把问题拆开：确定性的部分（实体、属性、固定步数的关系、约束检查）做严、做到全覆盖；交给模型的部分（自然语言规则、模型生成的查询）只能测出来、管起来。

做法参照代码测试里的分支覆盖：先给本体里每个元素标出执行方式，再对绑定写确定性检查，按关系路径设计带标准答案的测试题，硬规则另落确定性检查，最后用线上查询记录和多跳两条路对照来补漏。适用于本体 PoC 与上线前验收，也用在"本体约束抽取 vs GraphRAG / LazyGraphRAG"的对比实验里（见 [[graphrag]]）。目前只有设计，尚无实践记录。

## 适用条件

- **前置依赖**：本体已建好并绑定数据；有能写标准答案 SQL 的人和能确认答案的领域专家
- **适用场景**：本体或本体驱动的 agent 做 PoC / 验收；对比不同抽取或检索方案的准确率；本体有继承、多跳、规则时尤其需要
- **不适用场景**：只做探索性、主题性问答（看重覆盖面而非对错）；本体只有几张平铺实体、没有关系路径可言

## 步骤

### Step 1: 覆盖清单

- **输入**：本体定义（实体类型、属性、关系、继承、规则、指标）
- **操作**：逐个元素标执行方式——确定性查询 / 递归或图 / 校验 / 事先处理（如主数据统一 ID）/ 交给模型 / 不支持
- **输出**：一张逐项可核对的清单
- **判断标准**：每个元素都有标注；标不出来的就是缺口。在 Fabric IQ 上要特别标出继承（不支持多态查询）、绑定语义模型、多底表这些进不了物化图的元素

### Step 2: 绑定覆盖检查

- **输入**：每个关系的绑定（外键 / 关联表）
- **操作**：每个关系写一条检查 SQL——外键指向不存在实体的比例、一条关系都没有的实体数、声明一对一的关系实际有无一对多、父类实例数是否等于各子类之和
- **输出**：可每天跑的确定性检查集
- **判断标准**：检查全部可重复运行。基数声明往往只是意图（Palantir 文档也说明一对一不强制），不能默认数据满足

### Step 3: 按关系路径设计测试题

- **输入**：关系清单、路径模式、规则清单
- **操作**：每个关系至少出现在一道题里；每种路径模式（两跳、三跳、经过继承、经过多对多）至少一道；每条规则各备会触发和不该触发的题；标准答案由人手写 SQL 算出、专家确认
- **输出**：带标准答案的题集与"关系 / 路径覆盖率"
- **判断标准**：统计哪些关系、哪些路径从没被测到——这就是本场景的分支覆盖率

### Step 4: 硬规则另写确定性检查

- **输入**：本体里的业务规则
- **操作**：把"超过额定温度必须告警"这类硬规则在数据管道或告警服务里落成确定性检查，自然语言规则只留作软性指引
- **输出**：与本体规则一一对应的确定性检查
- **判断标准**：硬规则不依赖模型理解就能触发

### Step 5: 记录线上生成的查询

- **输入**：agent 实际执行的查询
- **操作**：统计用到了哪些表和关系
- **输出**：关系使用分布
- **判断标准**：本体里有、却从未被用到的关系逐条看——要么没人问，要么模型不会用

### Step 6: 多跳两条路对照

- **输入**：多跳问题
- **操作**：同一问题用递归 SQL 和图执行各算一遍
- **输出**：差异清单
- **判断标准**：结果不一致，说明某一边漏了分支

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 元素能确定性翻译（实体、属性、固定步数关系、约束） | 做到全覆盖，进每日检查 | 能翻译就能证明，不该留给抽样 |
| 传递关系、步数不固定的路径 | 递归 SQL 与图两条路对照 | 单条非递归 SQL 写不出来，两边互相找漏 |
| 自然语言规则、模型生成的查询 | 测试集 + 线上记录衡量 | 无法证明覆盖，只能测出来、管起来 |
| 本体有继承且平台不支持多态查询 | 单列"按父类提问"的题 | 问父类不带子类实例是静默错误 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ontology-coverage-testing-c01]] 模型生成查询这部分无法证明覆盖了所有分支，只能测出来、管起来——确定性部分做严到全覆盖，不确定部分用测试集和线上记录衡量（待验证 · active）
- [[ontology-coverage-testing-c02]] 只看平均准确率会掩盖没走到的分支——题目要按关系路径设计、统计"哪些关系和路径从没被测到"，才算这个场景下的分支覆盖率（待验证 · active）
- [[ontology-coverage-testing-c03]] 平台自带的"自测"只能算冒烟测试——Fabric IQ 发布后 agent 自己出题、自己用查询回答，题目是模型出的、没有标准答案，覆盖测试的六项里大半要自己补（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[enterprise-ontology-c19]] 本体里的东西按执行方式分五条路——实体、属性和固定步数的关系翻译成源系统查询（OBDA，如 Ontop 把 SPARQL 改写成 SQL）；传递与不定步数路径走递归 SQL 或图引擎；约束只能写成校验查询（如 SHACL）、不能据此推理；同一实体交给主数据管理事先做掉；自然语言规则交给模型（待验证 · active）
- [[enterprise-ontology-c21]] LLM 抽取的知识"对不对"可拆成五层——有据、忠实、合规、完整、真实；开放抽取天然能做到有据、可抽样测忠实，合规与完整没有本体就无从判断，真实只有数据和业务的负责人能回答——本体先要做的是让"错"有定义（待验证 · active）
- [[fabric-iq-c06]] Fabric IQ 解决的是统一语义与过程透明，不是正确性保证——规则执行、数据约束校验、多态查询、覆盖测试四块要在 PoC 里自己补，不能默认平台已兜住（可用 · active）

**说明本页关联的 Claim**

- [[fabric-iq]] `contrasts` 本页：[[fabric-iq-c06]]、[[ontology-coverage-testing-c03]]
<!-- CLAIMS:END -->

## 实践记录

<!-- 尚无实践。PoC 实跑后在此记录：题集规模、覆盖率、发现的缺口。 -->

## 关联概念

- [[enterprise-ontology]] — `part-of` 本体落地时的验证环节：把"能不能全覆盖"变成逐项可核对的清单

## 关联方法

- [[video-model-test-plan]] — `contrasts` 同为"先定测试方案再比方案"：视频模型按自己的素材定题，本体按关系路径定题（候选）

## 来源

- [[Ontology系列02：本体能翻译成多少SQL]] — 六项做法的完整定义
- [[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]] — 六项做法逐项对照 Fabric IQ
- [[GraphRAG系列02：LazyGraphRAG与本体先行]] — 四组对比验证沿用路径覆盖

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c03）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ontology-coverage-testing `part-of` enterprise-ontology｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 4b937c93
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 ontology-coverage-testing `contrasts` llm-ontology-construction｜—｜改为候选 [[ontology-coverage-testing]] `contrasts` [[llm-ontology-construction]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dc4f33bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 ontology-coverage-testing `contrasts` rag-staged-rollout｜—｜改为候选 [[ontology-coverage-testing]] `contrasts` [[rag-staged-rollout]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1637c368
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 ontology-coverage-testing `contrasts` video-model-test-plan｜—｜改为候选 [[ontology-coverage-testing]] `contrasts` [[video-model-test-plan]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6f08083c
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 ontology-coverage-testing `contrasts` rag-staged-rollout｜—｜退役 [[ontology-coverage-testing]] `contrasts` [[rag-staged-rollout]]：不是二选一，用户判断层面不同：共享"按类型统计"原则是相似，测的对象不同（2026-12-28 /evolve-wiki 逐条确认）｜校验 f39e095a
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 ontology-coverage-testing `contrasts` fabric-iq；去掉候选 ontology-coverage-testing `contrasts` llm-ontology-construction｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 6c949c37
