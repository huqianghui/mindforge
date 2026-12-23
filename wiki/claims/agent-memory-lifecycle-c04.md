---
title: "子 agent 只读记忆是记忆库的单写者约束——写与投票收归协调者，防局部视角污染"
id: agent-memory-lifecycle-c04
tags:
  - wiki
  - claim
---

### Claim: 子 agent 只读记忆是记忆库的单写者约束——写与投票收归协调者，防局部视角污染
- **ID**：agent-memory-lifecycle-c04
- **关于**：[[agent-memory-lifecycle]]
- **来源**：[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **最近核实**：2026-11-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
  - 官方文档｜2026-11-03｜支持｜[About GitHub Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)

> Copilot CLI 里只有 root agent 能调 `store_memory` 与 `vote_memory`，子 agent 只有 `read_memories`。多 agent 并行时若每个子 agent 都能写、能投票，记忆库会被局部视角污染。与 Single-Writer 原则同构（本知识库对 `wiki/` 坚持单写者）。入口间的写权限也不对称：app 与 CLI 交互会话写入前可能请求批准；cloud agent 与 code review（含从 Slack / Teams 发起的云会话）写入不请求批准；CLI 程序化模式需 `--enable-memory`；SDK 能开启 Memory 但没有列出、编辑、删除记忆的 API。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f4829d56
