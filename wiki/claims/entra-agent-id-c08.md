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
- **关于关系**：[[entra-agent-id]] `is-a` [[workload-identity]]
- **来源**：[[Agent基础设施系列03：kagent与Agent-Substrate]]
- **首次出现**：2026-11-02
- **最近更新**：2027-01-02
- **最近核实**：2027-01-02
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 官方文档｜2026-11-02｜支持｜[Agent Substrate Architecture](https://github.com/agent-substrate/substrate/blob/main/docs/architecture.md)｜官方仓库架构文档
  - 官方文档｜2027-01-02｜支持｜[Agent Substrate Security](https://github.com/agent-substrate/substrate/blob/main/docs/security/security.md)｜"Every actor receives a short lifetime (1h) SPIFFE ID X.509 certificate and on-demand actor JWTs"；"Sensitive credentials are kept out of reach from untrusted code"（架构总览，已移到 docs/concepts/architecture.md）
  - 官方文档｜2027-01-02｜支持｜[Identity overview](https://github.com/agent-substrate/substrate/blob/main/docs/security/identity.md)｜egress 网关注入 actor JWT、经 OIDC 与云 STS 联邦，验签公钥由 ate-idp-server 发布（见 docs/guides/actor-jwts.md）；入站"an allowlisted frontend can reach every actor"，按 atespace 授权仍在 #3589 跟踪。环境变量在 golden snapshot 里冻结一点本轮在当前文档中未找到原文，未被反驳
- **复核**：2027-01-02 确认——依据：[Agent Substrate Security](https://github.com/agent-substrate/substrate/blob/main/docs/security/security.md)、[Identity overview](https://github.com/agent-substrate/substrate/blob/main/docs/security/identity.md)（原 docs/architecture.md 已 404，内容移到 docs/concepts/ 与 docs/security/）

> 与 Entra Agent ID 的"Blueprint + Agent Identity、FIC-only"不同，Substrate 走工作负载身份路线：每个 actor 一张短期 SPIFFE 证书，egress 网关可按需签发带 actor 身份的 JWT，`ate-idp-server` 提供验签公钥便于与外部身份系统联邦；actor 进程本身不持有证书与 JWT，凭据在沙箱外注入。坑：环境变量在 golden snapshot 里冻结，从同一模板恢复的所有 actor 读到同一个值，身份必须从按 actor 投射的元数据文件读。缺口：入站只校验调用方 SPIFFE ID 是否在静态白名单，白名单内任何调用方都能访问任何 actor。自建 runtime 上的 agent 仍可映射到 Entra Agent ID 登记进 Agent 365（Runtime ↔ Platform 接口）。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.55→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ef6e8ee1
- 2026-12-25 13:41｜/edge-claims｜关于关系 workload-identity `contrasts` entra-age…→entra-agent-id `is-a` workload-identity｜不变｜边 Claim 归位：用户 2026-12-25 定 agent 是一种新形态的 workload，contrasts 边退役，论断改为说明 entra-agent-id is-a workload-identity｜校验 b91529cb
- 2027-01-02 12:37｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 1cbc00e4
- 2027-01-02 12:39｜Loop⑥｜最近更新 2026-11-04→2027-01-02；复核 （无）→2027-01-02 确认——依据：[Agent Substrate Secu…；新增证据 官方文档/支持、官方文档/支持｜状态 stale→active｜确认：Substrate 当前 security/identity 文档仍写 1h SPIFFE 证书、egress 注入 actor JWT、ate-idp-server 发布验签公钥、入站白名单缺口｜校验 a431380c
