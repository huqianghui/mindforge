---
title: "Gateway API Inference Extension 从 v1.6 起只保留规范——InferencePool API、EPP 协议、一致性测试和轻量参考实现 LWEPP；完整功能的 EPP、InferenceObjective、InferenceModelRewrite、EndpointPickerConfig 与 BBR 移到 llm-d，旧 `v1alpha2` 资源要装 llm-d 的 CRD 重建"
id: inference-routing-c04
tags:
  - wiki
  - claim
---

### Claim: Gateway API Inference Extension 从 v1.6 起只保留规范——InferencePool API、EPP 协议、一致性测试和轻量参考实现 LWEPP；完整功能的 EPP、InferenceObjective、InferenceModelRewrite、EndpointPickerConfig 与 BBR 移到 llm-d，旧 `v1alpha2` 资源要装 llm-d 的 CRD 重建
- **ID**：inference-routing-c04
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
  - 规范｜2026-12-10｜支持｜[Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)
- **复核**：2026-12-13 核对一致——依据：Learn 同页"Changes in Gateway API Inference Extension v1.6"表（InferenceObjective → `llm-d.ai/v1`，InferenceModelRewrite → `llm-d.ai/v1alpha2`，InferencePool `inference.networking.k8s.io/v1` 不变）与"Endpoint picker implementations"表（LWEPP 用于一致性测试与协议验证，不含打分插件、flow control）；Limitations 节要求三方 CRD 版本对齐

> 部署上的两个后果：要按 KV cache、队列深度、前缀缓存打分和按优先级排队，EPP 就选 llm-d router，LWEPP 只用来验证网关、pool 和模型服务接通没有；AGC、Inference Extension、llm-d 三方各自发版，清单要和集群里装的 CRD 对上。每个 InferencePool 对应一个 EPP，llm-d router 通常按 pool 用 Helm 装，一次建出 InferencePool、EPP 和它的配置。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 827a86ef
