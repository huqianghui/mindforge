---
title: "专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是\"本体做骨架、PIKE 供血\""
id: enterprise-ontology-c23
tags:
  - wiki
  - claim
---

### Claim: 专家定栏目、LLM 往栏目里填——专家时间只花在三处：定 5~10 个实体类型与关系（从主数据表或 LLM 草稿删改）、裁决栏目外的候选池、给出黄金集与分层抽样判卷标准；与 PIKE-RAG 的关系是"本体做骨架、PIKE 供血"
- **ID**：enterprise-ontology-c23
- **关于**：[[enterprise-ontology]]、[[fabric-iq]]、[[pike-rag]]、[[rag-architecture-comparison]]
- **关于关系**：[[enterprise-ontology]] `contrasts` [[pike-rag]]；[[enterprise-ontology]] `grounds` [[rag-architecture-comparison]]
- **来源**：[[RAG系列05：LLM抽取的知识怎么保证正确]]
- **首次出现**：2026-12-08
- **最近更新**：2026-12-09
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-08｜支持｜[[RAG系列05：LLM抽取的知识怎么保证正确]]

> 对接五处：切分边界与实体边界对齐；标签类别取自实体类型、别名作"问法 ↔ 术语"映射种子；原子问题按"实体类型 × 属性或关系"模板生成，覆盖率第一次机器可判，schema 外保留开放原子问题兜底；蒸馏层按本体封闭抽取、做实体消解，定量与比较类问题走确定性查询；在线分解沿本体关系路径规划跳数。产品上：结构化事实进 Fabric IQ 本体（preview，见 [[fabric-iq]]），非结构化文档按 PIKE 方式进 AI Search，两者作 Foundry IQ 知识源并列路由。作者标为探索方向，下一步按 [[graphrag]] 里四组对照实验（开放抽取 / 本体约束 / 加专家回流）验证；尚无实测，置信度据此压低。PIKE-RAG 本身缺什么见 [[pike-rag]]。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.35→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3061c5e3
- 2026-12-25 14:23｜/edge-claims｜关于 enterprise-ontology、fabric-iq、pike-rag→enterprise-ontology、fabric-iq、pike-rag、…；关于关系 enterprise-ontology `contrasts` pike-ra…→enterprise-ontology `contrasts` pike-ra…｜不变｜边 Claim 归位：本体做骨架、PIKE-RAG 填内容（2026-12-25 第三轮，用户确认准则）｜校验 2fb0635e
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 enterprise-ontology `contrasts` pike-ra…→enterprise-ontology `contrasts` pike-ra…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 a84b206f
