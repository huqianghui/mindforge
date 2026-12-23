---
title: "GSD 仅在规划与状态文档层采用全量上下文拼接模式"
id: context-explosion-c01
tags:
  - wiki
  - claim
---

### Claim: GSD 仅在规划与状态文档层采用全量上下文拼接模式
- **ID**：context-explosion-c01
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **复核**：2026-11-24 降级——依据：[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) README（v1.3 起写明"每个任务在全新的 subagent 上下文里执行"）；仓库已标注迁移到新仓库 GSD Core，新版未核

> **原论断**：GSD 采用全量上下文拼接模式
>
> **修订说明（2026-11-24 降级）**：只对规划与状态文档这一层成立——ROADMAP、STATE 这类文档随计划增多而变长、要整体读入。执行层不是全量拼接：GSD 的 README 写明每个任务跑在全新的 subagent 上下文里（"200k tokens purely for implementation"），所以"上下文随计划数线性增长"不能套到执行阶段。项目已迁到新仓库继续开发（GSD Core），新版的上下文组织方式本轮没有核对。
>
> 原记录：document-centric 不是 bug 而是设计，但导致 context 随 plan 数线性增长、无选择加载、模型被迫同时做业务推理和文档解析。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 847381d7
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 GSD 采用全量上下文拼接模式→GSD 仅在规划与状态文档层采用全量上下文拼接模式；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 ffd3e0b7
