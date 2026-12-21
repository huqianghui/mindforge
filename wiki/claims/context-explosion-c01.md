---
title: "GSD 采用全量上下文拼接模式"
id: context-explosion-c01
tags:
  - wiki
  - claim
---

### Claim: GSD 采用全量上下文拼接模式
- **ID**：context-explosion-c01
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-24 降级——依据：[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) README（v1.3 起写明"每个任务在全新的 subagent 上下文里执行"）；仓库已标注迁移到新仓库 GSD Core，新版未核

> **现行结论（2026-11-24 降级）**：只对规划与状态文档这一层成立——ROADMAP、STATE 这类文档随计划增多而变长、要整体读入。执行层不是全量拼接：GSD 的 README 写明每个任务跑在全新的 subagent 上下文里（"200k tokens purely for implementation"），所以"上下文随计划数线性增长"不能套到执行阶段。项目已迁到新仓库继续开发（GSD Core），新版的上下文组织方式本轮没有核对。
>
> 原记录：document-centric 不是 bug 而是设计，但导致 context 随 plan 数线性增长、无选择加载、模型被迫同时做业务推理和文档解析。
