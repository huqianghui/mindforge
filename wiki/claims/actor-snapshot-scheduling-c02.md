---
title: "快照范围决定恢复后剩什么——OpenSandbox 用 BatchSandbox 时 rootfs 快照保留整个容器文件系统（含 `/tmp` 与 harness 原生会话文件），不保留内存与进程；换成 agent-sandbox 作 workload provider，暂停只剩 PVC"
id: actor-snapshot-scheduling-c02
tags:
  - wiki
  - claim
---

### Claim: 快照范围决定恢复后剩什么——OpenSandbox 用 BatchSandbox 时 rootfs 快照保留整个容器文件系统（含 `/tmp` 与 harness 原生会话文件），不保留内存与进程；换成 agent-sandbox 作 workload provider，暂停只剩 PVC
- **ID**：actor-snapshot-scheduling-c02
- **关于**：[[actor-snapshot-scheduling]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]、[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]、[[Agent基础设施系列03：kagent与Agent-Substrate]]
- **首次出现**：2026-11-10
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-10｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]｜步骤：OpenSandbox 用 BatchSandbox 暂停再恢复，核对恢复后保留的文件范围
  - 推断｜2026-11-10｜支持｜[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]
  - 推断｜2026-11-10｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
- **复核**：2026-11-16 修订——依据：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（11-15 修订：两种 workload provider）、[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]

> OpenSandbox 在沙箱所在节点起 commit Job，经 containerd 把容器 rootfs 提交成 OCI 镜像推 ACR，沙箱容器与出站边车各一份；暂停走同一机制。实测：第一轮在 `/root/work` 与 `/tmp` 各写文件、起 `sleep 3600` 后台进程、记暗号；暂停 5 分多钟后第二轮——两个文件都在、harness 答出暗号（原生会话文件在 rootfs 里随快照走）、后台进程没了但 PID 文件还在、`uptime` 是新 VM、主机名换了。对照 Agent Substrate 的两档：MEMORY（进程从冻结处继续）vs VOLUMES / ROOTFS（只存文件、进程冷启动）。编码 harness 每轮本来就是重新启动的进程，rootfs 档已足够续接上下文。**适用范围**：上述实测是 OpenSandbox 以 BatchSandbox 作 workload provider（参考实现的测试配置，快照目前只能从 BatchSandbox 生成）。生产配置让 OpenSandbox 直接建 agent-sandbox 的 Sandbox，暂停变成删 Pod 留 PVC，`/tmp` 与 rootfs 不再保存，要续接就得把原生会话文件和工作区放进 PVC（[[agent-sandbox]] 两种暂停语义一条）。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a0bef6d9
