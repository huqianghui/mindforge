---
title: "编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness"
id: agent-framework-c04
tags:
  - wiki
  - claim
---

### Claim: 编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness
- **ID**：agent-framework-c04
- **关于**：[[agent-framework]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `uses` [[agent-framework]]
- **来源**：[[Foundry-Agent三种形态对比与选型]]、[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 推断｜2026-11-16｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
  - 官方文档｜2026-12-28｜支持｜[Build a workflow in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow)｜2026-12-01 退役；新建 workflow 用 Microsoft Agent Framework
  - 官方文档｜2026-12-28｜限定｜[Build a workflow in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow)｜迁移路径还含 Azure Logic Apps（保留可视化）与 A2A；退役后 YAML 定义仍可作为 hosted agent 运行
  - 官方文档｜2026-12-28｜支持｜[Workflow orchestrations in Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/)｜内置 sequential、concurrent、handoff、group chat、Magentic
- **复核**：2026-12-28 修订——依据：[Build a workflow in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow)、[Workflow orchestrations in Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/)

> Foundry Workflows（portal 设计器 + YAML，底层就是 Microsoft Agent Framework）定于 2026-12-01 退役，确定性多 agent 协作收敛为三种机制：Hosted Agent 内用 framework / harness 的编排原语（sequential、concurrent、group-chat、handoff，另有 Magentic）、A2A 做跨团队委派、Skills 封装流程性知识；要保留可视化低代码的，官方迁移指引另列 Azure Logic Apps，存量 YAML workflow 也可作为 hosted agent 继续运行——Foundry 本身不再提供托管的可视化编排，编排主要交还 framework 生态。对 framework 层的含义：审批、业务规则、多 agent 交接这些"事先能写清"的编排归 framework；需要"自己想办法把活干完"的那一步交给一个 harness（如 MAF workflow 的某个节点调用 GitHub Copilot SDK）。平台侧产品事实见 [[foundry-agent-type-selection]] 的 Workflow 退役 Claim。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 00b548ee
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜关于关系 agent-framework `produces` agent-harness→agent-harness `uses` agent-framework｜不变｜冲突检测边层面问题裁决（2026-12-28）：边改为 agent-harness uses agent-framework｜校验 7b9ed75f
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Build a workflow in …；新增证据 官方文档/支持、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：退役日期（2026-12-01）、迁移指引移回 Agent Framework 的主线都核到；但官方迁移表还列了 Azure Logic Apps（保留可视化低代码）与 A2A 两条出路，且退役后 Foundry 仍可运行以 hosted agent 部署的 YAML workflow 定义，"微软没有再造托管编排产品、完全交还 framework"的说法过满，需限定。｜校验 63561463
