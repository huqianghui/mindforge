---
title: "Fabric IQ 解决的是统一语义与过程透明，不是正确性保证——规则执行、数据约束校验、多态查询、覆盖测试四块要在 PoC 里自己补，不能默认平台已兜住"
id: fabric-iq-c06
tags:
  - wiki
  - claim
---

### Claim: Fabric IQ 解决的是统一语义与过程透明，不是正确性保证——规则执行、数据约束校验、多态查询、覆盖测试四块要在 PoC 里自己补，不能默认平台已兜住
- **ID**：fabric-iq-c06
- **关于**：[[fabric-iq]]、[[ontology-coverage-testing]]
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
  - 官方文档｜2026-12-28｜支持｜[Define Business Rules (Preview)](https://learn.microsoft.com/is-is/fabric/iq/ontology/how-to-use-rules)｜业务规则只是自然语言定义，本体不对数据运行规则、不执行动作；新版体验无 Activator 集成
  - 官方文档｜2026-12-28｜支持｜[What Is Ontology (Preview)?](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)｜功能为预览；旧体验 2027-01-31 退役
  - 官方文档｜2026-12-28｜支持｜[Troubleshoot Ontology (Preview)](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-troubleshooting)｜已知问题：数据 agent 不支持用语义模型做绑定的本体；重复关系名会导致自然语言查询出错
  - 官方文档｜2026-12-28｜支持｜[Use the Ontology Agent (Preview)](https://learn.microsoft.com/en-us/Fabric/iq/ontology/how-to-use-ontology-agent)｜agent 每次展示执行的查询；存在 GraphModel 时用 GQL 做关系遍历
- **复核**：2026-12-28 修订——依据：[Define Business Rules (Preview)](https://learn.microsoft.com/is-is/fabric/iq/ontology/how-to-use-rules)、[What Is Ontology (Preview)?](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)、[Troubleshoot Ontology (Preview)](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-troubleshooting)

> 按 [[ontology-coverage-testing]] 的六项做法逐项对照：覆盖清单要自己做，尤其标出继承、语义模型绑定、多底表这些会掉队的元素；绑定覆盖检查（孤儿、基数）平台只校验定义和能否进图，其余全靠自己；按关系路径的测试题平台只有 agent 自出题自测；硬规则检查全部自己做（本体里的规则只是自然语言定义、不对数据执行，新版体验也没有 Activator 集成，要在底表上另用 Activator 或数据管道实现）；生成的查询每次都展示，但能否导出统计文档没写；多跳两条路对照平台有物化图和 GQL，对照测试要自己做。以上功能目前都是 preview，旧版体验按 Microsoft Learn 本体概览页将于 2027-01-31 退役。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8f8454ba
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-12-06→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Define Business Rule…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：规则是自然语言定义、本体不对数据执行，核到并更强了；旧体验 2027-01-31 退役在 Learn 原文核到，可去掉"未找到原文出处"；但新版体验没有 Activator 集成，正文"Activator 或数据管道"要改写。｜校验 3750f80d
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 fabric-iq `contrasts` ontology-coverage…→fabric-iq `contrasts` ontology-coverage…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 6b95c58a
