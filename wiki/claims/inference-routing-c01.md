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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[agentgateway的定位与扩展机制]]
  - 官方文档｜2026-12-28｜支持｜[Gateway API Inference Extension 介绍](https://gateway-api-inference-extension.sigs.k8s.io/)｜请求流程两步：网关选 InferencePool，EPP 选端点；基于 Envoy ext_proc
  - 官方文档｜2026-12-28｜支持｜[AGC inference gateway | Microsoft Learn](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/how-to-inference-gateway)｜EPP 读 vLLM 队列深度与 KV cache 利用率选 Pod
- **复核**：2026-12-28 确认——依据：[Gateway API Inference Extension 介绍](https://gateway-api-inference-extension.sigs.k8s.io/)、[AGC inference gateway | Microsoft Learn](https://learn.microsoft.com/en-us/azure/application-gateway/for-containers/how-to-inference-gateway)

> 普通负载均衡只看连接数或轮询，不知道哪台机器持有这段前缀的缓存、加载了哪个 LoRA；EPP 把这些推理侧状态带进选路，和 [[llm-serving]]"编排层守住缓存命中"一致。（2026-12-13 自 [[llm-serving]] 搬入，原文与置信度不变）


> 2026-12-28 复核补充：v1.6 起 InferencePool API 与 EPP 协议由 Gateway API Inference Extension 定义，功能完整的 EPP 由 llm-d 项目维护，扩展自带的 EPP 只是一致性测试用的参考实现；按 KV cache、LoRA、队列深度选端点现在主要是 llm-d router 的实现。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6c9920d1
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Gateway API Inferenc…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：项目官方文档的请求流程正是"网关先选 InferencePool、再由 EPP 选端点"，EPP 读取 prefix cache、LoRA 与队列/KV 利用率，并基于 Envoy ext_proc。｜校验 0d00e2d6
