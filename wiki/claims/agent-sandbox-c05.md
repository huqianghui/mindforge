---
title: "凭据不进沙箱、由沙箱外的中介在出站时注入——四个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权"
id: agent-sandbox-c05
tags:
  - wiki
  - claim
---

### Claim: 凭据不进沙箱、由沙箱外的中介在出站时注入——四个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权
- **ID**：agent-sandbox-c05
- **关于**：[[agent-sandbox]]、[[credential-out-of-sandbox]]
- **关于关系**：[[credential-out-of-sandbox]] `part-of` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-11-02｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]

> OpenSandbox Credential Vault、Agent Substrate `atenet-egress`、Copilot Managed Runtime 宿主中介、AKS agentgateway + 凭据代理都让沙箱只拿占位符、在唯一出口处注入真实凭据。2026-11-14 升格为独立概念页，机制、边界与实测全部归口 [[credential-out-of-sandbox]]，本条只保留结论。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 74feb697
