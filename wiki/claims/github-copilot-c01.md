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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-12-28｜支持｜[About cloud sandboxes for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)｜云沙箱与 Actions 两种托管执行位置，云沙箱默认；停止时存快照；本机会话不用云沙箱
  - 官方文档｜2026-12-28｜支持｜[GitHub Copilot app](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/copilot-surfaces/github-copilot-app)｜Copilot app 面向所有 Copilot 计划，可本地沙箱或云沙箱
  - 官方文档｜2026-12-28｜限定｜[About GitHub Copilot on GitHub Enterprise Server 3.22](https://docs.github.com/en/enterprise-server@3.22/copilot/copilot-on-ghes/about-copilot-on-ghes)｜GHES 本身不集成 Copilot，许可与策略在 GitHub.com / GHE.com 配置；Copilot CLI 断网模式自 GHES 3.22.3 GA
  - 官方文档｜2026-12-28｜限定｜[GitHub Copilot weekly releases — November 9](https://github.blog/changelog/2026-11-16-github-copilot-weekly-releases-november-9)｜Copilot app 可用 GHES 仓库、议题与 PR（GA），云会话不支持 GHES
  - 官方文档｜2026-12-28｜支持｜[GitHub Copilot SDK is becoming Microsoft Copilot SDK](https://github.blog/changelog/2026-10-28-github-copilot-sdk-is-becoming-microsoft-copilot-sdk)｜SDK 改名为 Microsoft Copilot SDK，是 Microsoft Copilot harness 的编程接口；v2.0.0 起包名与命名空间已改
- **复核**：2026-12-28 修订——依据：[About cloud sandboxes for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes)、[GitHub Copilot app](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/copilot-surfaces/github-copilot-app)、[About GitHub Copilot on GitHub Enterprise Server 3.22](https://docs.github.com/en/enterprise-server@3.22/copilot/copilot-on-ghes/about-copilot-on-ghes)

> 五个入口（Copilot app、CLI、IDE、github.com / Mobile、Slack / Teams）共享同一份 session 列表；VS Code、CLI、app 统一到同一个 Copilot harness；工具在本地沙箱、远程 Agent Host、GitHub 云沙箱（默认，托管隔离 micro-VM，关闭存快照）或 Actions 里执行；产出回到 PR，被 GHE 策略、模型策略 API、MDM 与 usage metrics 管住。二次开发三层：定制（skills / custom agents / MCP / plugin）→ 用 SDK 嵌进自己的程序（服务器到服务器认证让后台服务可用）→ 用托管 harness 做业务 agent（GitHub Copilot SDK 改名 Microsoft Copilot SDK，harness 以 `microsoft_copilot_preview` 进入 Foundry）。竞争：Codex 与 Claude Code 是模型厂商自做 harness、共调出行业参照；Copilot 的 agent 本来就在 PR 里，身份、设备、审计不用另起；Cursor 强在编辑器体验。选型先问代码托管在哪、身份与设备管理用什么——是 GitHub + Entra / Intune 则 Copilot 基本是默认。短板：变化太快、执行位置多致排查多一层、预览功能多（产品 GA 不等于功能 GA）、GHES 上没有完整的云端体验（许可与策略仍在 GitHub.com 或 GHE.com 上配置，云会话不支持 GHES；Copilot CLI 自 GHES 3.22.3 起可在断网环境使用，Copilot app 可登录 GHES 访问仓库）。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 359b9369
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-11-07→2026-12-28；复核 （无）→2026-12-28 修订——依据：[About cloud sandboxe…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定、官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：入口、云沙箱默认与快照、Actions 作为另一执行位置、SDK 改名、harness 进 Foundry 都核到；但"短板：GHES 不可用"已过时——Copilot CLI 在 GHES 3.22.3 起可在断网环境使用并达 GA，Copilot app 可登录 GHES 访问仓库（云会话仍不支持 GHES）。｜校验 a8138d26
