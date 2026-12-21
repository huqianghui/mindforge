---
title: "在 Harness CI 中可通过 Docker-in-Docker 或 Testcontainers Cloud 运行"
id: testcontainers-c03
tags:
  - wiki
  - claim
---

### Claim: 在 Harness CI 中可通过 Docker-in-Docker 或 Testcontainers Cloud 运行
- **ID**：testcontainers-c03
- **关于**：[[testcontainers]]
- **来源**：[[2026-04-11-周六]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.4
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：https://testcontainers.com/getting-started 确认 Testcontainers Cloud 是官方支持的运行时；但 Harness CI 里 Docker-in-Docker 的具体做法本轮未找到 Harness 官方文档

> **现行结论（2026-11-07 降级）**：Testcontainers Cloud 作为替代运行时成立；Harness 特定的 DinD 配置没有取到一手证据。
>
> 以下为原记录：
> Testcontainers Cloud 提供云端运行容器的能力，无需本地 Docker Desktop。在 Harness CI 中通过 Docker-in-Docker 或 Service Dependency 模式运行 Testcontainers。
