---
title: "@rollout 包函数不包实例；prompt 必须抽成注入资源"
id: agent-lightning-c03
tags:
  - wiki
  - claim
---

### Claim: @rollout 包函数不包实例；prompt 必须抽成注入资源
- **ID**：agent-lightning-c03
- **关于**：[[agent-lightning]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06-25
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[Write Agents（latest）](https://microsoft.github.io/agent-lightning/latest/tutorials/write-agents)
  - 官方文档｜2026-11-22｜支持｜[Agent 参考](https://microsoft.github.io/agent-lightning/stable/reference/agent)
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列02：框架全景]]
- **复核**：2026-11-22 确认——依据：[Write Agents（latest）](https://microsoft.github.io/agent-lightning/latest/tutorials/write-agents) 与 [Agent 参考](https://microsoft.github.io/agent-lightning/stable/reference/agent)：@rollout 按签名判型并注入 `prompt_template` / `llm`，llm_rollout 与 prompt_rollout 签名均以 task 开头

> `@rollout` 靠 `inspect.signature` 自动判型，硬性签名：第一参必须叫 `task`，必须带 `llm` 或 `prompt_template` 之一。框架不关心函数体用 LangChain/OpenAI/AutoGen，只认「签名 + 返回值」——所谓"零代码改动"实质是"包一层符合签名的函数"。但接入 APO 有唯一强制改造：agent 若把 prompt 写死，必须重构成 baseline `PromptTemplate` + 注入，否则 APO 没有可优化对象。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 82f025c9
