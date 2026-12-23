---
title: "Agent ID 两步换令牌在 AKS 上用联合凭据跑通、无 secret；agent identity 代表用户的 OBO 卡在同意（AADSTS65001）——技术链路无障碍，卡的是授权治理"
id: entra-agent-id-c12
tags:
  - wiki
  - claim
---

### Claim: Agent ID 两步换令牌在 AKS 上用联合凭据跑通、无 secret；agent identity 代表用户的 OBO 卡在同意（AADSTS65001）——技术链路无障碍，卡的是授权治理
- **ID**：entra-agent-id-c12
- **关于**：[[entra-agent-id]]
- **来源**：[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **最近核实**：2026-11-13
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]｜n=1；步骤：AKS 上 blueprint 用联合凭据换 T1、agent identity 再换资源令牌；代表用户的 OBO 报 AADSTS65001

> 用 Azure CLI 自带的 Graph 权限建 blueprint 与 blueprint principal（该租户已有 3 万多个 blueprint），给 blueprint 加信任 AKS 某 ServiceAccount 的联合凭据，再建一个 `ServiceIdentity` 类型的 agent identity。取令牌：blueprint 以 SA 联合令牌做 client credentials 并带 `fmi_path=<agent identity id>` 换交换令牌 T1（`sub` 是末尾为该 id 的 FMI 路径），agent identity 以 T1 作客户端断言换下游令牌，最终 `sub` / `azp` / `oid` 全是该 agent identity——与本页"完整 Token 流程三阶段"一致。agent 代表用户：用户令牌 audience 须为 blueprint（拿到，80 分钟），OBO 返回 `AADSTS65001` 未同意；下游预授权 agent identity 不行（只有服务主体、没有应用对象，写不进预授权列表），自建针对本人的委托授权被拒（guest 权限不足）。正规做法是管理员在 blueprint 上配可继承权限或对 agent identity 做管理员同意——这个审批要算进上线流程。代表用户一段未跑通，按文档推断，置信度保守。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7155792d
