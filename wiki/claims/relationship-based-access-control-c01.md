---
title: "有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写\"有权限\""
id: relationship-based-access-control-c01
tags:
  - wiki
  - claim
---

### Claim: 有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写"有权限"
- **ID**：relationship-based-access-control-c01
- **关于**：[[relationship-based-access-control]]、[[agent-sandbox]]
- **关于关系**：[[relationship-based-access-control]] `constrains` [[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]、[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]、[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **首次出现**：2026-11-11
- **最近更新**：2026-12-21
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-11｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 推断｜2026-11-11｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]
  - 推断｜2026-11-11｜支持｜[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **复核**：2026-12-21 合并——并入重复 Claim agent-sandbox-c14（已删除），保留本条

> 模型：`resource_action` 上定义 requested: [app]、granted: [app]、published: [app:*]、perform: requested and granted and published。对象是"资源 UID + 确切动作"，动作是不透明字符串（git.read 不蕴含 git.write，无通配动作）。本机实测：只有申请 false、申请 + 批准 false、三条都在 true；另一应用只有批准无申请 false。主体和对象用 UID 不用名字——删了重建同名对象，旧元组还在会悄悄继承授权。对象 ID 不能含 `#`（它是"对象#关系"分隔符），否则 400。操作顺序：先批准再申请，否则新会话整体建不了（第 04 篇实测）。

> 合并自 agent-sandbox-c14（2026-12-21）：应用申请了一个未批准的动作时，运行中的会话照常、只拒那一个动作，但新会话整个建不了，接口只返回笼统 503，要看应用状态才知道缺批准（"整份申请一起算"是从现象推断）；owner 补批准后运行中会话 5 秒内可用。所以加新权限先让 owner 批准，再在应用里加申请。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d822a8e0
