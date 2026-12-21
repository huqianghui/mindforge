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
- **关于关系**：[[inference-routing]] `contrasts` [[ai-gateway]]；[[ai-gateway]] `contrasts` [[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-13 核对一致（范围部分）——依据：Learn 同页 Limitations 首条（"Routing directly to public or managed model provider endpoints is outside the scope of this integration."）；网关选择的三分支是作者的方案判断

> 三种情形：模型自托管在 AKS、多副本、入口想要托管的 L7 和 WAF，选 AGC 推理网关；同一网关还要代理 MCP、A2A，或集群不在 AKS 上，选 agentgateway 这类自部署网关，它同样能接 InferencePool 和 EPP；只有一两个副本或模型全在云上，普通负载均衡或 [[ai-gateway]] 就够。
