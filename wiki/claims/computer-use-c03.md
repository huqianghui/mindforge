---
title: "action loop 是 agent loop 在 GUI 操作域的实例化——协议层/翻译层/执行层分离，官方只给协议不给执行器"
id: computer-use-c03
tags:
  - wiki
  - claim
---

### Claim: action loop 是 agent loop 在 GUI 操作域的实例化——协议层/翻译层/执行层分离，官方只给协议不给执行器
- **ID**：computer-use-c03
- **关于**：[[computer-use]]、[[agent-loop-architecture]]
- **关于关系**：[[computer-use]] `extends` [[agent-loop-architecture]]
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
- **复核**：2026-11-07 修订——依据：OpenAI computer use 现返回 computer_call，其 actions 为有序数组（一次可含多个动作），需逐个交 Playwright 执行后回传一张截图：https://docs.browserless.io/ai-integrations/computer-use/openai-computer-use （第三方文档；官方页未提取）

> **修订说明（2026-11-07 修订）**：正文中『action JSON {type:click,x,y}』改为『computer_call 内的有序 actions 数组』；handler 为翻译层、Playwright/xdotool 为执行环境的分层结论不变
>
> 以下为原记录：
> 循环骨架与 agent loop 同构（观察 → 模型判断 → 执行 → 回灌新状态），区别仅在实例化域：观察对象从工具返回值变成屏幕/页面状态（截图、DOM、AX 树），动作从 API 调用变成 UI 事件（click/type/scroll 坐标或元素引用）。分层上，模型返回的 action JSON 只是协议（`{type:"click",x,y}` 不会自己执行）；**action handler 是自己要写的翻译层**（官方仅给示例）；执行层可选 Playwright（浏览器页面）或 xdotool/系统事件（整个桌面）。"Docker 支持这些 action"是误读——支持 action 的是 handler，Docker/Playwright 只是执行环境。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 729dc290
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 4173a620
