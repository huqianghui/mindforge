---
title: "池化环境的归还策略决定会不会串号——多租户只能 Delete；池化 pod 不能按请求定制"
id: agent-sandbox-c06
tags:
  - wiki
  - claim
---

### Claim: 池化环境的归还策略决定会不会串号——多租户只能 Delete；池化 pod 不能按请求定制
- **ID**：agent-sandbox-c06
- **关于**：[[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
  - 官方文档｜2026-12-28｜支持｜[OpenSandbox Pool 类型定义](https://github.com/alibaba/OpenSandbox/blob/main/kubernetes/apis/sandbox/v1alpha1/pool_types.go)｜recycleStrategy 枚举 Delete / Restart / Noop，默认 Delete；Noop "does nothing"
  - 官方文档｜2026-12-28｜支持｜[OpenSandbox operator 文档](https://github.com/alibaba/OpenSandbox/blob/main/docs/architecture/control-plane/operator.md)｜池化 pod 的 entrypoint/env 分配后下发，volumes 与 networkPolicy 要写在 Pool 模板
  - 官方文档｜2026-12-28｜支持｜[OpenSandbox 1.1.0 release notes](https://github.com/alibaba/OpenSandbox/blob/main/docs/releases/1.1.0.md)｜池容量耗尽返回 HTTP 429 加 Retry-After
  - 官方文档｜2026-12-28｜限定｜[OpenSandbox Credential Vault](https://github.com/alibaba/OpenSandbox/blob/main/docs/guides/credential-vault.md)｜Credential Vault 不支持 poolRef 预热池，用凭据注入就不能用池化
- **复核**：2026-12-28 修订——依据：[OpenSandbox Pool 类型定义](https://github.com/alibaba/OpenSandbox/blob/main/kubernetes/apis/sandbox/v1alpha1/pool_types.go)、[OpenSandbox operator 文档](https://github.com/alibaba/OpenSandbox/blob/main/docs/architecture/control-plane/operator.md)、[OpenSandbox 1.1.0 release notes](https://github.com/alibaba/OpenSandbox/blob/main/docs/releases/1.1.0.md)

> OpenSandbox `recycleStrategy`：`Delete`（默认，每次从干净状态开始）、`Restart`（原地重启清进程状态）、`Noop`（原样放回，最快但上一个用户的文件和进程漏给下一个）。pod 在请求前已建好，entrypoint / env 在分配后以任务下发，volumes 与 networkPolicy 只能写进 Pool 模板——不同租户要不同出站策略就拆成不同 Pool。池子耗尽返回可重试的 429（带 Retry-After），调用方按可重试处理。另外，用 Credential Vault 注入凭据的沙箱不能走 poolRef 预热池（服务端直接拒绝）。批量场景（agent 评估、RL rollout）下"一次申请 N 个"的 API（BatchSandbox）比逐个 Claim 有优势（项目方自测数据，测法未必对等）。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 108ee9e8
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-04→2026-12-28；复核 （无）→2026-12-28 修订——依据：[OpenSandbox Pool 类型定…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：`Delete / Restart / Noop` 三种归还策略、默认 Delete、池化 pod 的 entrypoint / env 事后下发而 volumes / networkPolicy 只能写进 Pool 模板、池耗尽返回 429，均在官方仓库读到；"Restart 原地重启清进程状态"需限定为"重启容器"，仍不清理文件系统，不宜与"干净"混同。｜校验 8a04c711
