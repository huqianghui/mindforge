---
title: "外循环的安全总纲是\"管道自动化，判断留给人\"——按 verifier 强弱分级自治"
id: loop-engineering-c09
tags:
  - wiki
  - claim
---

### Claim: 外循环的安全总纲是"管道自动化，判断留给人"——按 verifier 强弱分级自治
- **ID**：loop-engineering-c09
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列02：知识库外循环实践]]
- **首次出现**：2026-06-16
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：自建实践：.claude/loops/LOOP_STATE.md 与 .claude/loops/loop-run-log.md 实际存在（触发器/记忆/trace 三件分离）；来源文章 Notes/AI/Loop-Engineering/Loop-Engineering系列02：知识库外循环实践.md 自 06-16 后仅 10-14 批量改名提交，无反向修订

> 按验证信号分两类：确定性管道（README 失同步、索引过期、坏图、死链、Claim 年龄——有 ground truth 可程序判定）→ L2 自动执行；语义判断（该提取哪些概念、Claim 对不对、冲突怎么解、该学什么——无 ground truth）→ L1 只提议。铁律：循环替我跑腿，但"什么值得进入 wiki"永远是我的判断——wiki 是认知模型，自动污染它等于污染自己。验证信号弱的循环，约束必须写得更死（如热点雷达：wiki 缺失 ≠ 我不知道，只报近 30 天新名词，绝不铺基础概念）。
