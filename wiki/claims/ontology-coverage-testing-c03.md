---
title: "平台自带的\"自测\"只能算冒烟测试——Fabric IQ 发布后 agent 自己出题、自己用查询回答，题目是模型出的、没有标准答案，覆盖测试的六项里大半要自己补"
id: ontology-coverage-testing-c03
tags:
  - wiki
  - claim
---

### Claim: 平台自带的"自测"只能算冒烟测试——Fabric IQ 发布后 agent 自己出题、自己用查询回答，题目是模型出的、没有标准答案，覆盖测试的六项里大半要自己补
- **ID**：ontology-coverage-testing-c03
- **关于**：[[ontology-coverage-testing]]、[[fabric-iq]]
- **关于关系**：[[fabric-iq]] `contrasts` [[ontology-coverage-testing]]
- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-03｜支持｜[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
  - 官方文档｜2026-12-28｜支持｜[Use the Ontology Agent (Preview)](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)｜自测是 agent 生成代表性问题并用对绑定数据的查询回答；按绑定选引擎并展示查询；功能为 preview
  - 官方文档｜2026-12-28｜支持｜[Generate Ontology from Semantic Models](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-generate-from-semantic-models)｜结果为空或查询失败时需自己核对源数据和绑定
- **复核**：2026-12-28 确认——依据：[Use the Ontology Agent (Preview)](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-agent)、[Generate Ontology from Semantic Models](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-generate-from-semantic-models)

> 逐项对照见 [[fabric-iq]] 最后一条 Claim：平台提供了按绑定选引擎、每次展示查询、物化图与 GQL，但清单本身、绑定检查、专家标准答案与路径覆盖统计、硬规则检查、查询日志统计、两条路对照测试都要自己做。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a406b7e2
- 2026-12-28 16:40｜/revalidate｜最近更新 2026-12-06→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Use the Ontology Age…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Microsoft Learn 当前文档仍写"让 agent 生成有代表性的问题并用对绑定数据的查询回答"，agent 按绑定选 KQL/SQL/DAX/GQL 并展示查询；文档没有标准答案、路径覆盖统计这类机制，且仍是 preview，与原判断一致。｜校验 3e998299
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 ontology-coverage-testing `contrasts` f…→fabric-iq `contrasts` ontology-coverage…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 19703a0d
