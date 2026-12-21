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
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> Hosted Agent 用任意框架（MAF / LangGraph / OpenAI Agents SDK）写、打成镜像，Foundry 负责每会话 VM 级沙箱、闲置回收与带状态恢复、Entra agent identity 与 Responses / Invocations 端点。所以选型主线"是否需要自己控制 Agent Runtime"在三层划分下可以说得更准：framework 那一半已经自选，争议只在 Runtime 层；自建 runtime 的对照清单是 kagent CRD + GitOps、AKS Kata 节点池 + agent-sandbox / OpenSandbox、PostgreSQL / Dapr state store、Workload Identity → Entra Agent ID、kmcp + agentgateway、OTel → App Insights，换来数据与执行环境留在自己网络里、隔离与出站可按安全要求定制。与 Agent 365（Platform 层）不冲突。见 [[agent-infra-three-layers]]。
