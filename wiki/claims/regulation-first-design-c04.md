---
title: "长期项目里不只在调节代码，也在调节调节机制本身——Spec、测试策略、CLAUDE.md、架构约束都要随项目迭代，这是二阶调节"
id: regulation-first-design-c04
tags:
  - wiki
  - claim
---

### Claim: 长期项目里不只在调节代码，也在调节调节机制本身——Spec、测试策略、CLAUDE.md、架构约束都要随项目迭代，这是二阶调节
- **ID**：regulation-first-design-c04
- **关于**：[[regulation-first-design]]
- **来源**：[[Vibe-Coding系列13：控制论指导Harness-Engineering]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论

> 一阶控制论问"观察者如何控制系统"（恒温器、PID），二阶控制论承认观察者本身也是系统的一部分。对应到 harness：一阶是人用固定规则约束 agent，二阶是 harness 自己会演化——约束文档每个迭代回顾更新、测试策略按失败模式调整、agent 配置由记忆驱动渐进改进、架构随复杂度重构。结构是"元调节器（人加经验积累）→ 调节机制（harness）→ agent 行为 → 代码、界面、系统"。
