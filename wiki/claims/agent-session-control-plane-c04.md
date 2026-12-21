---
title: "控制通道只有一个方向——只有控制面持有沙箱生命周期 API 身份，沙箱只产出数据；需要另一个隔离环境只能走 agent 调 agent，由控制面代分配、只允许一跳、子会话不继承父权限"
id: agent-session-control-plane-c04
tags:
  - wiki
  - claim
---

### Claim: 控制通道只有一个方向——只有控制面持有沙箱生命周期 API 身份，沙箱只产出数据；需要另一个隔离环境只能走 agent 调 agent，由控制面代分配、只允许一跳、子会话不继承父权限
- **ID**：agent-session-control-plane-c04
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]、[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-09
- **最近更新**：2026-11-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（2026-11-15 修订）、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 平台和 harness 之间唯一的接口是沙箱里的执行守护进程（执行命令、读写文件）。沙箱没有 ServiceAccount token、连不上 Kubernetes API、出站只走网关，harness 被劫持也没法让控制面替它做事。harness 内部的 subagent（Claude Code Task、Codex 子任务）都是同一 VM 里的进程。agent 调 agent 的约束：目标 owner 按源应用与动作逐项批准、每次请求核对源 Pod / 会话 / 应用、子会话归属源会话（知道 ID 不等于有权访问）、子沙箱权限只按目标应用自己的声明与批准计算、不共享文件系统。参考实现自列缺口：子会话无配额限流、幂等键只防重试不防刷、撤销委托后已打开的更新流还能持续几分钟。来自对一个参考实现的阅读与部署。
