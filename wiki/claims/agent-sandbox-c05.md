---
title: "凭据不进沙箱、由沙箱外的中介在出站时注入——多个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权"
id: agent-sandbox-c05
tags:
  - wiki
  - claim
---

### Claim: 凭据不进沙箱、由沙箱外的中介在出站时注入——多个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权
- **ID**：agent-sandbox-c05
- **关于**：[[agent-sandbox]]、[[credential-out-of-sandbox]]
- **关于关系**：[[credential-out-of-sandbox]] `part-of` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-11-02｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 官方文档｜2026-12-28｜支持｜[OpenSandbox Credential Vault](https://github.com/alibaba/OpenSandbox/blob/main/docs/guides/credential-vault.md)｜沙箱只拿占位符，由出站代理在放行请求上注入认证头
  - 官方文档｜2026-12-28｜支持｜[Agent Substrate README](https://github.com/agent-substrate/substrate)｜"Zero credentials in the sandbox ... atenet-egress injects credentials into approved outbound requests outside the sandbox"
  - 官方文档｜2026-12-28｜支持｜[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)｜出站代理按规则把 sandbox group secret 注入匹配请求，沙箱内代码拿不到值
  - 官方文档｜2026-12-28｜限定｜[Agent Substrate egress-credential-injection](https://github.com/agent-substrate/substrate/blob/main/docs/guides/egress-credential-injection.md)｜注入需要网关终止并重新发起 TLS，注入点本身在信任边界内
  - 官方文档｜2026-12-28｜限定｜[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)｜放行的目标上仍可用可用凭据改资源，访问不限于读取
- **复核**：2026-12-28 修订——依据：[OpenSandbox Credential Vault](https://github.com/alibaba/OpenSandbox/blob/main/docs/guides/credential-vault.md)、[Agent Substrate README](https://github.com/agent-substrate/substrate)、[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)

> **原论断**：凭据不进沙箱、由沙箱外的中介在出站时注入——四个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权
>
> **修订说明（2026-12-28 修订）**：原标题写"四个独立平台的同一做法"。复核时 ACA Sandboxes 的官方出站代理也在做同样的事，至少已有五个平台，数量还会变，标题改为"多个独立平台"，正文补入 ACA。
>
> 以下为原记录：
>
> OpenSandbox Credential Vault、Agent Substrate `atenet-egress`、ACA Sandboxes 的出站代理、Copilot Managed Runtime 宿主中介、AKS agentgateway + 凭据代理都让沙箱只拿占位符、在唯一出口处注入真实凭据。2026-11-14 升格为独立概念页，机制、边界与实测全部归口 [[credential-out-of-sandbox]]，本条只保留结论。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 74feb697
- 2026-12-28 16:18｜/revalidate｜论断 凭据不进沙箱、由沙箱外的中介在出站时注入——四个独立平台的同一做法；注入点仍在…→凭据不进沙箱、由沙箱外的中介在出站时注入——多个独立平台的同一做法；注入点仍在…；最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[OpenSandbox Credenti…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：OpenSandbox Credential Vault、Agent Substrate atenet-egress 的官方文档原句都读到了，"同一做法"成立；而且 ACA Sandboxes 官方出站代理现在也做同样的事（第五个平台），应补入；限定（"沙箱外注入点在可信计算基内、不防授权滥用"）也有官方文字支持。Copilot Managed Runtime 与 AKS agentgateway 凭据代理两项是库内系列，未做外部官方核实。｜校验 fcf4a46d
