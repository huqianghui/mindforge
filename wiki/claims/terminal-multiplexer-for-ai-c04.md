---
title: "cmux 的 CLI 与 Unix socket 同为可编程接口"
id: terminal-multiplexer-for-ai-c04
tags:
  - wiki
  - claim
---

### Claim: cmux 的 CLI 与 Unix socket 同为可编程接口
- **ID**：terminal-multiplexer-for-ai-c04
- **关于**：[[terminal-multiplexer-for-ai]]
- **来源**：[[cmux使用笔记]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/manaflow-ai/cmux](https://github.com/manaflow-ai/cmux)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[cmux使用笔记]]
- **复核**：2026-11-07 降级——依据：cmux 官方仓库 https://github.com/manaflow-ai/cmux 称 CLI 与 socket API 均可完成每个动作，并未表明 CLI 是降级 wrapper

> **修订说明（2026-11-07 降级）**：改为'CLI 与 Unix socket 同为可编程接口'；'外部调用时 CLI 能力降级'本轮无官方佐证
>
> 以下为原记录：
> CLI 只是 wrapper，Socket API 才是唯一稳定接口，外部调用时 CLI 能力降级。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.3→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 627e26b0
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 bacbe10c
