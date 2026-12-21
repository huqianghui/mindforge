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
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：作者对 Spec Kit 与 PKC 层级模型的类比分析；README 仍以 constitution 命令为项目级原则 https://github.com/github/spec-kit，库内无矛盾

> Constitution 存放在项目仓库、由命令流程在关键节点显式引用检查，属 Workflow 层约束；这与把原则塞进 System Prompt（每次加载但无强制检查点）形成对比——与 PKC memory-promotion 的层级模型同构：需要的约束力决定存放层级，行为规则放弱提示层是层级错配。
