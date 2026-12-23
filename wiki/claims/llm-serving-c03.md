---
title: "服务架构在往\"拆开\"走——控制面与引擎分层、Prefill 与 Decode（以及多模态 Encode）拆成独立工作池分别扩缩容；推动它的是 agent 负载：长上下文、多轮复用、前后台请求并行"
id: llm-serving-c03
tags:
  - wiki
  - claim
---

### Claim: 服务架构在往"拆开"走——控制面与引擎分层、Prefill 与 Decode（以及多模态 Encode）拆成独立工作池分别扩缩容；推动它的是 agent 负载：长上下文、多轮复用、前后台请求并行
- **ID**：llm-serving-c03
- **关于**：[[llm-serving]]
- **来源**：[[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]]、[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]]
  - 推断｜2026-11-16｜支持｜[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]

> 两个"拆"：一是分层——Dynamo 作控制面调度请求、分配 GPU、管理 KV，vLLM / SGLang 作单机数据面；二是分阶段——Prefill（吃长输入、算力密集）与 Decode（逐 token、带宽密集）资源画像不同，混在一个池里会互相干扰，GLM-5.3-Flash 进一步把多模态 Encode 单独拆出（EPD）。agent 负载让拆分更必要：多轮对话的 KV 巨大且要跨轮复用、一次任务串联多轮推理、实时对话与后台批处理同时存在且优先级不同。拆分的代价是 KV 要在池之间搬运，所以路由和缓存管理成了编排层的核心（agent hints、KV 感知路由、pinning）。来自厂商材料与模型发布说明，本库未自建验证。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 73edcc6e
