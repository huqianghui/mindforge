---
title: "适合做成外循环的工作流有三个特征"
id: loop-engineering-c15
tags:
  - wiki
  - claim
---

### Claim: 适合做成外循环的工作流有三个特征
- **ID**：loop-engineering-c15
- **关于**：[[loop-engineering]]
- **来源**：[[Loop-Engineering系列02：知识库外循环实践]]
- **首次出现**：2026-06-16
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：自建实践：.claude/loops/LOOP_STATE.md 与 .claude/loops/loop-run-log.md 实际存在（触发器/记忆/trace 三件分离）；来源文章 Notes/AI/Loop-Engineering/Loop-Engineering系列02：知识库外循环实践.md 自 06-16 后仅 10-14 批量改名提交，无反向修订

> ① 重复且有节奏（每天/每周固定要做，否则自动化收益盖不过维护成本）；② 大部分步骤有 ground truth（能交给确定性管道的越多越敢放手）；③ 判断点能干净隔离（把"需要品味"的环节收敛成 STATE 里几条待审，人只在这几个点花注意力）。最终留下的不是"全自动的知识库"，而是一个帮你跑腿、把判断浓缩到一处等你拍板的系统。分阶段信任：先手动空跑验证管道安全 + 语义层守得住边界，再挂 cron。
