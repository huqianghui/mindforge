---
title: "Task 的意义是生命周期与发起它的 HTTP 请求解耦——三个 ID 不能混，`GetTask` 是权威状态来源"
id: a2a-protocol-c03
tags:
  - wiki
  - claim
---

### Claim: Task 的意义是生命周期与发起它的 HTTP 请求解耦——三个 ID 不能混，`GetTask` 是权威状态来源
- **ID**：a2a-protocol-c03
- **关于**：[[a2a-protocol]]
- **来源**：[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]
  - 规范｜2026-10-20｜支持｜[A2A Protocol Specification](https://a2a-protocol.org/latest/specification/)｜Task 生命周期与 ID
  - 规范｜2026-12-27｜支持｜[A2A Protocol Specification 1.0.0](https://a2a-protocol.org/latest/specification/)｜阻塞调用等到终态或 INPUT_REQUIRED / AUTH_REQUIRED 两个中断态返回；3.4.1 contextId 把多个 Task 与 Message 归组；3.5.2 task 生命周期独立于任一条流；4.3 / 13.2 要求校验 webhook URL 防 SSRF、推荐白名单
- **复核**：2026-12-27 确认——依据：[A2A Protocol Specification 1.0.0](https://a2a-protocol.org/latest/specification/)（3.4 多轮与 ID、3.5 更新投递、13.2 推送安全）

> JSON-RPC `id` 标识一次调用，`task.id` 标识一个工作单元，`contextId` 串起同一段协作的多轮消息与多个任务。八个状态里两个中断态（`INPUT_REQUIRED` / `AUTH_REQUIRED`）是 REST 最难自然表达的：任务没失败，只是在等对方，带同一 `taskId` + `contextId` 再发 `SendMessage` 即续上。取结果有轮询 / 流式（SSE，推的是任务状态与产物更新，≠ 模型 token 流）/ 推送三种；推送只做提醒，回调端点必须白名单（否则即 SSRF），权威状态仍以 `GetTask` + 持久化 Task 记录为准。Message 管交流、Task 管工作、Artifact 是产出（可同时给人看的文本和给下游 Agent 的结构化数据）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8ab02429
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 确认——依据：[A2A Protocol Specifi…；新增证据 规范/支持｜状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 93acdf20
