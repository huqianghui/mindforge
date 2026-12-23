---
title: "Constitution 是 Workflow 层项目记忆，与 System Prompt 层是层级错配关系"
id: spec-kit-c03
tags:
  - wiki
  - claim
---

### Claim: Constitution 是 Workflow 层项目记忆，与 System Prompt 层是层级错配关系
- **ID**：spec-kit-c03
- **关于**：[[spec-kit]]
- **来源**：[[Spec-Kit系列01：整体认识]]
- **首次出现**：2026-07-20
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/github/spec-kit](https://github.com/github/spec-kit)｜官方仓库
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列01：整体认识]]
- **复核**：2026-11-07 确认——依据：作者对 Spec Kit 与 PKC 层级模型的类比分析；README 仍以 constitution 命令为项目级原则 https://github.com/github/spec-kit，库内无矛盾

> Constitution 存放在项目仓库、由命令流程在关键节点显式引用检查，属 Workflow 层约束；这与把原则塞进 System Prompt（每次加载但无强制检查点）形成对比——与 PKC memory-promotion 的层级模型同构：需要的约束力决定存放层级，行为规则放弱提示层是层级错配。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 28058949
