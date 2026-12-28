---
title: "多个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机制可以是 egress 代理，也可以是浏览器宿主中介"
id: credential-out-of-sandbox-c01
tags:
  - wiki
  - claim
---

### Claim: 多个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机制可以是 egress 代理，也可以是浏览器宿主中介
- **ID**：credential-out-of-sandbox-c01
- **关于**：[[credential-out-of-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]、[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]
- **首次出现**：2026-10-29
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-29｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-10-29｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-10-29｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 推断｜2026-10-29｜支持｜[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]
  - 官方文档｜2026-12-28｜支持｜[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)｜出站代理按规则把 sandbox group secret 注入匹配请求，沙箱内代码拿不到值——同一做法的第五个平台
- **复核**：2026-12-28 修订——依据：[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)

> **原论断**：四个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机制可以是 egress 代理，也可以是浏览器宿主中介
>
> **修订说明（2026-12-28 修订）**：原标题写"四个独立平台的同一做法"。2026-12-28 复核 agent-sandbox-c05 时发现 ACA Sandboxes 的官方出站代理也在出口处注入凭据，至少已有五个平台，数量还会变，两条一起改为"多个独立平台"。
>
> 以下为原记录：
>
> OpenSandbox Credential Vault：沙箱进程只拿假值，egress sidecar 透明拦截 HTTPS，按 scheme / host / method / path **恰好命中一条**绑定规则才注入真实认证头，多条命中视为歧义拒绝；vault 只写不可读。坑：egress 须 `dns+nft` 模式（只靠 DNS 时直连 IP 可绕过）、不能与同 pod 的 Istio / Envoy 透明代理共存、vault 只在 sidecar 内存（暂停恢复后为空，须显式重新注入）、读不到 vault 时失败关闭（小请求 503、流式断开）。Agent Substrate：actor 的身份证书、JWT、API key、云 token 都不在沙箱里，由 `atenet-egress` 注入。Copilot Managed Runtime：宿主是唯一出口，机制为 iframe + CSP + JSON-RPC。AKS 参考实现：Pod 网络策略只放 DNS 与出站网关 8443，出站边车透明接住请求、用 Pod 证书建 mTLS CONNECT 隧道，网关选路由、问授权、通过才取凭据。四者均有实现或实测。


> 2026-12-28 复核补充：ACA Sandboxes 的出站代理同样按规则把 sandbox group 的 secret 注入匹配的请求，沙箱里的代码拿不到值。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6c591844
- 2026-12-28 16:28｜/revalidate｜论断 四个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机…→多个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机…；最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Control egress | ACA…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75｜修订：与 agent-sandbox-c05 同步：ACA Sandboxes 官方出站代理也在出口注入 secret，平台不止四个，标题改为多个｜校验 7f601b5c
