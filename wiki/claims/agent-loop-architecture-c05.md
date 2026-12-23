---
title: "action loop 是 agent loop 在 GUI 操作域的实例化——观察对象换成屏幕状态、动作换成 UI 事件"
id: agent-loop-architecture-c05
tags:
  - wiki
  - claim
---

### Claim: action loop 是 agent loop 在 GUI 操作域的实例化——观察对象换成屏幕状态、动作换成 UI 事件
- **ID**：agent-loop-architecture-c05
- **关于**：[[agent-loop-architecture]]
- **来源**：[[Computer-Use与Browser-Use系列03：自己实现]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列03：自己实现]]
  - 官方文档｜2026-11-07｜支持｜[docs.browserless.io/ai-integrations/computer-use/o](https://docs.browserless.io/ai-integrations/computer-use/openai-computer-use)
- **复核**：2026-11-07 确认——依据：Browserless 文档（https://docs.browserless.io/ai-integrations/computer-use/openai-computer-use）描述同一循环：发任务→执行 actions→回传截图→循环至无 computer_call；Playwright 作 handler 背后的执行环境。第三方文档，OpenAI 官方页本轮未提取

> Computer Use 的 action loop（截图 → 模型返回 action JSON → handler 执行 → 截取新状态回传）与 agent loop 的 while 循环同构：都是"模型判断 + 执行 + 结果回灌"。区别仅在实例化域——观察从工具返回值变成截图/DOM/Accessibility Tree，动作从 API 调用变成 click/type/scroll。关键分层认知：模型返回的 action 只是协议（不会自己执行），**action handler 是使用者要写的翻译层**，Playwright/xdotool 只是 handler 背后的执行环境。"One loop & Bash is all you need" 在 GUI 域的对应物是 "One loop & screenshot+click is all you need"——loop 骨架不变，工具面变了。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3a495820
