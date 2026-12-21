---
title: "按 token 限流在响应后结算——跨过阈值的那次请求照样放行，挡住的是下一次；token 限流管平均速度，不是硬上限"
id: ai-gateway-c03
tags:
  - wiki
  - claim
---

### Claim: 按 token 限流在响应后结算——跨过阈值的那次请求照样放行，挡住的是下一次；token 限流管平均速度，不是硬上限
- **ID**：ai-gateway-c03
- **关于**：[[ai-gateway]]
- **来源**：[[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **置信度**：0.8
- **状态**：active

> 本机实测 agentgateway：限额每分钟 400 token、每次请求 40~60 token，前几次放行，跨过阈值那次也放行，再下一次 429 带 retry-after。Kong 的 AI 限流插件、Envoy AI Gateway 的文档都写明同样的"响应后扣减、作用于后续请求"；APIM 的 token 限流策略可以选择在请求进来时预估 prompt token。要硬预算，就把 max_tokens 纳入策略，或在请求进来时先做预算检查。
