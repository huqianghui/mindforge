---
title: "Testcontainers Cloud 可作为替代运行时，Harness CI 的 DinD 配置尚缺一手证据"
id: testcontainers-c03
tags:
  - wiki
  - claim
---

### Claim: Testcontainers Cloud 可作为替代运行时，Harness CI 的 DinD 配置尚缺一手证据
- **ID**：testcontainers-c03
- **关于**：[[testcontainers]]
- **来源**：[[2026-04-11-周六]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[testcontainers.com/getting-started](https://testcontainers.com/getting-started)｜厂商官方
  - 推断｜2026-04-11｜支持｜[[2026-04-11-周六]]
- **复核**：2026-11-07 降级——依据：依据：https://testcontainers.com/getting-started 确认 Testcontainers Cloud 是官方支持的运行时；但 Harness CI 里 Docker-in-Docker 的具体做法本轮未找到 Harness 官方文档

> **原论断**：在 Harness CI 中可通过 Docker-in-Docker 或 Testcontainers Cloud 运行
>
> **修订说明（2026-11-07 降级）**：Testcontainers Cloud 作为替代运行时成立；Harness 特定的 DinD 配置没有取到一手证据。
>
> 以下为原记录：
> Testcontainers Cloud 提供云端运行容器的能力，无需本地 Docker Desktop。在 Harness CI 中通过 Docker-in-Docker 或 Service Dependency 模式运行 Testcontainers。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.4→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f9f1e09f
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 在 Harness CI 中可通过 Docker-in-Docker 或 Te…→Testcontainers Cloud 可作为替代运行时，Harness C…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 46bc0489
