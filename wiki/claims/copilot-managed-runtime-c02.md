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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-26｜支持｜[[Copilot-Managed-Runtime系列02：实战部署与权限解析]]｜步骤：ms app init 到 deploy 全流程，单一 Entra 账号，新应用默认仅作者可见
  - 官方文档｜2026-12-28｜支持｜[Share a Copilot Managed Runtime app](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/share-app)｜原句：A Copilot Managed Runtime app is private to its owners until you share it；可直接分享给人或组，或用 People in your organization 链接，都可撤销
  - 官方文档｜2026-12-28｜支持｜[What's in place on day 0 for Copilot Managed Runtime governance](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/guidance/admin-playbook/day-zero)｜Apps are private to their owner until shared；B2B 访客默认关闭；默认值都可由管理员调整
- **复核**：2026-12-28 确认——依据：[Share a Copilot Managed Runtime app](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/share-app)、[What's in place on day 0 for Copilot Managed Runtime governance](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/guidance/admin-playbook/day-zero)

> CLI → 平台 API（建应用记录、build、deploy、share）、git → 平台托管仓库、最终用户 → 应用；前两条决定能否发布，第三条决定谁能打开，都只用同一个 Entra 工作账号。治理靠事前策略（CA / DLP / 分享限制 / 可选部署审批）+ 事后可见。静态站点要改四处：Vite `base` 回根路径、hash 路由、内容同步成平台能接受的文件、站内链接改写成应用内路由。踩坑：Git Credential Manager 接管全局凭据、平台构建拒绝符号链接、`ms app deploy` 轮询超时不等于构建失败（先 `build-status`）。Preview：官方概览页已不标 preview，但本租户的应用运行地址仍是 `play.preview.managedapps.cloud.microsoft`，`ms` CLI 也标"(preview)"，是否已 GA 未找到公告（2026-12-28 复核）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d8ffd6e7
- 2026-12-26 22:31｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 799efa0f
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Share a Copilot Mana…；新增证据 官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜确认：默认私有、分享可撤销、默认值可由管理员在环境组里改，由官方文档确认；概览页已不标 preview，去掉"Preview，置信度打折"｜校验 b4a78229
- 2026-12-28 14:30｜/revalidate｜引文改写｜不变｜确认：更正同日删去 Preview 的改动——本租户运行地址与 CLI 仍是 preview，GA 状态未确认｜校验 e3959d85
