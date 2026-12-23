---
title: "按负载选副本的收益在尾部——AGC preview benchmark 中 EPP 路由的 p95 首 token 时间比 Service 轮询低 54%，中位数只低 4%，吞吐持平；这是 3B 小模型、3 张 A10、最高 15 req/s、共 90 秒的低负载测试，测到的主要是避开忙副本，不是前缀缓存亲和"
id: inference-routing-c08
tags:
  - wiki
  - claim
---

### Claim: 按负载选副本的收益在尾部——AGC preview benchmark 中 EPP 路由的 p95 首 token 时间比 Service 轮询低 54%，中位数只低 4%，吞吐持平；这是 3B 小模型、3 张 A10、最高 15 req/s、共 90 秒的低负载测试，测到的主要是避开忙副本，不是前缀缓存亲和
- **ID**：inference-routing-c08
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
  - 官方文档｜2026-12-10｜支持｜[Gateway API Inference Extension: Benchmark](https://gateway-api-inference-extension.sigs.k8s.io/performance/benchmark/)｜官方 benchmark
- **复核**：2026-12-13 待定——依据：转引 AGC 团队 preview 数据（inference-perf；Qwen2.5-3B-Instruct、vLLM、3 台 NV36ads_A10_v5、5/10/15 req/s 各 30 秒、两种路由各 900 请求），非作者实测，未公开发布；未写明 EPP 启用了哪些 scorer

> TTFT 中位数 69.9ms 对 73.0ms，p95 94.8ms 对 205.9ms：轮询不看负载，总有请求排到正忙的 Pod 后面，EPP 绕开了这部分排队。整体请求延迟各分位低 7%~8%，每输出 token 时间 p99 低 28%；每秒 token 数只差 0.3%——GPU 总算力没变，路由只是把活分得更均匀；两边各 4 个失败，都是输入超过 `max-model-len`，与路由无关。至少说明多出 EPP 这一跳没有让延迟变差。负载更高、上下文更长、多轮共享前缀多的场景，这组数据回答不了；读数方法见 [[throughput-latency-operating-point]]。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.5→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1bc53129
