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

### Claim: sandbox group 既是管理边界也是信任边界——组级托管身份所有沙箱都继承、都能换 Entra token；数据面只有 Data Owner 一个角色，分权只能靠拆组
- **ID**：aca-sandboxes-c01
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 组内共享镜像、快照、卷、secrets、托管身份、VNet 连接与 connectors，最多 10 万个沙箱。沙箱里跑的是不可信代码，组的身份有什么权限，被注入的代码就能拿到什么权限，所以不同信任等级的工作负载要分组、组身份只授最小权限。删组不可逆，连同里面的一切一起删。

### Claim: 把"沙箱长什么样"拆成三层固定下来——镜像定文件系统、规格档位定资源、快照定运行时状态，可写成可评审的 YAML
- **ID**：aca-sandboxes-c02
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 镜像有公共（含 `claude`、`copilot` 等 agent 预设）、自定义、提交三种；规格 XS 到 3XL 七档；快照捕获内存与磁盘，可挂起恢复、fan-out 克隆、打检查点，从快照新建沿用快照规格。实测把 pip 装好、出站收紧后打成快照，之后每个任务 4 秒起来；同名快照可以重复创建，按名字起沙箱可能起错。

### Claim: 出站在沙箱外的代理上管，但默认不限制——Deny + Full 后实测被拒请求回 403、直连 IP 断开；规则首条命中，可在代理上注入凭据或挂 webhook 动态决策
- **ID**：aca-sandboxes-c03
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 新沙箱访问 github 和 example.com 都是 200；改成默认拒绝、只放行 pypi 两个域名后，pypi 200、github 403（Full 模式下代理解开 TLS 以 HTTP 拒绝）、直连 IP 断开，`aca sandbox egress decisions` 能查到每次命中的规则。Transform 可从组 secret 或托管身份取值改写请求头，hookRef 的失败默认 Deny。

### Claim: 产品站标 GA，但没有可用性 SLA、不支持可用区、单区域服务，默认 300 并发核配额
- **ID**：aca-sandboxes-c04
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 区域故障时只在运行中沙箱内存里的状态可能丢失，快照不能跨区域迁移，多区域要每区一个组、配置与镜像自己同步。官方 skill 里资源类型仍标 preview，Python SDK 是 beta，数据面示例 API 版本带 preview，与"GA"说法不一致。

### Claim: 挂起恢复在 Memory 模式下进程原样还在，但挂起期间 guest 时钟是冻结的；默认自动挂起实测为 600 秒（文档写 300 秒）
- **ID**：aca-sandboxes-c05
- **来源**：[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 后台计数进程挂起 35 秒再恢复，PID 不变、计数接着走，但 guest 开机时长只走了 3 秒——沙箱里的代码感觉不到自己睡过，恢复后 token、租约可能已经过期。stop 约 4 秒、resume 约 2 秒；最后一次活动十多分钟后沙箱确实自己停了。

### Claim: 一次 exec 的时间几乎全花在网络往返上——从亚洲调 centralus 约 2 秒、eastasia 约 1.2 秒，每次仍有约 1 秒固定开销
- **ID**：aca-sandboxes-c06
- **来源**：[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 一次 exec = 本地取 token（约 0.5 秒）+ GET 沙箱信息 + POST 执行，两次请求各建一次连接，到 centralus 新建 TLS 约 0.55 秒。对人不算什么，对本地 agent 就是每调一次工具多等 1~2 秒；这也是把 agent 整个装进沙箱快得多的原因（见 [[agent-in-sandbox-remote-control]]）。

### Claim: 沙箱里可以跑 code tunnel，把这台 microVM 接进 VS Code Agents window 当远程主机；但 harness 的终端沙箱在里面因缺 /dev/net/tun 起不来，要关掉
- **ID**：aca-sandboxes-c07
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 用自带 VS Code CLI 的 `azure-dev` 镜像，关掉自动挂起，`code tunnel` 用 GitHub 设备码登录后，沙箱以 `aca-sandbox-lab · Connected` 出现在 Environment 选择器里；进程列表里有 `code agent host` 与 `copilot-runtime --headless`，会话状态在沙箱的 `~/.copilot/session-state/`。沙箱里没有 `/dev/net` 目录，slirp4netns 拿不到 `/dev/net/tun`，见 [[harness-terminal-sandbox]]。

## 冲突与演进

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
