---
title: "池化沙箱不套用服务端的隔离运行时配置——Pool 模板漏写 runtimeClassName 就静默跑成 runc，且宽松 toleration 会让它混跑在 Kata 节点上"
id: agent-sandbox-c20
tags:
  - wiki
  - claim
---

### Claim: 池化沙箱不套用服务端的隔离运行时配置——Pool 模板漏写 runtimeClassName 就静默跑成 runc，且宽松 toleration 会让它混跑在 Kata 节点上
- **ID**：agent-sandbox-c20
- **关于**：[[agent-sandbox]]、[[kata-containers]]
- **来源**：[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **置信度**：0.85
- **状态**：active

> OpenSandbox 的 server 配了 secure_runtime=kata，但 Pool 的 Pod 是提前建好的，server 改不了它；故意不写 runtimeClassName 的池领出来的沙箱 uname -r 是宿主内核，全程无报错；Pool 模板 toleration 写 operator: Exists，这些 runc Pod 被调度到 Kata 节点与真沙箱混跑。对策：每个 Pool 显式写 runtimeClassName，上线前在领到的沙箱里对比内核，或用 Kyverno / Gatekeeper 在准入时拒绝。AKS 实测。
