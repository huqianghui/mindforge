---
title: "AI Agent 创作存在三种范式——纯多 Agent / Agent+微调 / Harness 驱动"
id: harness-engineering-c15
tags:
  - wiki
  - claim
---

### Claim: AI Agent 创作存在三种范式——纯多 Agent / Agent+微调 / Harness 驱动
- **ID**：harness-engineering-c15
- **关于**：[[harness-engineering]]、[[agent-harness]]
- **来源**：[[InkOS：AI小说创作中的Harness]]
- **首次出现**：2026-04-23
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[InkOS README](https://github.com/Narcooo/inkos/blob/master/README.en.md)｜官方仓库
  - 推断｜2026-04-23｜支持｜[[InkOS：AI小说创作中的Harness]]
- **复核**：2026-11-24 修订——依据：[InkOS README](https://github.com/Narcooo/inkos/blob/master/README.en.md)（11-22 loop-revalidate 取证，用户裁决写回）；Terminal Velocity 与 GOAT 本轮未查，范式一、二的例子维持原记录

> 范式一（对话驱动）：Terminal Velocity，agent 通过对话协商，无显式规则，长篇一致性差。范式二（模型驱动）：GOAT Storytelling Agent 加微调模型，推理效率高但泛化受限。范式三（harness 驱动）：InkOS，最有前景的方向；它的形态已经变了——初版是 10 个 agent 加硬编码规则、真相文件、审计循环，2.0 收敛成单一的 pi-agent harness 加 19 个 skill，由宿主负责确认、状态、原子持久化与产物真相。这一演变正好印证同页"外层 harness 框架 skill 化收敛"那条。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1e5533d5
