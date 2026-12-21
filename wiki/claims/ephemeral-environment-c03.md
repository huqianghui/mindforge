---
title: "测试环境即代码（Test Environment as Code）有五个核心原则"
id: ephemeral-environment-c03
tags:
  - wiki
  - claim
---

### Claim: 测试环境即代码（Test Environment as Code）有五个核心原则
- **ID**：ephemeral-environment-c03
- **关于**：[[ephemeral-environment]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-04-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 ephemeral environment/Testcontainers（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 五原则：版本控制（环境定义与应用代码在同一 Git 仓库）、幂等创建（运行两次产生相同环境）、参数化（变量/overlay 适配不同上下文）、自动生命周期（PR 创建 → 创建环境，PR 合并 → 销毁环境）、密钥管理（永远不硬编码 secret）。
