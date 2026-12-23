---
title: "2026-04 版 GSD 在 L3+ 项目中面临 context 爆炸、更像 checklist pipeline 而非 skill system；迁到 GSD Core 后这条只剩主协调会话的上下文增长"
id: context-explosion-c02
tags:
  - wiki
  - claim
---

### Claim: 2026-04 版 GSD 在 L3+ 项目中面临 context 爆炸、更像 checklist pipeline 而非 skill system；迁到 GSD Core 后这条只剩主协调会话的上下文增长
- **ID**：context-explosion-c02
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜旁证｜[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)｜官方仓库只说明机制，不支撑判断
  - 官方文档｜2026-11-24｜旁证｜[open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)｜官方仓库只说明机制，不支撑判断
  - 官方文档｜2026-11-24｜旁证｜[Context engineering](https://github.com/open-gsd/gsd-core/blob/main/docs/explanation/context-engineering.md)｜官方仓库只说明机制，不支撑判断
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **复核**：2026-11-24 降级——依据：[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)（已归档，README 写明项目以 GSD Core 继续）；[open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) README 与 [Context engineering](https://github.com/open-gsd/gsd-core/blob/main/docs/explanation/context-engineering.md)（重活都在全新上下文的子 agent 里做，每个 executor 起步是干净的 200k 上下文；子 agent 只拿一份紧凑的 JSON 上下文；命令以 skill 形式提供并按 `effort` 标轻重；主协调会话的上下文用 hook 估算余量，文档自己承认主会话仍会慢慢涨满）。新版没有自己实测过

> **修订说明（2026-11-24 降级）**：原判断只适用于 2026-04 的 GSD。迁到 GSD Core 之后，"没有选择层、全量拼接"已不成立——子 agent 只拿当前任务需要的紧凑上下文，命令也改成了 skill；剩下的 scaling 风险是主协调会话：它每轮都要读载荷、看状态、在阶段之间路由，上下文会持续增长，GSD Core 只用 hook 估算余量来提醒和引导，不保证放得下。所以"L2 是甜蜜点、L3+ 要补 Skill Runtime"这条选型建议要按新版重新验证，不能直接沿用。
>
> 原记录：优化的是可理解性和可审查性，牺牲的是 token efficiency 和 scalable context。L2 项目是 GSD 的"甜蜜点"（见 [[framework-selection]]），L3+ 项目需要补充 Skill Runtime。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/旁证、官方文档/旁证、官方文档/旁证、推断/支持｜等级 （无）→待验证｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 07229118
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 ecc6dffb
