---
title: "Workflow Agent 定于 2026-12-01 退役、已移出官方类型，官方类型收窄为 Prompt/Hosted 二元，编排责任下沉到 Hosted 内 harness + A2A + Skills"
id: foundry-agent-type-selection-c07
tags:
  - wiki
  - claim
---

### Claim: Workflow Agent 定于 2026-12-01 退役、已移出官方类型，官方类型收窄为 Prompt/Hosted 二元，编排责任下沉到 Hosted 内 harness + A2A + Skills
- **ID**：foundry-agent-type-selection-c07
- **关于**：[[foundry-agent-type-selection]]、[[a2a-protocol]]
- **关于关系**：[[foundry-agent-type-selection]] `uses` [[a2a-protocol]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-31
- **最近更新**：2026-11-07
- **最近核实**：2026-07-31
- **等级**：可用
- **置信度**：0.75
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-31｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 官方文档｜2026-07-31｜支持｜[Agent Service Overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)｜官方类型只剩 Prompt / Hosted
  - 官方文档｜2026-07-31｜支持｜[Build a workflow in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow)

> 官方明确 "Microsoft Foundry is retiring workflows on **December 1, 2026**"，禁止新的生产依赖，存量 workflow 有官方迁移指南。Workflow Agent 不再是官方 agent 类型，Foundry Agent 类型收窄为 Prompt / Hosted 二元；姊妹篇《Foundry Toolbox与Skills深度解析》同日（2026-07-31）确认这一变化。"编排层"这个维度本身没有消失，只是载体从托管产品换成了代码级机制：确定性多 Agent 协作收敛为三层组合——Microsoft Agent Framework 的 workflow orchestrations（代码级编排，可打包为 Hosted Agent 部署）+ A2A 协议（preview，agent 间委派的平台级标准通道）+ Skills（能力承接）。对本决策选项 C 的影响：其"多 Agent 固定流程编排"适用条件与"流程即 YAML 天然可审计"优势均失效，标 `superseded`；选型框架主线从三选一收窄为二元（Prompt vs Hosted），原 Workflow 场景并入 Hosted 判断。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.85→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fc057133
- 2026-12-25 14:23｜/edge-claims｜关于 foundry-agent-type-selection→foundry-agent-type-selection、a2a-protoc…；关于关系 （无）→foundry-agent-type-selection `uses` a2a…｜不变｜边 Claim 归位：编排责任下沉到 Hosted 内 harness + A2A + Skills（2026-12-25 第三轮，用户确认准则）｜校验 20916106
