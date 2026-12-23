---
title: "和 RBAC、策略引擎的分工——RBAC 管集群 API，策略引擎擅长条件组合，关系型擅长归属、共享与多方关系，并原生支持反查"
id: relationship-based-access-control-c02
tags:
  - wiki
  - claim
---

### Claim: 和 RBAC、策略引擎的分工——RBAC 管集群 API，策略引擎擅长条件组合，关系型擅长归属、共享与多方关系，并原生支持反查
- **ID**：relationship-based-access-control-c02
- **关于**：[[relationship-based-access-control]]
- **来源**：[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]、[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]

> RBAC：主体绑定角色、角色对资源有动词，数据在 Role / RoleBinding。可以把外部资源定义成 CRD、让网关调 SubjectAccessReview 把 RBAC 当粗粒度策略库，但主体只能是 ServiceAccount（区分会话就得每会话一个）、表达不了三方交集与审批、没有条件。策略引擎（OPA）：规则对输入和外部数据求值，三份数据都要推送，反查"这个应用能做哪些动作"要自己实现。关系型：ListObjects / ListUsers 直接给出"应用 A 能做的动作""谁能对 R 做 git.read"，用于控制台展示与权限盘点（通配主体 app:* 不会被 ListUsers 列出）。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 af7b2e4a
