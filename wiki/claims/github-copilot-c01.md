---
title: "GitHub Copilot 已是四层系统而非编辑器插件——入口、harness、执行位置、治理；竞争上 Codex / Claude Code 强在 agent 本身，Copilot 强在 agent 之外的代码平台"
id: github-copilot-c01
tags:
  - wiki
  - claim
---

### Claim: GitHub Copilot 已是四层系统而非编辑器插件——入口、harness、执行位置、治理；竞争上 Codex / Claude Code 强在 agent 本身，Copilot 强在 agent 之外的代码平台
- **ID**：github-copilot-c01
- **关于**：[[github-copilot]]、[[agent-harness]]
- **关于关系**：[[github-copilot]] `uses` [[agent-harness]]
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-07
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]

> 五个入口（Copilot app、CLI、IDE、github.com / Mobile、Slack / Teams）共享同一份 session 列表；VS Code、CLI、app 统一到同一个 Copilot harness；工具在本地沙箱、远程 Agent Host、GitHub 云沙箱（默认，托管隔离 micro-VM，关闭存快照）或 Actions 里执行；产出回到 PR，被 GHE 策略、模型策略 API、MDM 与 usage metrics 管住。二次开发三层：定制（skills / custom agents / MCP / plugin）→ 用 SDK 嵌进自己的程序（服务器到服务器认证让后台服务可用）→ 用托管 harness 做业务 agent（GitHub Copilot SDK 改名 Microsoft Copilot SDK，harness 以 `microsoft_copilot_preview` 进入 Foundry）。竞争：Codex 与 Claude Code 是模型厂商自做 harness、共调出行业参照；Copilot 的 agent 本来就在 PR 里，身份、设备、审计不用另起；Cursor 强在编辑器体验。选型先问代码托管在哪、身份与设备管理用什么——是 GitHub + Entra / Intune 则 Copilot 基本是默认。短板：变化太快、执行位置多致排查多一层、预览功能多（产品 GA 不等于功能 GA）、GHES 不可用。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 359b9369
