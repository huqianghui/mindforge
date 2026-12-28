---
title: "ACA Sandboxes"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - sandbox
  - aca-sandboxes
  - azure-container-apps
  - microvm
  - egress-policy
aliases:
  - "Azure Container Apps 沙箱"
  - "Azure Container Apps Sandboxes"
  - "sandbox group"
related:
  - "[[agent-sandbox]]"
  - "[[kata-containers]]"
  - "[[credential-out-of-sandbox]]"
  - "[[aks-vs-aca-sandbox]]"
  - "[[agent-in-sandbox-remote-control]]"
  - "[[harness-terminal-sandbox]]"
---

# ACA Sandboxes（Azure Container Apps 沙箱）

## 摘要

ACA Sandboxes 是 Azure Container Apps 里的一等资源（`Microsoft.App/SandboxGroups`），和 apps、jobs、dynamic sessions 并列，不需要 Container Apps environment。每个沙箱是一台带独立内核的 microVM，秒级启动，停止后不收计算费；入站与出站都经沙箱外的托管代理。管理用单独的 `aca` CLI（借用 `az login` 的身份），资源以区域级的 sandbox group 组织。

它是 agent 沙箱里"自己掌控的云上沙箱"一类：镜像、规格、出站、凭据、生命周期都由使用者定。和 AKS 上的 Kata 相比，产品化程度高得多，但可靠性与治理粒度还有缺口，见 [[aks-vs-aca-sandbox]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[aca-sandboxes-c01]] sandbox group 既是管理边界也是信任边界——组级托管身份所有沙箱都继承、都能换 Entra token；数据面只有 Data Owner 一个角色，分权只能靠拆组（可用 · active）
- [[aca-sandboxes-c02]] 把"沙箱长什么样"拆成三层固定下来——镜像定文件系统、规格档位定资源、快照定运行时状态，可写成可评审的 YAML（可用 · active）
- [[aca-sandboxes-c03]] 出站在沙箱外的代理上管，但默认不限制——Deny + Full 后实测被拒请求回 403、直连 IP 断开；规则首条命中，可在代理上注入凭据或挂 webhook 动态决策（已验证 · active）
- [[aca-sandboxes-c04]] 产品站标 GA，但没有可用性 SLA、不支持可用区、单区域服务，默认 300 并发核配额（可用 · active）
- [[aca-sandboxes-c05]] 挂起恢复在 Memory 模式下进程原样还在，但挂起期间 guest 时钟是冻结的；默认自动挂起实测为 600 秒（文档写 300 秒）（已验证 · active）
- [[aca-sandboxes-c06]] 一次 exec 的时间几乎全花在网络往返上——从亚洲调 centralus 约 2 秒、eastasia 约 1.2 秒，每次仍有约 1 秒固定开销（已验证 · active）
- [[aca-sandboxes-c07]] 沙箱里可以跑 code tunnel，把这台 microVM 接进 VS Code Agents window 当远程主机；但 harness 的终端沙箱在里面因缺 /dev/net/tun 起不来，要关掉（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[credential-out-of-sandbox-c08]] 托管沙箱也能做到"key 不进沙箱"——ACA 把模型 token 存进 sandbox group 的 secret，由出站代理对模型端点 Transform 改写 Authorization，沙箱里只配假 token；而经 Dev Tunnel 接 VS Code 的交互模式做不到这一点（已验证 · active）
- [[kata-containers-c05]] AKS 上的 Kata 用 Cloud Hypervisor 作 VMM——和 ACA Sandboxes 快照元数据里的 vmmType 是同一个，两边的墙同一量级（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[harness-terminal-sandbox]]：[[aca-sandboxes-c07]]
- 本页 `contrasts` [[kata-containers]]：[[kata-containers-c05]]
- 本页 `implements` [[credential-out-of-sandbox]]：[[credential-out-of-sandbox-c08]]
- [[harness-terminal-sandbox]] `contrasts` 本页：[[aca-sandboxes-c07]]
- [[kata-containers]] `contrasts` 本页：[[kata-containers-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c02）
- 2026-11-27：最初判断"ACA 用哪种 VMM 文档没公开"，同日从快照元数据 `vmmType: cloudhypervisor` 更正。
- GA 与 preview 说法并存（产品站 vs 官方 skill、SDK 版本），按"产品可用、可靠性与工具链仍在早期"理解。

## 关联概念

- [[agent-sandbox]] — `implements` 自己掌控的云上沙箱，每沙箱一台 microVM
- [[kata-containers]] — `contrasts` 同一个 Cloud Hypervisor，ACA 直接管 microVM，Kata 交给 Kubernetes 管
- [[credential-out-of-sandbox]] — `implements` 出站代理 Transform 从组 secret 注入凭据
- [[harness-terminal-sandbox]] — `contrasts` 套在里面会起不来

## 来源日记

- [[Agent基础设施系列10：ACA-Sandboxes]] — group 与信任边界、三层模板、网络与凭据、可靠性与配额
- [[Agent基础设施系列11：AKS与ACA的沙箱选型]] — 与 AKS Pod Sandboxing 的分层对比
- [[Agent基础设施系列12：本地coding-agent调用ACA沙箱]] — 基线实测：创建、exec 延迟、出站、挂起恢复
- [[Agent基础设施系列13：把coding-agent装进ACA沙箱]] — agent 装进沙箱、快照固化、VMM 实测
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 经 Dev Tunnel 接进 Agents window

## 修改记录

- 2026-12-25 14:17｜人工（/edge-claims 确认）｜批准关系 [[aca-sandboxes]] `implements` [[agent-sandbox]]｜—｜批准关系 [[aca-sandboxes]] `implements` [[agent-sandbox]]：产品实现概念，关系成立，暂无 Claim（2026-12-25 用户确认）｜校验 f9891b5f
