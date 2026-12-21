---
title: "EPP 按加权打分选副本、用饱和检测把忙的 Pod 排除在外——AGC preview 测试里运行请求数权重 2、KV cache 与队列各权重 1，把一个副本灌到饱和后，探测请求全部落到空闲副本；前缀缓存命中、LoRA、按 SLO 路由在 AGC 上还没有验证数据"
id: inference-routing-c06
tags:
  - wiki
  - claim
---

### Claim: EPP 按加权打分选副本、用饱和检测把忙的 Pod 排除在外——AGC preview 测试里运行请求数权重 2、KV cache 与队列各权重 1，把一个副本灌到饱和后，探测请求全部落到空闲副本；前缀缓存命中、LoRA、按 SLO 路由在 AGC 上还没有验证数据
- **ID**：inference-routing-c06
- **关于**：[[inference-routing]]
- **来源**：[[AGC推理网关：托管边界与实测]]
- **首次出现**：2026-12-10
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 待定——依据：打分插件种类（prefix-cache affinity、queue depth、KV cache utilization、active requests）与饱和检测由 Learn"Endpoint picker implementations"表确认；权重、阈值和测试结果来自 AGC 团队 preview 测试（Inference Extension v1.4.0，拆分之前），非作者本人实测，公开文档未列

> 测试做法：两个刻意压小容量的 vLLM 副本（`--max-num-seqs 4`、`--gpu-memory-utilization 0.15`，A10），在容器里直接往其中一个灌请求、不经 EPP，再从网关发探测请求。热 Pod 运行 4 个、KV cache 20%、排队 16，冷 Pod 全 0；饱和阈值为排队数 > 1 或 KV cache > 50%，max-score-picker 每次都选冷 Pod。EPP 约每 15 秒抓一次模型服务指标。"同一会话发回持有 KV cache 的副本"这条在 AGC 上不能当成已验证能力写进方案，见 [[prefix-caching]]。
