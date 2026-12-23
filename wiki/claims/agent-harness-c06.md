---
title: "Copilot Studio 把 harness 与 runtime 打包出售——选 harness 即选 runtime，依赖管理被扩展点取代"
id: agent-harness-c06
tags:
  - wiki
  - claim
---

### Claim: Copilot Studio 把 harness 与 runtime 打包出售——选 harness 即选 runtime，依赖管理被扩展点取代
- **ID**：agent-harness-c06
- **关于**：[[agent-harness]]、[[copilot-studio]]
- **关于关系**：[[copilot-studio]] `uses` [[agent-harness]]
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-10｜支持｜[[2026-08-10-周一]]
  - 官方文档｜2026-08-10｜支持｜[Harnesses overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)
  - 第三方文章｜2026-11-07｜支持｜[microsoft.com/en-us/copilot/blog/copilot-studio/ne](https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-github-copilot-harness-agent-skills-and-richer-context)
- **复核**：2026-11-07 修订——依据：Microsoft Learn Harnesses in Copilot Studio https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview ；GA 公告 https://www.microsoft.com/en-us/copilot/blog/copilot-studio/new-and-improved-github-copilot-harness-agent-skills-and-richer-context

> **修订说明（2026-11-24 修订）**：官方现行组成是 Microsoft Copilot harness、Customer Conversation harness、standard harness，经典编排与生成式编排已归入 standard；概览页另一处写作 GitHub Copilot harness，官方口径尚未统一（依据 [Harnesses overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)）。下面原记录里的三 harness 名单（Copilot Chat / Standard / GitHub Copilot）已过时，"Copilot Chat harness 对应无代码执行"等细节应对照最新文档
>
> 2026-11-07 的修订说明：三 harness 名单仍属实（Copilot Chat / Standard / GitHub Copilot，后者 2026-08-03 GA），但官方文档现称"四种 harness"（另有 Customer Conversation harness）；正文应补第四种
>
> 以下为原记录：
> 微软官方文档（Choose a harness）直接定义 "The harness **is a runtime**"——Copilot Studio 作为全托管 SaaS 把两层打包：创建 agent 时选定 harness 即确定 runtime，无第二决策点，且**创建后不可跨 harness 迁移**。三 harness（GA 名单，2026-08-03）对应的 runtime 实体：Copilot Chat harness=M365 Copilot Chat 同款运行时（无代码执行）；Standard harness=经典 topic/flow 引擎（无代码执行）；GitHub Copilot harness=GitHub Copilot SDK/CLI 运行时（与 Copilot coding agent、Cowork 同源），跑在 Copilot Studio 治理的 secure sandbox，内置 planning/shell/文件操作/URL 抓取/MCP，原生创建编辑 Office/PDF 文件，Copilot Credits 按 usage 计费（含 runtime 用量）。关键推论：托管 runtime 下**你不装依赖**——扩展能力的方式不是 pip/npm 而是 harness 扩展点（MCP、connector、skill）。对照证据：同一 GitHub Copilot 引擎在 GitHub Actions 形态（coding agent）反而允许 `copilot-setup-steps.yml` 自定义环境——同一 harness 挂不同 runtime，环境控制权完全不同，是 OpenForge 三元结构中 Environment 层的活例子。确认托管 sandbox 细节（OS/预装解释器/出站网络）最快路径是建测试 agent 让它自述环境（实测探针），文档往往滞后。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、第三方文章/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 827d203b
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 a1f0253e
