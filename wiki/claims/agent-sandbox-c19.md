---
title: "执行平面里再分三层——隔离、编排、访问；agent-sandbox 与 OpenSandbox 在编排层同类，OpenSandbox 多一层访问层并能架在 agent-sandbox 上，共三种用法"
id: agent-sandbox-c19
tags:
  - wiki
  - claim
---

### Claim: 执行平面里再分三层——隔离、编排、访问；agent-sandbox 与 OpenSandbox 在编排层同类，OpenSandbox 多一层访问层并能架在 agent-sandbox 上，共三种用法
- **ID**：agent-sandbox-c19
- **关于**：[[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]、[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]

> 隔离层是 Kata（Pod 跑在独立 VM 里）；编排层管沙箱何时建、给谁、何时暂停删除（agent-sandbox 的 Sandbox / WarmPool / Claim，OpenSandbox 的 BatchSandbox / Pool）；访问层是生命周期 API 加沙箱内执行命令、读写文件的接口（OpenSandbox 的 lifecycle server + execd；agent-sandbox 的 SDK 对接尚早期的 sandboxd，常见做法是镜像自带 envd 或自写守护进程）。三种用法：只用 agent-sandbox（agent 是常驻服务时 router 转发 HTTP 即可，不要访问层）、只用 OpenSandbox、OpenSandbox 的 workload_provider 设为 agent-sandbox（直接建核心 Sandbox，要补 RBAC 与带 toleration 的模板；丢掉 WarmPool、模板生成的网络策略和 rootfs 快照）。参考实现生产走叠加、测试因快照只能从 BatchSandbox 生成而退回只用 OpenSandbox。AKS 实测。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e156ae40
