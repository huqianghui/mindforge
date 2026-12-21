---
title: "Inference Routing 是两层路由——网关只负责找到 InferencePool，具体发给哪个 Pod 由 EPP 按 KV cache、LoRA、队列深度决定；它本身就是一个标准化的 ext_proc 扩展"
id: inference-routing-c01
tags:
  - wiki
  - claim
---

### Claim: Inference Routing 是两层路由——网关只负责找到 InferencePool，具体发给哪个 Pod 由 EPP 按 KV cache、LoRA、队列深度决定；它本身就是一个标准化的 ext_proc 扩展
- **ID**：inference-routing-c01
- **关于**：[[inference-routing]]
- **来源**：[[agentgateway的定位与扩展机制]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 普通负载均衡只看连接数或轮询，不知道哪台机器持有这段前缀的缓存、加载了哪个 LoRA；EPP 把这些推理侧状态带进选路，和 [[llm-serving]]"编排层守住缓存命中"一致。（2026-12-13 自 [[llm-serving]] 搬入，原文与置信度不变）
