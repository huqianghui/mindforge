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
- **最近核实**：2026-12-10
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-10｜支持｜[[AGC推理网关：托管边界与实测]]
  - 官方文档｜2026-12-10｜支持｜[Application Gateway for Containers - Inference gateway](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/inference-gateway)｜AGC 团队用两个压小容量的 vLLM 副本验证
- **复核**：2026-12-13 待定——依据：打分插件种类（prefix-cache affinity、queue depth、KV cache utilization、active requests）与饱和检测由 Learn"Endpoint picker implementations"表确认；权重、阈值和测试结果来自 AGC 团队 preview 测试（Inference Extension v1.4.0，拆分之前），非作者本人实测，公开文档未列

> 测试做法：两个刻意压小容量的 vLLM 副本（`--max-num-seqs 4`、`--gpu-memory-utilization 0.15`，A10），在容器里直接往其中一个灌请求、不经 EPP，再从网关发探测请求。热 Pod 运行 4 个、KV cache 20%、排队 16，冷 Pod 全 0；饱和阈值为排队数 > 1 或 KV cache > 50%，max-score-picker 每次都选冷 Pod。EPP 约每 15 秒抓一次模型服务指标。"同一会话发回持有 KV cache 的副本"这条在 AGC 上不能当成已验证能力写进方案，见 [[prefix-caching]]。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6fc8367c
