---
title: "Azure AI Gateway GA 后，后端不限于 Azure、身份与凭据留在网关、观测按 OTLP 导出；但网络隔离多数还在预览，按网关收固定月费意味着拆得越细越贵"
id: ai-gateway-c14
tags:
  - wiki
  - claim
---

### Claim: Azure AI Gateway GA 后，后端不限于 Azure、身份与凭据留在网关、观测按 OTLP 导出；但网络隔离多数还在预览，按网关收固定月费意味着拆得越细越贵
- **ID**：ai-gateway-c14
- **关于**：[[ai-gateway]]
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 后端可以是 Foundry、Azure OpenAI、OpenAI、Anthropic、Bedrock、Vertex AI 或任意 OpenAI 兼容端点，对外提供 OpenAI 兼容与 Anthropic Messages 两种格式；工具调用支持 OBO；成本上限是估算花费达到预算后拒绝新请求，和其他网关一样是软上限。入站 Private Link、VNet 集成是预览，GA 时可用的是 IP 过滤与托管身份；每网关每月前 10,000 次请求免费，之后 500 美元每月含 1,000 万次，2027-01-01 起实际收费，GA 区域列表里没有中国区。
