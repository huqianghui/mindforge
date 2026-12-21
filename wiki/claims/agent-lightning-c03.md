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
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Write Agents（latest）](https://microsoft.github.io/agent-lightning/latest/tutorials/write-agents) 与 [Agent 参考](https://microsoft.github.io/agent-lightning/stable/reference/agent)：@rollout 按签名判型并注入 `prompt_template` / `llm`，llm_rollout 与 prompt_rollout 签名均以 task 开头

> `@rollout` 靠 `inspect.signature` 自动判型，硬性签名：第一参必须叫 `task`，必须带 `llm` 或 `prompt_template` 之一。框架不关心函数体用 LangChain/OpenAI/AutoGen，只认「签名 + 返回值」——所谓"零代码改动"实质是"包一层符合签名的函数"。但接入 APO 有唯一强制改造：agent 若把 prompt 写死，必须重构成 baseline `PromptTemplate` + 注入，否则 APO 没有可优化对象。
