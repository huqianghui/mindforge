---
title: "管理员也作为一个 agent 运行，但权限由平台在 agent 之外收窄——没有 exec 例外、不能读写 Secret、改不了自己的登录元数据，针对它的准入 webhook 都是 fail-closed"
id: resident-vs-session-agent-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: 管理员也作为一个 agent 运行，但权限由平台在 agent 之外收窄——没有 exec 例外、不能读写 Secret、改不了自己的登录元数据，针对它的准入 webhook 都是 fail-closed
- **ID**：resident-vs-session-agent-runtime-c05
- **关于**：[[resident-vs-session-agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
- **首次出现**：2026-11-17
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
  - 官方文档｜2026-12-28｜支持｜[Dynamic Admission Control](https://kubernetes.io/docs/reference/access-authn-authz/extensible-admission-controllers/)｜webhook failurePolicy 为 Fail 即 fail-closed（默认值），出错时拒绝请求
- **复核**：2026-12-28 确认——依据：[Dynamic Admission Control](https://kubernetes.io/docs/reference/access-authn-authz/extensible-admission-controllers/)

> 平台装好后 Operator 自动起一个 Hermes 实例做运维，带一组运维 skills，负责诊断和管理同一 Operator 下的所有普通实例；对其他平台 namespace 只有可选的只读诊断。与"记忆不授予权限"同一思路：agent 再能干，权限边界也由平台划定，不靠 agent 自觉。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b058791a
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：[Dynamic Admission Co…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：fail-closed 的语义被 Kubernetes 文档确认（webhook failurePolicy 默认 Fail、调用出错即拒绝请求）；"管理员 agent"本身与它的收窄权限是该参考实现的设计，来自库内文章，无外部来源可对，也无后续推翻。｜校验 42c2ccbc
