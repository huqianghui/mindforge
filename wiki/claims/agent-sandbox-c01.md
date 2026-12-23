---
title: "沙箱拆成三件事——隔离原语、环境的分配与回收、出站与凭据；Kata 与 agent-sandbox / OpenSandbox 是上下两层，只靠 runtimeClassName 衔接"
id: agent-sandbox-c01
tags:
  - wiki
  - claim
---

### Claim: 沙箱拆成三件事——隔离原语、环境的分配与回收、出站与凭据；Kata 与 agent-sandbox / OpenSandbox 是上下两层，只靠 runtimeClassName 衔接
- **ID**：agent-sandbox-c01
- **关于**：[[agent-sandbox]]、[[kata-containers]]
- **关于关系**：[[kata-containers]] `part-of` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]、[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]

> Kata 管"pod 里的容器怎么跑"，不认识 agent、会话、预热池；agent-sandbox 和 OpenSandbox 是 Kubernetes 控制器，管"pod 什么时候建、给谁用、什么时候回收"，自己不做隔离，只在生成的 pod 模板里写上 `runtimeClassName`。所以编排层二选一，运行时可以换 Kata、gVisor 或 runc，上层流程不变。只用 Kata 也能跑（Deployment 加一行 runtimeClassName），只是预热、认领、回收、路由都得自己写。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0b947b59
