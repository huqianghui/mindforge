---
title: "一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零"
id: personal-knowledge-compiler-c07
tags:
  - wiki
  - claim
---

### Claim: 一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零
- **ID**：personal-knowledge-compiler-c07
- **关于**：[[personal-knowledge-compiler]]、[[graphrag]]
- **关于关系**：[[graphrag]] `contrasts` [[personal-knowledge-compiler]]
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：outdated
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-07｜支持｜[[Graph-Engineering的三重含义]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 wikilink、GraphRAG、实体消解：Notes/ 中 Graph-Engineering 文章）；33,000 美元为引用的第三方估算，未复核

> The AI Operator（2026-07-21）的核心洞察：GraphRAG 抽取管道花掉的大部分工程预算，是在恢复 wikilink 免费给你的东西。① **实体消解从构造上解决**——写下 `[[ADR-007]]` 的瞬间消解就完成了，零模糊合并、零复合误差（对照自动抽取：判定 "Dr. John Smith"/"J. Smith"/"John" 同一节点的错误率沿跳数乘法复合，每跳 95% 准确率 5 跳链只剩 77% 可信）；② **索引成本为零**——图在写入时构建，没有"每 chunk 一次 LLM 调用"的账单（对照 Microsoft GraphRAG 单个大型企业数据集约 33,000 美元索引估算，其修正版 LazyGraphRAG 把索引成本降到 0.1% 印证：便宜的结构图 + 查询时聪明遍历拿到大部分价值）。Graphiti（arXiv 2501.13956）的双时间线方案（"facts expire, not die"——新信息矛盾旧边时不删除而是关闭有效区间）正是 PKC Claims 的 outdated/stale 生命周期语义的图数据库实现。

## 修改记录

- 2026-12-23 11:54｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1256875b
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜只重算派生字段｜状态 active→outdated｜冲突 #14 裁决（2026-12-28）：用户判断"wikilink 已是 80% 的 GraphRAG 索引"有问题，要求删除；按 ID 不删文件的规则改为 outdated 退役。80% 是外部博文判断、本库没实测，且与 graphrag-c07 / c15、personal-knowledge-compiler-c12 的类型漂移、实体对不齐、边只来自已想到的联系相反｜校验 6301f771
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 personal-knowledge-compiler `contrasts`…→graphrag `contrasts` personal-knowledge…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 3fcf56de
