---
title: "本体不是买来就能用的产品，而是要深度实施的方案——派驻前线部署工程师手工梳理每个对象类型和关系，AI 能辅助但业务理解靠人；全组织共享后还要解决变更冲突、版本发布与权限隔离"
id: enterprise-ontology-c13
tags:
  - wiki
  - claim
---

### Claim: 本体不是买来就能用的产品，而是要深度实施的方案——派驻前线部署工程师手工梳理每个对象类型和关系，AI 能辅助但业务理解靠人；全组织共享后还要解决变更冲突、版本发布与权限隔离
- **ID**：enterprise-ontology-c13
- **关于**：[[enterprise-ontology]]、[[forward-deployed-engineer]]
- **来源**：[[Palantir数据本体论：从概念到产品]]
- **首次出现**：2026-03-18
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-03-18｜支持｜[[Palantir数据本体论：从概念到产品]]
  - 官方文档｜2026-12-28｜支持｜[Dev versus Delta（Palantir 官方博客）](https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87)｜Deltas (Forward Deployed Software Engineers) deploy our software platforms to customers；embeds directly with our customers
  - 官方文档｜2026-12-28｜支持｜[Palantir AI FDE 文档](https://www.palantir.com/docs/foundry/ai-fde/overview/)｜AI FDE is an interactive agent that operates Foundry for you … build and maintain your ontology；建议开 Global Branching 承接它的本体编辑
  - 官方文档｜2026-12-28｜支持｜[Palantir 本体分支文档](https://www.palantir.com/docs/foundry/ontologies/branching-ontology)｜本体改动走 Global Branching：提案、逐资源审批、merge check 查与 main 的冲突、rebase。原文"AI 实时监测本体变更并预警冲突"未找到依据；权限与密级隔离本轮未核
- **复核**：2026-12-28 修订——依据：[Dev versus Delta（Palantir 官方博客）](https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87)、[Palantir AI FDE 文档](https://www.palantir.com/docs/foundry/ai-fde/overview/)、[Palantir 本体分支文档](https://www.palantir.com/docs/foundry/ontologies/branching-ontology)

> 把一个组织的业务完整映射成本体是极其复杂的工程。Palantir 的做法是向客户派驻 FDE，深入业务流程、手工建模；AIP 推出后部分建模可以由 AI 辅助，但核心的业务理解和决策仍依赖人类专家——这种重度定制化本身就是它的壁垒之一。本体被全组织共享以后的挑战是灵活性与版本冲突，对应手段是分支提案加合并检查（2026-12-28 复核：本体改动走 Global Branching，提案逐项审批、合并前检查与主干的冲突、冲突了先 rebase；原写的"AI 实时监测本体变更并预警冲突"没有找到依据）、自研的部署与版本管理平台（版本控制、灰度、回滚）、军工级的权限与密级隔离。这一条和 [[forward-deployed-engineer]] 的"FDE 是外部调节器"互相印证：本体越深，越需要持续的人在客户现场调节。


> 2026-12-28 复核补充：AI 辅助建模已经做成了产品 AI FDE——一个按自然语言操作 Foundry 的 agent，能建对象类型、写转换、维护本体，编辑走分支等人审。业务理解靠人这一点不变。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ef364fa5
- 2026-12-28 15:09｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Dev versus Delta（Pal…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：FDE 由官方博客支持；AI 辅助建模已有 AI FDE 产品；冲突处理是 Global Branching 的提案审批与合并检查，不是"AI 实时监测"｜校验 d291ed94
