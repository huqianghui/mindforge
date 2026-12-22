---
title: "无人值守的外循环要三个互相独立的部件——触发器 ≠ 记忆 ≠ trace"
id: loop-engineering-c10
tags:
  - wiki
  - claim
---

### Claim: 无人值守的外循环要三个互相独立的部件——触发器 ≠ 记忆 ≠ trace
- **ID**：loop-engineering-c10
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列02：知识库外循环实践]]
- **首次出现**：2026-06-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：自建实践：.claude/loops/LOOP_STATE.md 与 .claude/loops/loop-run-log.md 实际存在（触发器/记忆/trace 三件分离）；来源文章 Notes/AI/Loop-Engineering/Loop-Engineering系列02：知识库外循环实践.md 自 06-16 后仅 10-14 批量改名提交，无反向修订

> 触发器（cron 只是闹钟，真正的循环体是每次那一发 `claude -p`，起一个全新无记忆会话跑完即销毁）、记忆（LOOP_STATE.md，待办快照会被覆盖更新，因为每发都失忆，"模型会忘，仓库不会忘"，也是人工审阅的唯一入口）、trace（loop-run-log.md，只追加不覆盖的事件流，记每轮耗时/退出码）。STATE 是"现在的待办快照"，run-log 是"历史的事件流"。把三件拆开，每层能单独看、单独换，比混在一起的"自动化脚本"易审计。
