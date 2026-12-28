---
title: "一个连接池、三种用法——app、agent、workflow 共用连接与 DLP，区别在用谁的身份调；企业租户多数 Connector 被阻止，选型先查允许列表"
id: copilot-studio-c03
tags:
  - wiki
  - claim
---

### Claim: 一个连接池、三种用法——app、agent、workflow 共用连接与 DLP，区别在用谁的身份调；企业租户多数 Connector 被阻止，选型先查允许列表
- **ID**：copilot-studio-c03
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列02：Connector与连接]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列02：Connector与连接]]
  - 官方文档｜2026-12-28｜支持｜[Add Power Platform connectors as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-real-time-connectors)｜the same connection is used with Copilot Studio … through the same data policies
  - 官方文档｜2026-12-28｜支持｜[Use connectors in Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors)｜By default, connectors ask users (users of your agent) to enter their credentials；可改 Maker-provided credentials；[Control maker-provided credentials](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-no-maker-authentication)：管理员可在 Power Platform 管理中心禁用创建者凭据、强制用户凭据
  - 官方文档｜2026-12-28｜支持｜[Authenticate and govern agent integrations（培训模块）](https://learn.microsoft.com/en-us/training/modules/design-enterprise-integration-strategies-agents-copilot-studio/4-authenticate-govern-integrations)｜DLP enforcement in Copilot Studio operates in real time … a connector available in one environment may not be available in another
- **复核**：2026-12-28 确认——依据：[Add Power Platform connectors as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-real-time-connectors)、[Use connectors in Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors)、[Authenticate and govern agent integrations（培训模块）](https://learn.microsoft.com/en-us/training/modules/design-enterprise-integration-strategies-agents-copilot-studio/4-authenticate-govern-integrations)

> Connector 是 Power Platform 给 API 套的标准外壳，连接是某人对它的一次登录、保存凭据。实测 agent 用的连接就在 Power Platform 的连接池里。企业租户里多数 Connector 被阻止，同一个 Connector 换个环境也可能被拦；自定义 Connector 是接自有后端的正规途径，但常被 DLP 拦下。API key 类共享连接在 managed app 里须声明 `allowedActions` 白名单。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0d06145c
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Add Power Platform c…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：连接与数据策略共用、身份可选用户本人或创建者、管理员可强制只用用户凭据，均有官方原句；去掉"约九成"这个单租户比例｜校验 22889a50
