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
- **置信度**：0.85
- **状态**：active

> OpenSandbox Credential Vault、Agent Substrate `atenet-egress`、Copilot Managed Runtime 宿主中介、AKS agentgateway + 凭据代理都让沙箱只拿占位符、在唯一出口处注入真实凭据。2026-11-14 升格为独立概念页，机制、边界与实测全部归口 [[credential-out-of-sandbox]]，本条只保留结论。
