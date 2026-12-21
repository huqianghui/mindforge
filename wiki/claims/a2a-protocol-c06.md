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
- **最近更新**：2026-10-24
- **置信度**：0.8
- **状态**：active

> 方法名 `message/send` → `SendMessage` 等；去掉 `kind` 改按 JSON 成员名区分；三种 Part 统一为 `text` / `data` / `url` / `raw` 四选一；枚举改为 `TASK_STATE_*` / `ROLE_*`；顶层 `url` 搬进有序列表 `supportedInterfaces[]`（每项自带 binding 与 `protocolVersion`，这也是向后兼容方案：同时暴露 1.0 与 0.3 两个 interface）；新增原生 `tenant`、Agent Card JWS 签名、Device Code 与 PKCE，移除 implicit / password 流。部分托管平台仍只支持 0.3 方法名，选型时须逐个确认对端版本。
