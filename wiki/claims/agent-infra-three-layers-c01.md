---
title: "Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面——两者不在同一层，自建 runtime 与 Agent 365 不冲突"
id: agent-infra-three-layers-c01
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面——两者不在同一层，自建 runtime 与 Agent 365 不冲突
- **ID**：agent-infra-three-layers-c01
- **关于**：[[agent-infra-three-layers]]、[[agent-platform]]、[[foundry-agent-type-selection]]
- **关于关系**：[[agent-platform]] `part-of` [[agent-infra-three-layers]]；[[agent-infra-three-layers]] `grounds` [[foundry-agent-type-selection]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]

> Foundry Hosted Agent 是"framework 自选、runtime 托管"：任意框架写的 agent 打成容器，平台负责镜像版本、agent 身份、会话存储、每会话一个 VM 级沙箱。Agent 365 是 Platform 层（统一注册表 + Entra Agent ID + Defender / Purview），它不运行 agent。所以跑在自己 AKS 上的 agent 照样能申请 Entra Agent ID、登记进 Agent 365。客户要的"自主可控"多数指 Runtime 这一层，而不是自己再造一个 Platform；三条路（Hosted Agent / 自建 runtime / API 型 agent 就是普通服务）可在同一企业并存，身份与台账统一收在 Entra 与 Agent 365。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 65fc9a8e
- 2026-12-25 14:23｜/edge-claims｜关于 agent-infra-three-layers、agent-platform→agent-infra-three-layers、agent-platform…；关于关系 agent-platform `part-of` agent-infra-th…→agent-platform `part-of` agent-infra-th…｜不变｜边 Claim 归位：三层模型是 Foundry 选型的依据：Hosted 是 Runtime、Agent 365 是 Platform（2026-12-25 第三轮，用户确认准则）｜校验 449de28c
