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
- **关于关系**：[[fabric-iq]] `contrasts` [[ontology-coverage-testing]]；[[ontology-coverage-testing]] `contrasts` [[fabric-iq]]
- **来源**：[[Ontology系列03：Fabric-IQ新版本体做什么、不做什么]]
- **首次出现**：2026-12-03
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 按 [[ontology-coverage-testing]] 的六项做法逐项对照：覆盖清单要自己做，尤其标出继承、语义模型绑定、多底表这些会掉队的元素；绑定覆盖检查（孤儿、基数）平台只校验定义和能否进图，其余全靠自己；按关系路径的测试题平台只有 agent 自出题自测；硬规则检查全部自己做（Activator 或数据管道）；生成的查询每次都展示，但能否导出统计文档没写；多跳两条路对照平台有物化图和 GQL，对照测试要自己做。以上功能目前都是 preview，旧版体验据文章 2027-01-31 退役（本次未找到原文出处）。
