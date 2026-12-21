---
title: "有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写\"有权限\""
id: relationship-based-access-control-c01
tags:
  - wiki
  - claim
---

### Claim: 有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写"有权限"
- **ID**：relationship-based-access-control-c01
- **关于**：[[relationship-based-access-control]]
- **来源**：[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]、[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]
- **首次出现**：2026-11-11
- **最近更新**：2026-11-29
- **置信度**：0.85
- **状态**：active
- **支持**：[[agent-sandbox-c14]] — 近重复：同一结论"有效权限是三份声明的交集"，RBAC 页为归口

> 模型：`resource_action` 上定义 requested: [app]、granted: [app]、published: [app:*]、perform: requested and granted and published。对象是"资源 UID + 确切动作"，动作是不透明字符串（git.read 不蕴含 git.write，无通配动作）。本机实测：只有申请 false、申请 + 批准 false、三条都在 true；另一应用只有批准无申请 false。主体和对象用 UID 不用名字——删了重建同名对象，旧元组还在会悄悄继承授权。对象 ID 不能含 `#`（它是"对象#关系"分隔符），否则 400。操作顺序：先批准再申请，否则新会话整体建不了（第 04 篇实测）。
