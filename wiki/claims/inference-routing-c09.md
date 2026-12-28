---
title: "推理路由只管 Kubernetes 上自托管的多副本模型——路由到 Azure OpenAI、Foundry 这类托管端点不在范围内，归 AI Gateway / APIM；只有一两个副本或模型全在云上，用不上 EPP"
id: inference-routing-c09
tags:
  - wiki
  - claim
---

### Claim: 推理路由只管 Kubernetes 上自托管的多副本模型——路由到 Azure OpenAI、Foundry 这类托管端点不在范围内，归 AI Gateway / APIM；只有一两个副本或模型全在云上，用不上 EPP
- **ID**：inference-routing-c09
- **关于**：[[inference-routing]]、[[ai-gateway]]
- **关于关系**：[[ai-gateway]] `contrasts` [[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-10｜支持｜[[AGC推理网关：托管边界与实测]]
  - 官方文档｜2026-12-28｜支持｜[Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)｜项目定位为自托管模型，托管 MaaS 由更上层的 AI Gateway 承接
  - 官方文档｜2026-12-28｜支持｜[AGC inference gateway | Microsoft Learn](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/how-to-inference-gateway)｜示例只覆盖自托管 vLLM；功能仍是 preview
- **复核**：2026-12-28 确认——依据：[Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/)、[AGC inference gateway | Microsoft Learn](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/how-to-inference-gateway)

> 三种情形：模型自托管在 AKS、多副本、入口想要托管的 L7 和 WAF，选 AGC 推理网关；同一网关还要代理 MCP、A2A，或集群不在 AKS 上，选 agentgateway 这类自部署网关，它同样能接 InferencePool 和 EPP；只有一两个副本或模型全在云上，普通负载均衡或 [[ai-gateway]] 就够。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6e3e26d9
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-12-13→2026-12-28；复核 2026-12-13 核对一致（范围部分）——依据：Learn 同页 Limi…→2026-12-28 确认——依据：[Gateway API Inferenc…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方文档仍把适用场景限定为自托管 vLLM 模型服务器，且 AGC 推理网关仍是 preview；12-13 的范围复核仍成立。｜校验 66e289aa
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 inference-routing `contrasts` ai-gatewa…→ai-gateway `contrasts` inference-routing｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 75c2a4f1
