---
title: "GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么"
id: microsoft-ai-pillars-selection-c06
tags:
  - wiki
  - claim
---

### Claim: GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么
- **ID**：microsoft-ai-pillars-selection-c06
- **关于**：[[microsoft-ai-pillars-selection]]、[[github-copilot]]
- **关于关系**：[[microsoft-ai-pillars-selection]] `uses` [[github-copilot]]
- **来源**：[[github-copilot]]、[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[github-copilot]]
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-12-28｜限定｜[About GitHub Copilot on GitHub Enterprise Server 3.22](https://docs.github.com/en/enterprise-server@3.22/copilot/copilot-on-ghes/about-copilot-on-ghes)｜代码在 GHES 时，Copilot 许可与策略仍须在 GitHub.com 或 GHE.com 配置
  - 官方文档｜2026-12-28｜支持｜[The GitHub Copilot harness is now the Microsoft Copilot harness](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/the-github-copilot-harness-in-copilot-studio-is-now-the-microsoft-copilot-harness)｜Copilot Studio 的 harness 与 GitHub Copilot 同源，改名后跨微软产品共享
  - 官方文档｜2026-12-28｜支持｜[Use the Microsoft Copilot harness with prompt agents](https://learn.microsoft.com/en-za/azure/foundry/agents/how-to/use-tools-skills-copilot-harness?pivots=portal)｜Foundry 以 microsoft_copilot_preview 托管同一套 harness
- **复核**：2026-12-28 修订——依据：[About GitHub Copilot on GitHub Enterprise Server 3.22](https://docs.github.com/en/enterprise-server@3.22/copilot/copilot-on-ghes/about-copilot-on-ghes)、[The GitHub Copilot harness is now the Microsoft Copilot harness](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/the-github-copilot-harness-in-copilot-studio-is-now-the-microsoft-copilot-harness)、[Use the Microsoft Copilot harness with prompt agents](https://learn.microsoft.com/en-za/azure/foundry/agents/how-to/use-tools-skills-copilot-harness?pivots=portal)

> 代码在 GitHub、身份与设备用 Entra / Intune 时，Copilot 基本是开发者侧的默认选项：agent 本来就在 PR 里，身份、设备、审计不用另起。它和另外两个支柱通过同一套 Copilot harness 相连——Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry 的 `microsoft_copilot_preview` 托管 harness 都是同一套，所以"用 GitHub Copilot 的 harness 做业务 agent"的现实路径是 Foundry 托管 harness，而不是让业务用户用 GitHub Copilot。代码托管在 GHES 时要多问一句：许可与策略仍在 GitHub.com 或 GHE.com 上配置，云会话不支持 GHES，Copilot CLI 自 GHES 3.22.3 起可在断网环境使用。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6823de72
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 修订——依据：[About GitHub Copilot…；新增证据 官方文档/限定、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Copilot 作为开发者侧产品、与 Microsoft Copilot harness 同源、业务 agent 现实路径是 Foundry 托管 harness，都与官方一致；但"代码托管在哪"这一问需补上 GHES 的限定：许可与策略仍在 GitHub.com / GHE.com 上，GHES 只有部分能力。｜校验 814cfdfd
