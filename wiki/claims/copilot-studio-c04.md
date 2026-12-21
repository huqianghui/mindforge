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
- **最近更新**：2026-10-29
- **置信度**：0.8
- **状态**：active

> 所以解决方案、发布者前缀、安全角色、导出导入都是现成的；创建时的 Solution 决定前缀，schema name 是唯一逻辑名、创建后不能改。模型、指令、Web Search 存在 `<schema>.gpt.default` 这一行的 `data` 列（YAML，显示名 GPT Chat Latest 存为 `modelNameHint: GPT56Chat`）；Allow ungrounded 存在 `bots.configuration` 的 `aISettings.useModelKnowledge`。两次实测：浏览器自动化往指令编辑器粘贴/键入，YAML 变成上百到上千个按字符编号的键（`0: k`、`1: i`…），模型字段变 `{}`；直接 PATCH `data` 修好。延伸做法：把指令、topic、开关放进独立仓库，经 Dataverse Web API 写入，门户只看不改（agent-as-code）。例外：Copilot Chat 声明式 agent 不在 `bot` 表里（见下）。
