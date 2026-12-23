---
title: "EPP 在每个请求的关键路径上，默认 FailClose——EPP 不响应时网关拒绝请求；FailOpen 保住可用性，但缓存亲和、优先级和模型名改写失效，用了 InferenceModelRewrite 的 pool 会把原始模型名打到模型服务上"
id: inference-routing-c05
tags:
  - wiki
  - claim
---

### Claim: EPP 在每个请求的关键路径上，默认 FailClose——EPP 不响应时网关拒绝请求；FailOpen 保住可用性，但缓存亲和、优先级和模型名改写失效，用了 InferenceModelRewrite 的 pool 会把原始模型名打到模型服务上
- **ID**：inference-routing-c05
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
  - 规范｜2026-12-10｜支持｜[Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)
- **复核**：2026-12-13 核对一致——依据：Learn 同页"Failure behavior"节（"FailClose is the default."；FailOpen "loses EPP behaviors such as cache affinity, priority, and model rewrites until the EPP recovers"；InferenceModelRewrite 下"Ensure the model servers can serve that name, or use FailClose"）与"Operational considerations"节（"Size and monitor it like a critical application component, and run more than one replica for production pools."）

> EPP 不是旁路的指标系统，要按关键组件对待：生产 pool 跑多个副本、盯健康状态。选 FailOpen 还是 FailClose 取决于这个 pool 更看重可用性还是"必须经过选路决策"；做了模型名映射的 pool，要么让模型服务也认原始名字，要么保持 FailClose。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、规范/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fec32112
