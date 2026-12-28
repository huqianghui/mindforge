---
title: "Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档——席位价留在辅助档，Cowork 起按 Copilot Credits 计任务四项输入，但按量 ≠ 按结果；新版 Copilot 统一入口是\"借 C 端 agent 形态提升企业渗透\""
id: azure-copilot-ecosystem-c09
tags:
  - wiki
  - claim
---

### Claim: Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档——席位价留在辅助档，Cowork 起按 Copilot Credits 计任务四项输入，但按量 ≠ 按结果；新版 Copilot 统一入口是"借 C 端 agent 形态提升企业渗透"
- **ID**：azure-copilot-ecosystem-c09
- **关于**：[[microsoft-ai-ecosystem]]、[[azure-copilot-ecosystem]]、[[cost-per-task]]
- **关于关系**：[[cost-per-task]] `grounds` [[azure-copilot-ecosystem]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]
- **首次出现**：2026-09-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 第三方文章｜2026-09-26｜支持｜[Microsoft launches Copilot Cowork with usage-based pricing](https://www.computerworld.com/article/4186190/microsoft-launches-copilot-cowork-with-usage-based-pricing.html)｜只支撑定价分档
  - 官方文档｜2026-12-28｜支持｜[Copilot Cowork is now generally available](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/16/copilot-cowork-is-now-generally-available)｜USL 席位为固定月费；Cowork 按 Copilot Credits 计，每任务由模型、上下文检索、工具调用、运行时长四项决定，观察到轻中重三类任务
  - 官方文档｜2026-12-28｜支持｜[Microsoft Copilot overview](https://learn.microsoft.com/sr-latn-rs/copilot/overview)｜许可对比表把 Cowork、Code、Autopilot 列入"按量计费能力"
  - 官方文档｜2026-12-28｜支持｜[GitHub Copilot is moving to usage-based billing](https://github.blog/2026-04-27-github-copilot-is-moving-to-usage-based-billing)｜2026-06-01 起 GitHub AI Credits 取代 premium request，按 token 计量
  - 官方文档｜2026-12-28｜支持｜[Copilot Credits Guide, December 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf)｜Copilot Credits 是跨 Cowork、Copilot Studio、Work IQ API 的通用计量单位，按量 $0.01 / credit
- **复核**：2026-12-28 修订——依据：[Copilot Cowork is now generally available](https://www.microsoft.com/en-us/microsoft-365/blog/2026/06/16/copilot-cowork-is-now-generally-available)、[Microsoft Copilot overview](https://learn.microsoft.com/sr-latn-rs/copilot/overview)、[GitHub Copilot is moving to usage-based billing](https://github.blog/2026-04-27-github-copilot-is-moving-to-usage-based-billing)

> 2026-06-16 Copilot Cowork GA 转按量：M365 Copilot 席位 $30/用户/月不变覆盖 Chat 与应用内辅助；Cowork 任务执行在席位之上按 Copilot Credit 计量，每任务 credit 由模型使用/上下文检索/工具调用/运行时长四项决定，轻中重三档参考区间，管理员可设支出策略；GitHub Copilot 同年按量（2026-06-01 起以 GitHub AI Credits 按 token 用量计量，代码补全不计；理由：有用户一周跑几百个任务，固定席位价无法承受 agent 反复调用）；第三档 Autopilot 与 Code 一同按量（Microsoft Learn 的 Copilot 许可对比表把 Cowork、Code、Autopilot 都列在按量计费一栏）。两层意义：供给方定价确认了阶段分界（人是否逐条在环）；Credits 计量的是任务消耗的算力，失败与重试同样计费——客户从 Cowork 起为"尝试"付钱而非为"完成"付钱，成功任务数要使用方自己补，使用方 FinOps 由此从可选变必需（[[cost-per-task]]）。分发策略：新版 Copilot 应用把 Chat/Cowork/Search/Library/Agents 收进一个入口，形态上是消费级 agent 产品（聊天起手、单一入口、习惯养成），用 Office 企业用户基础先在 Copilot 层建习惯再向 Autopilot 延伸——C 端天然落左栏（RLHF 舒适区），B 端价值在右栏，所以这条策略解决采用不解决价值证明，ROI 责任推到 Cowork/Autopilot 档。三类使用洞见（GitHub Copilot / Copilot Studio / AI Foundry）都只给公式第一项，Cowork Credits 是唯一原生 task 粒度数据源。背景数字"Office 商业账户 4.5 亿 / Copilot 付费渗透 <7%"为二手数据未核实。（Computerworld 报道核订）

> 2026-12-23 合并重复 Claim：cost-per-task-c05 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:11｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、第三方文章/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a0c8b36c
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 azure-copilot-ecosystem→azure-copilot-ecosystem、cost-per-…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 f7506d57
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→cost-per-task `grounds` azure-copilot-e…｜不变｜补「关于关系」：这条 Claim 说明了 cost-per-task grounds azure-copilot-ecosystem｜校验 8660e68c
- 2026-12-23 19:16｜人工（用户裁决，Claude Code 执行）｜关于 azure-copilot-ecosystem、cost-per-task→microsoft-ai-ecosystem、azure-copilot-ec…｜不变｜主节点改为 microsoft-ai-ecosystem：这条讲的是整个微软 AI 生态，azure-copilot-ecosystem 收回只讲 Azure 自带的一层（用户裁决）｜校验 9c31106d
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-09-28→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Copilot Cowork is no…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Cowork 2026-06-16 GA 转按量、四项输入、轻中重三档、Copilot Credit 计量、GitHub Copilot 2026-06-01 起按 AI Credits 按量，均在官方来源核到；Autopilot 与 Code 按量也在 Learn 许可对比页核到，可去掉"待核实"。"$30 席位价""参考区间数值""管理员支出策略""一周跑几百个任务的理由""4.5 亿 / <7%""新版 Copilot 统一入口"本轮未在官方页面核到。｜校验 9a86be3b
