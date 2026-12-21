---
title: "有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器投影成关系后算出；操作顺序必须先批准再申请"
id: agent-sandbox-c14
tags:
  - wiki
  - claim
---

### Claim: 有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器投影成关系后算出；操作顺序必须先批准再申请
- **ID**：agent-sandbox-c14
- **关于**：[[agent-sandbox]]、[[relationship-based-access-control]]
- **关于关系**：[[agent-sandbox]] `constrains` [[relationship-based-access-control]]；[[relationship-based-access-control]] `constrains` [[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]、[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **首次出现**：2026-11-09
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active

> 三份声明由不同的人写，各自投影成 OpenFGA 里一条关系，没有人直接写"有权限"。资源动作对象是"资源 UID + 确切动作"，动作是不透明字符串（`git.read` 不蕴含 `git.write`、无通配符）；主体与对象用 Kubernetes UID 而非名字，删了重建同名对象不继承授权。意外结果：应用申请了一个未批准的动作时，运行中的会话照常、只拒那一个动作，但**新会话整个建不了**，接口只返回笼统 503，要看应用状态才知道缺批准（"整份申请一起算"是从现象推断）；owner 补批准后运行中会话 5 秒内可用。所以加新权限先让 owner 批准，再在应用里加申请。`permission-intersection` 暂不单独建页（HOLD）。 已归口 [[relationship-based-access-control]]，模型、缓存与撤销、条件、版本的实测见该页。
