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
- **置信度**：0.3
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：cmux 官方仓库 https://github.com/manaflow-ai/cmux 称 CLI 与 socket API 均可完成每个动作，并未表明 CLI 是降级 wrapper

> **现行结论（2026-11-07 降级）**：改为'CLI 与 Unix socket 同为可编程接口'；'外部调用时 CLI 能力降级'本轮无官方佐证
>
> 以下为原记录：
> CLI 只是 wrapper，Socket API 才是唯一稳定接口，外部调用时 CLI 能力降级。
