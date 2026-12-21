---
title: "agent 身份的另一种实现——Agent Substrate 给每个 actor 一张短期 SPIFFE 证书、身份由运行时投射而非从环境变量读"
id: entra-agent-id-c08
tags:
  - wiki
  - claim
---

### Claim: agent 身份的另一种实现——Agent Substrate 给每个 actor 一张短期 SPIFFE 证书、身份由运行时投射而非从环境变量读
- **ID**：entra-agent-id-c08
- **关于**：[[entra-agent-id]]、[[workload-identity]]
- **关于关系**：[[workload-identity]] `contrasts` [[entra-agent-id]]
- **来源**：[[Agent基础设施系列03：kagent与Agent-Substrate]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **置信度**：0.55
- **状态**：active

> 与 Entra Agent ID 的"Blueprint + Agent Identity、FIC-only"不同，Substrate 走工作负载身份路线：每个 actor 一张短期 SPIFFE 证书，egress 网关可按需签发带 actor 身份的 JWT，`ate-idp-server` 提供验签公钥便于与外部身份系统联邦；actor 进程本身不持有证书与 JWT，凭据在沙箱外注入。坑：环境变量在 golden snapshot 里冻结，从同一模板恢复的所有 actor 读到同一个值，身份必须从按 actor 投射的元数据文件读。缺口：入站只校验调用方 SPIFFE ID 是否在静态白名单，白名单内任何调用方都能访问任何 actor。自建 runtime 上的 agent 仍可映射到 Entra Agent ID 登记进 Agent 365（Runtime ↔ Platform 接口）。
