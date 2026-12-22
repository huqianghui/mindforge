---
title: "瓶颈是基础设施不是智能——外循环补的是无状态控制器的\"身体\""
id: loop-engineering-c11
tags:
  - wiki
  - claim
---

### Claim: 瓶颈是基础设施不是智能——外循环补的是无状态控制器的"身体"
- **ID**：loop-engineering-c11
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列02：知识库外循环实践]]
- **首次出现**：2026-06-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：自建实践：.claude/loops/LOOP_STATE.md 与 .claude/loops/loop-run-log.md 实际存在（触发器/记忆/trace 三件分离）；来源文章 Notes/AI/Loop-Engineering/Loop-Engineering系列02：知识库外循环实践.md 自 06-16 后仅 10-14 批量改名提交，无反向修订

> 借控制论：模型是无状态控制器 `f(context)→output`，外循环系统补的全是它"身体"的部分——传感器（verifier/自动发现）、执行器（connectors：qmd/git/README 写入）、记忆（LOOP_STATE.md）、触发（cron 心跳）。更聪明的模型也替代不了这层，因为这些是系统属性不是智能属性：再聪明的无状态函数也无法凭空长出一块硬盘或一个闹钟。认知脚手架会被更强模型吸收，但"具身事实"不会——这正是 Loop Engineering 是一门工程而非"等模型变强"的原因。
