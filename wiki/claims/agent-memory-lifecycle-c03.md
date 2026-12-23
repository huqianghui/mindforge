---
title: "写入过滤分两层——系统强制拦截凭据与模型控制 token，其余敏感内容只靠模型自觉"
id: agent-memory-lifecycle-c03
tags:
  - wiki
  - claim
---

### Claim: 写入过滤分两层——系统强制拦截凭据与模型控制 token，其余敏感内容只靠模型自觉
- **ID**：agent-memory-lifecycle-c03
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

> 系统强制：检测到 token / key / 凭据的记忆直接拒绝；含已知模型控制 token 的记忆也拒绝，防 prompt injection 把恶意指令写进记忆长期驻留。模型自觉：敏感个人信息、机密、只对当前任务有效的临时指令是"被指示不要存"，没有系统保证。同理，使用时的 citations 核对也是模型判断而非系统保证——存下来的事实不能当作一定会被遵守的规则。设计记忆系统时要分清哪些是硬约束、哪些是软约束。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 97c01cb0
