---
title: "平台把\"发布\"和\"扩散\"分开管——新应用默认私有、无需管理员审批是设计；三条认证链路各管一段，凭据都不进仓库"
id: copilot-managed-runtime-c02
tags:
  - wiki
  - claim
---

### Claim: 平台把"发布"和"扩散"分开管——新应用默认私有、无需管理员审批是设计；三条认证链路各管一段，凭据都不进仓库
- **ID**：copilot-managed-runtime-c02
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列02：实战部署与权限解析]]
- **首次出现**：2026-10-26
- **最近更新**：2026-10-29
- **最近核实**：2026-10-26
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列02：实战部署与权限解析]]｜步骤：ms app init 到 deploy 全流程，单一 Entra 账号，新应用默认仅作者可见

> CLI → 平台 API（建应用记录、build、deploy、share）、git → 平台托管仓库、最终用户 → 应用；前两条决定能否发布，第三条决定谁能打开，都只用同一个 Entra 工作账号。治理靠事前策略（CA / DLP / 分享限制 / 可选部署审批）+ 事后可见。静态站点要改四处：Vite `base` 回根路径、hash 路由、内容同步成平台能接受的文件、站内链接改写成应用内路由。踩坑：Git Credential Manager 接管全局凭据、平台构建拒绝符号链接、`ms app deploy` 轮询超时不等于构建失败（先 `build-status`）。Preview，置信度打折。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d8ffd6e7
- 2026-12-26 22:31｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 799efa0f
