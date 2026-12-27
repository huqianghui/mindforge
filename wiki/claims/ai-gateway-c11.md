---
title: "\"网关\"有两种定义——消费入口与网络边界：AI Gateway 只管改调了它端点的模型和工具流量，Agent Grid 在沙箱外截获已登记成员的全部流量，agent 调 agent 和直连外网也在里面"
id: ai-gateway-c11
tags:
  - wiki
  - claim
---

### Claim: "网关"有两种定义——消费入口与网络边界：AI Gateway 只管改调了它端点的模型和工具流量，Agent Grid 在沙箱外截获已登记成员的全部流量，agent 调 agent 和直连外网也在里面
- **ID**：ai-gateway-c11
- **关于**：[[ai-gateway]]
- **来源**：[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]、[[Agent基础设施系列08：Agent-Grid的网络层管控]]
- **首次出现**：2026-11-26
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列08：Agent-Grid的网络层管控]]
  - 官方文档｜2026-12-27｜支持｜[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)｜在沙箱外截获已登记成员的流量，agent 无法绕开；未登记的工作负载不受影响
  - 官方文档｜2026-12-27｜旁证｜[Azure AI Gateway is now generally available](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644)｜AI Gateway 管的是应用按别名调它的模型与工具调用
- **复核**：2026-12-27 确认——依据：[What is Azure Agent Grid?](https://learn.microsoft.com/en-us/azure/agent-grid/overview)

> 网关又可按管到哪层分 LLM、AI、Agent 三档；A2A 放不放进网关，取决于把网关当成消费入口还是网络边界。提示词注入最危险的后果恰恰是让 agent 连它不该连的地方，绕开消费入口的流量只有网络边界能管。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e6f5241f
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-29→2026-12-27；复核 （无）→2026-12-27 确认——依据：[What is Azure Agent …；新增证据 官方文档/支持、官方文档/旁证｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 c7644f51
