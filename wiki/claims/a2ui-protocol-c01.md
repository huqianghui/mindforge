---
title: "A2UI 传界面描述而非界面代码——UI 灵活性由 Catalog 决定，安全审查重点从生成代码转到组件白名单与操作授权"
id: a2ui-protocol-c01
tags:
  - wiki
  - claim
---

### Claim: A2UI 传界面描述而非界面代码——UI 灵活性由 Catalog 决定，安全审查重点从生成代码转到组件白名单与操作授权
- **ID**：a2ui-protocol-c01
- **关于**：[[a2ui-protocol]]
- **来源**：[[A2UI协议解析]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 规范｜2026-12-27｜支持｜[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)｜v1.0 为 Current（2026-12-15 更新）；函数是 Catalog 定义的抽象，“avoid sending raw executable code across the wire”，agent 只能调用 allowedCallers 允许的函数
  - 官方文档｜2026-12-27｜支持｜[Actions, Events and Functions](https://a2ui.org/concepts/actions-and-functions/)｜函数可在 renderer 本地执行，或经 callAgentFunction 在 agent 侧执行；v0.9.1 的 functionCall 只在 renderer 本地执行
- **复核**：2026-12-27 修订（细节）——依据：[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)、[Actions, Events and Functions](https://a2ui.org/concepts/actions-and-functions/)；按 v1.0 改函数的执行位置说明，判断不变

> 三种做法对比：传统前端灵活性取决于预先实现的页面；LLM 生成 HTML/JS 灵活但往往需要执行任意代码、需额外沙箱；A2UI 协议禁止执行任意代码，同一份描述交给各端 Renderer。Action 是"声明一个操作名 + 上下文"，组件也只能调用 Catalog 里预先登记的函数（v1.0 起函数可以在客户端执行，也可以经 `callAgentFunction` 交给 agent 执行，但都必须在 Catalog 中定义），Agent 无法注入新脚本。价值在"换成按团队聚合""改成折线图"这类**动态组合 UI** 的场景；永远只有一个固定 Dashboard 的应用，直接写组件最简单。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 997066b7
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 修订（细节）——依据：[A2UI Protocol v1…；新增证据 规范/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订（细节）：按官方规范与文档复核（2026-12-27）｜校验 253563f6
