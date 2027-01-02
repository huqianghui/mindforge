---
title: "Hosted Agent 已经是\"framework 自选、runtime 托管\"——客户说\"不想只有 Hosted Agent\"，本质是想把 runtime 这一半也换成自己的"
id: foundry-agent-type-selection-c10
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 已经是"framework 自选、runtime 托管"——客户说"不想只有 Hosted Agent"，本质是想把 runtime 这一半也换成自己的
- **ID**：foundry-agent-type-selection-c10
- **关于**：[[foundry-agent-type-selection]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]、[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2027-01-02
- **最近核实**：2027-01-02
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 官方文档｜2026-11-02｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
  - 官方文档｜2027-01-02｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜"use any framework (Agent Framework, LangGraph, Semantic Kernel, or custom code)"，打成镜像推到 ACR；平台分配专属 Entra agent identity 与端点；"per-session VM-isolated sandboxes"、scale-to-zero 后带状态恢复；协议为 Responses、Invocations、Invocations (WebSocket)；"You own the code that runs inside the sandbox. The platform owns the endpoint, identity, scaling, and session state"
- **复核**：2027-01-02 确认——依据：[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)

> Hosted Agent 用任意框架（MAF / LangGraph / OpenAI Agents SDK）写、打成镜像，Foundry 负责每会话 VM 级沙箱、闲置回收与带状态恢复、Entra agent identity 与 Responses / Invocations 端点。所以选型主线"是否需要自己控制 Agent Runtime"在三层划分下可以说得更准：framework 那一半已经自选，争议只在 Runtime 层；自建 runtime 的对照清单是 kagent CRD + GitOps、AKS Kata 节点池 + agent-sandbox / OpenSandbox、PostgreSQL / Dapr state store、Workload Identity → Entra Agent ID、kmcp + agentgateway、OTel → App Insights，换来数据与执行环境留在自己网络里、隔离与出站可按安全要求定制。与 Agent 365（Platform 层）不冲突。见 [[agent-infra-three-layers]]。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 51577015
- 2027-01-02 12:37｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 95d24c92
- 2027-01-02 12:39｜Loop⑥｜最近更新 2026-11-04→2027-01-02；复核 （无）→2027-01-02 确认——依据：[Hosted agents in Fou…；新增证据 官方文档/支持｜状态 stale→active｜确认：Hosted agents 官方页仍写任意框架打镜像、平台托管每会话 VM 级沙箱、Entra agent identity 与 Responses/Invocations 端点｜校验 0b80b487
