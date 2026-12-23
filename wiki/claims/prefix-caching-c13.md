---
title: "agent 负载下前缀缓存要靠编排层守住——Dynamo 这类分布式编排按会话把请求送到持有 KV 的 worker、按优先级排队、把关键前缀钉住不被 LRU 驱逐；agent 侧要随请求带上延迟敏感度、预估输出长度与缓存控制提示"
id: prefix-caching-c13
tags:
  - wiki
  - claim
---

### Claim: agent 负载下前缀缓存要靠编排层守住——Dynamo 这类分布式编排按会话把请求送到持有 KV 的 worker、按优先级排队、把关键前缀钉住不被 LRU 驱逐；agent 侧要随请求带上延迟敏感度、预估输出长度与缓存控制提示
- **ID**：prefix-caching-c13
- **关于**：[[prefix-caching]]、[[inference-routing]]
- **关于关系**：[[inference-routing]] `uses` [[prefix-caching]]
- **来源**：[[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]]
- **首次出现**：2026-05-13
- **最近更新**：2026-12-13
- **最近核实**：2026-05-13
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-05-13｜支持｜[[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]]｜厂商发布材料的整理，原文链接缺
  - 推断｜2026-12-13｜限定｜作者判断｜AKS 上经 Gateway API Inference Extension 嵌入 KV 路由只有厂商材料，AGC 上无验证数据
- **适用范围**：2026-12-13 补——"在 AKS 上经 Gateway API Inference Extension 嵌入 KV 路由"目前只有厂商材料；AGC 推理网关 preview 的测试计划没有排前缀缓存命中，按会话发回持有 KV 的副本在 AGC 上没有验证数据，见 [[inference-routing]]

> 分层：Dynamo 是分布式推理的控制面（调度请求、分配 GPU、管理 KV），vLLM / SGLang 是单机数据面（生成 token、批处理、显存）。agent 负载的特征是多轮长上下文、一次任务串联多轮推理、前后台任务并行、要求 TTFT 低——单机引擎的前缀缓存在多副本下会被打散，路由不认会话就命中不了。Dynamo 1.0 的对应机制：请求携带 agent hints（延迟敏感度、预估输出长度、缓存控制）；KV 感知 + 优先级路由（共享前缀的请求送同一节点、实时对话优先、后台批处理延后）；KV pinning（关键块常驻，显存不够先迁到 CPU 内存而不是删）；按会话 ID 路由到持有对应 KV 的 worker；节点故障时迁移未完成请求。在 AKS 上经 Gateway API Inference Extension 把 KV 路由插件嵌进端点选择。来自厂商发布材料的整理，未实测。与 Foundry 托管缓存"只有路由到恰好持有条目的机器才命中"是同一个约束的两面：托管侧不可控，自托管侧要靠编排层解决。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、推断/限定｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 af935974
