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
- **置信度**：0.75
- **状态**：active

> 系统强制：检测到 token / key / 凭据的记忆直接拒绝；含已知模型控制 token 的记忆也拒绝，防 prompt injection 把恶意指令写进记忆长期驻留。模型自觉：敏感个人信息、机密、只对当前任务有效的临时指令是"被指示不要存"，没有系统保证。同理，使用时的 citations 核对也是模型判断而非系统保证——存下来的事实不能当作一定会被遵守的规则。设计记忆系统时要分清哪些是硬约束、哪些是软约束。
