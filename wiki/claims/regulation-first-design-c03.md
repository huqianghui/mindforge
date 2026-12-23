---
title: "Agent 在某方面反复出错时，先问 harness 里有没有一个调节器专门对付这类扰动——没有就加一个，有但不够就增加它的多样性"
id: regulation-first-design-c03
tags:
  - wiki
  - claim
---

### Claim: Agent 在某方面反复出错时，先问 harness 里有没有一个调节器专门对付这类扰动——没有就加一个，有但不够就增加它的多样性
- **ID**：regulation-first-design-c03
- **关于**：[[regulation-first-design]]、[[requisite-variety]]
- **关于关系**：[[regulation-first-design]] `uses` [[requisite-variety]]
- **来源**：[[Vibe-Coding系列13：控制论指导Harness-Engineering]]
- **首次出现**：2026-05-07
- **最近更新**：2026-11-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-07｜支持｜[[Vibe-Coding系列13：控制论指导Harness-Engineering]]

> 扰动来源包括生成随机性、上下文窗口限制、需求理解偏差、工具调用错误、架构决策歧义、多文件交互副作用，只靠一条系统提示词对付不了。每种机制对付一类扰动：CLAUDE.md 与 rules 对付行为漂移，Spec 对付需求理解偏差，UI 设计稿对付功能对齐漂移，架构约束文档对付结构性退化，单元测试对付单元行为偏差，端到端测试对付用户视角的功能退化，类型系统对付接口约束违反，lint 对付风格漂移，人工评审对付高层目标偏离，记忆与 wiki 对付上下文丢失。这是 [[requisite-variety]] 定律在 harness 上的操作版。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c436fc18
