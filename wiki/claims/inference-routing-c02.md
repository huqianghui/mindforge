---
title: "AGC 推理网关托管的是入口那一半——L7 入口、WAF 和 BBR 归 Azure，InferencePool、EPP、模型 Pod 和 GPU 节点池归自己；只有 HTTPRoute 的 backendRef 指向 InferencePool 才调用 EPP，同一组 Pod 挂在普通 Service 后面就是普通负载均衡"
id: inference-routing-c02
tags:
  - wiki
  - claim
---

### Claim: AGC 推理网关托管的是入口那一半——L7 入口、WAF 和 BBR 归 Azure，InferencePool、EPP、模型 Pod 和 GPU 节点池归自己；只有 HTTPRoute 的 backendRef 指向 InferencePool 才调用 EPP，同一组 Pod 挂在普通 Service 后面就是普通负载均衡
- **ID**：inference-routing-c02
- **关于**：[[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-13｜支持｜[learn.microsoft.com/en-us/azure/application-gatewa](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)
  - 推断｜2026-12-10｜支持｜[[AGC推理网关：托管边界与实测]]
- **复核**：2026-12-13 核对一致——依据：Microsoft Learn《Application Gateway for Containers - Inference gateway》"Building blocks"节（"Application Gateway for Containers provides the first part and a managed body-based routing processor. You provide the InferencePool and the endpoint picker in your cluster."）与"How Application Gateway for Containers uses inference resources"节（"Routes that target Kubernetes Service backends don't invoke the EPP … even when the Service selects the same model server pods."）https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway

> 一次请求四步：客户端发 OpenAI 兼容请求 → BBR 读请求体 `model` 字段写进 `X-Gateway-Model-Name`，HTTPRoute 按它选 pool → AGC 经 EPP 协议问该 pool 的 EPP → 转发到选中的 Pod。社区方案里 BBR 是要自己部署、扩缩、打补丁的一层 payload processor，AGC 把它做进了网关。取不到模型名时直接拒绝，不会悄悄发到别的模型（Learn 原文："favors correctness"）。网关和 EPP 本身不需要 GPU。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f1775b94
