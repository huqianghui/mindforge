---
title: "读旧资料必看 0.3→1.0 的破坏性改名——0.3 客户端解析不了 1.0 的 Agent Card"
id: a2a-protocol-c06
tags:
  - wiki
  - claim
---

### Claim: 读旧资料必看 0.3→1.0 的破坏性改名——0.3 客户端解析不了 1.0 的 Agent Card
- **ID**：a2a-protocol-c06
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
  - 规范｜2026-10-20｜支持｜[What's New in A2A Protocol v1.0](https://a2a-protocol.org/latest/whats-new-v1)｜0.3 到 1.0 的破坏性改名
  - 规范｜2026-12-27｜支持｜[What's New in A2A Protocol v1.0](https://a2a-protocol.org/latest/whats-new-v1/)｜message/send→SendMessage 等改名、去掉 kind 改按成员名区分、枚举改 TASK_STATE_*、protocolVersion 移入 supportedInterfaces[] 每一项、新增 tenant、JWS 签名、Device Code 与 PKCE、移除 implicit / password 流，逐项一致；末句“部分托管平台只支持 0.3”本轮未逐个核对
- **复核**：2026-12-27 确认——依据：[What's New in A2A Protocol v1.0](https://a2a-protocol.org/latest/whats-new-v1/)

> 方法名 `message/send` → `SendMessage` 等；去掉 `kind` 改按 JSON 成员名区分；三种 Part 统一为 `text` / `data` / `url` / `raw` 四选一；枚举改为 `TASK_STATE_*` / `ROLE_*`；顶层 `url` 搬进有序列表 `supportedInterfaces[]`（每项自带 binding 与 `protocolVersion`，这也是向后兼容方案：同时暴露 1.0 与 0.3 两个 interface）；新增原生 `tenant`、Agent Card JWS 签名、Device Code 与 PKCE，移除 implicit / password 流。部分托管平台仍只支持 0.3 方法名，选型时须逐个确认对端版本。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 17b0695e
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 确认——依据：[What's New in A2A Pr…；新增证据 规范/支持｜状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 0789e8b0
