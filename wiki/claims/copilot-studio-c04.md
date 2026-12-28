---
title: "agent 没有自己的数据库——它是环境 Dataverse 里 `bot` 表的一行，指令、topic、知识文件是 `botcomponent` 行；程序化修改要直接改这些行，模拟键入会把 YAML 写坏"
id: copilot-studio-c04
tags:
  - wiki
  - claim
---

### Claim: agent 没有自己的数据库——它是环境 Dataverse 里 `bot` 表的一行，指令、topic、知识文件是 `botcomponent` 行；程序化修改要直接改这些行，模拟键入会把 YAML 写坏
- **ID**：copilot-studio-c04
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列05：Agent的存储与标识]]、[[Copilot-Studio系列06：Standard-Agent的配置与发布]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Studio系列05：Agent的存储与标识]]｜步骤：查询环境 Dataverse 的 bot 与 botcomponent 表
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列06：Standard-Agent的配置与发布]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 官方文档｜2026-12-28｜支持｜[Copilot Studio 自定义分析指南](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/custom-analytics-strategy)｜Copilot (bot)：This table includes details of each agent in an environment；Copilot component (botcomponent)：lists the topics, entities, and dialogs associated with the agent
  - 官方文档｜2026-12-28｜支持｜[Agent 清单的数据来源](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-agent-inventory-data-source)｜Instructions 取自 Dataverse 表 botcomponent（Custom GPT）的 YAML data 列；Uses AI knowledge 取自 bot 表 configuration JSON 的 useModelKnowledge
- **复核**：2026-12-28 确认——依据：[Copilot Studio 自定义分析指南](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/custom-analytics-strategy)、[Agent 清单的数据来源](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-agent-inventory-data-source)

> 所以解决方案、发布者前缀、安全角色、导出导入都是现成的；创建时的 Solution 决定前缀，schema name 是唯一逻辑名、创建后不能改。模型、指令、Web Search 存在 `<schema>.gpt.default` 这一行的 `data` 列（YAML，显示名 GPT Chat Latest 存为 `modelNameHint: GPT56Chat`）；Allow ungrounded 存在 `bots.configuration` 的 `aISettings.useModelKnowledge`。两次实测：浏览器自动化往指令编辑器粘贴/键入，YAML 变成上百到上千个按字符编号的键（`0: k`、`1: i`…），模型字段变 `{}`；直接 PATCH `data` 修好。延伸做法：把指令、topic、开关放进独立仓库，经 Dataverse Web API 写入，门户只看不改（agent-as-code）。例外：Copilot Chat 声明式 agent 不在 `bot` 表里（见下）。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 425a0ebc
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 659617e2
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Copilot Studio 自定义分析…；新增证据 官方文档/支持、官方文档/支持｜状态 stale→active｜确认：官方指南列出 bot / botcomponent 两张表；Agent 清单数据来源写明指令在 botcomponent 的 YAML data 列、useModelKnowledge 在 bot.configuration，与正文一致｜校验 1216e858
