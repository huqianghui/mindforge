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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[agentgateway的定位与扩展机制]]

> 普通负载均衡只看连接数或轮询，不知道哪台机器持有这段前缀的缓存、加载了哪个 LoRA；EPP 把这些推理侧状态带进选路，和 [[llm-serving]]"编排层守住缓存命中"一致。（2026-12-13 自 [[llm-serving]] 搬入，原文与置信度不变）

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6c9920d1
