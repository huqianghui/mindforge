---
title: "挂上 InferencePool 的路由会失去一批 Service 后端的网关能力——公开文档列出的是 JWT 校验（AuthPolicy）不可用；preview 阶段健康探测、gRPC 路由、会话亲和与路由超时、HTTPRoute 的 timeout / retry、端到端 TLS、负载均衡策略也都不扩展到 InferencePool"
id: inference-routing-c07
tags:
  - wiki
  - claim
---

### Claim: 挂上 InferencePool 的路由会失去一批 Service 后端的网关能力——公开文档列出的是 JWT 校验（AuthPolicy）不可用；preview 阶段健康探测、gRPC 路由、会话亲和与路由超时、HTTPRoute 的 timeout / retry、端到端 TLS、负载均衡策略也都不扩展到 InferencePool
- **ID**：inference-routing-c07
- **关于**：[[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **最近核实**：2026-12-10
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-10｜支持｜[[AGC推理网关：托管边界与实测]]
  - 官方文档｜2026-12-10｜支持｜[Application Gateway for Containers - Inference gateway](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)
- **复核**：2026-12-13 部分核对——依据：Learn 同页 Limitations 节只列了 JWT（"JWT validation defined by an AuthPolicy isn't currently supported on routes whose backend is an InferencePool."）、只管自托管模型、CRD 版本对齐三条；其余六项来自 AGC 团队 preview 测试，公开页未列，GA 前可能变化。Learn"Operational considerations"另有"Validate streaming behavior when testing end-to-end latency and timeout settings"

> 原因大多是"选路交给了 EPP"：InferencePool 后端默认视为健康，会话行为和负载均衡由 EPP 决定。落到方案上四点：长时间的 SSE 没有路由级超时可调，客户端和模型服务两边各设超时，端到端测试专门验证流会不会被 Envoy 默认超时切断；健康判断交给 EPP 和 Pod 的 readiness，readiness probe 要真实反映模型加载完成；网关到 Pod 这一段做不了端到端 TLS，合规要求要在集群网络层另想办法；身份校验放在更前一层或交给应用。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bb4c3f05
