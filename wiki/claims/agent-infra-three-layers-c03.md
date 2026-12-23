---
title: "三层能不能换取决于层间接口——Framework↔Runtime 靠镜像、协议、外置状态；Runtime↔Platform 靠身份、网关、trace"
id: agent-infra-three-layers-c03
tags:
  - wiki
  - claim
---

### Claim: 三层能不能换取决于层间接口——Framework↔Runtime 靠镜像、协议、外置状态；Runtime↔Platform 靠身份、网关、trace
- **ID**：agent-infra-three-layers-c03
- **关于**：[[agent-infra-three-layers]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]、[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]

> Framework ↔ Runtime：容器镜像、调用协议（Responses / Invocations / A2A / ACP）、外置的状态存储——守住这三样，同一份 agent 代码可在 Hosted Agent 与 AKS 上的 kagent 之间切换（"状态存储外置，不要把会话和 checkpoint 留在进程内存里，否则 runtime 一换就断"）。Runtime ↔ Platform：agent 身份（Entra Agent ID）、网关路由、OTel trace，并且 trace 要按逻辑 agent 身份而不是 pod 名归集。"同一镜像不改就换 runtime"尚未实测，待系列 04 的 PoC 2 验证后调整置信度。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1bf454c7
