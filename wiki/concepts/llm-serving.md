---
title: "LLM Serving"
created: "2026-11-16"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - inference
  - llm-serving
  - vllm
  - sglang
aliases:
  - "LLM 推理服务"
  - "推理服务"
  - "Inference Serving"
  - "推理引擎"
  - "vLLM"
  - "SGLang"
related:
  - "[[prefix-caching]]"
  - "[[hybrid-linear-attention-architecture]]"
  - "[[hybrid-inference-framework-selection]]"
  - "[[throughput-latency-operating-point]]"
  - "[[ai-inference-asic]]"
  - "[[model-routing]]"
  - "[[cost-per-task]]"
  - "[[agent-runtime]]"
  - "[[ai-gateway]]"
  - "[[inference-routing]]"
---

# LLM Serving（LLM 推理服务）

## 摘要

LLM 推理服务回答"一个模型怎么以可接受的延迟和成本被大量调用"。按从下到上的顺序可以分成五层，每一层在 wiki 里各有归口：

- **模型架构**：注意力怎么存记忆，决定了缓存长什么样——全注意力的 KV 随长度增长，线性注意力与 Mamba 类是固定大小的循环状态，Hybrid 两者交错（[[hybrid-linear-attention-architecture]]）
- **单机推理引擎**：vLLM、SGLang、llama.cpp 负责批处理、显存与 KV 管理、前缀复用；引擎怎么选见 [[hybrid-inference-framework-selection]]
- **分布式编排**：Dynamo 这类控制面在多副本、多节点之上做 KV 感知路由、优先级调度、Prefill / Decode 分离（[[prefix-caching]] 的编排层一条）
- **托管 API**：prompt caching 的命中价与写入计费、缓存放在哪台机器上（[[prefix-caching]]）
- **硬件**：推理 ASIC、能效与芯片的联合设计（[[ai-inference-asic]]）

贯穿五层的是缓存，判断各层优化效果的方法是先定工作点与分母（[[throughput-latency-operating-point]]），最终要比的是每成功任务成本（[[cost-per-task]]）。在 agent runtime 里，这一整层位于模型网关后面：网关负责认会话、转协议、限流，推理服务负责把 token 算出来（[[ai-gateway]]）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[llm-serving-c01]] 推理成本按五层归因——架构定长期价格下限，引擎与系统定可售吞吐，编排守住缓存命中，API 定计费口径，硬件定能效；理论 FLOPs 降低要穿过引擎与系统层才会变成账单降价（0.7 · active）
- [[llm-serving-c02]] 缓存是贯穿五层的主线——架构决定缓存的形状，引擎决定能不能跨请求复用，编排决定请求能不能落到持有缓存的机器上，API 决定命中怎么计费；任何一层断掉，命中率都会掉到零（0.75 · active）
- [[llm-serving-c03]] 服务架构在往"拆开"走——控制面与引擎分层、Prefill 与 Decode（以及多模态 Encode）拆成独立工作池分别扩缩容；推动它的是 agent 负载：长上下文、多轮复用、前后台请求并行（0.65 · active）
- [[llm-serving-c04]] 引擎选型要带日期、带负载形态——按部署规模分档，Hybrid 与 agent 这类前缀复用重的负载 SGLang 先发；读 benchmark 先辨工作点和分母，最后落到每成功任务成本（0.7 · active）

**也关于本页的 Claim**（主页面在别处）

- [[hybrid-inference-framework-selection-c01]] 框架按部署规模选型——llama.cpp/SGLang/vLLM 三档（0.8 · active）
- [[hybrid-inference-framework-selection-c02]] SGLang 领先是设计基因（prefix-centric）而非团队速度（0.75 · active）
- [[hybrid-inference-framework-selection-c05]] GLM-5.3-Flash 基于 SGLang 的专用引擎 + EPD 分离架构——"SGLang 基因领先"获生产级强续证（0.9 · active）

**说明本页关联的 Claim**

- [[cost-per-task]] `uses` 本页：[[llm-serving-c04]]
- [[hybrid-inference-framework-selection]] `part-of` 本页：[[hybrid-inference-framework-selection-c01]]、[[llm-serving-c04]]
- 本页 `grounds` [[cost-per-task]]：[[llm-serving-c04]]
- 本页 `part-of` [[hybrid-inference-framework-selection]]：[[hybrid-inference-framework-selection-c01]]、[[llm-serving-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-13：推理路由独立建页 [[inference-routing]]，"Inference Routing 是两层路由"一条原文搬过去；本页按伞形页约定只留跨层判断。
- 2026-11-16：层级缺口检查发现推理服务相关的四页（[[prefix-caching]]、[[hybrid-linear-attention-architecture]]、[[throughput-latency-operating-point]]、[[hybrid-inference-framework-selection]]）平铺、没有共同的上层概念，补建本伞形页。各页 Claim 不搬动，本页只放跨层判断；引擎名 vLLM、SGLang 作别名，不单独建页。

## 关联概念

- [[hybrid-linear-attention-architecture]] — `part-of` 模型架构层：注意力怎么存记忆
- [[prefix-caching]] — `part-of` 贯穿引擎、编排、API 三层的缓存机制
- [[hybrid-inference-framework-selection]] — `part-of` 单机推理引擎的选型
- [[throughput-latency-operating-point]] — `uses` 读各层性能数字的方法
- [[ai-inference-asic]] — `part-of` 硬件层
- [[model-routing]] — `constrains` 缓存不跨模型共享，限制了上层的路由粒度
- [[cost-per-task]] — `grounds` 最终比的是每成功任务成本
- [[agent-runtime]] — `contrasts` runtime 里的模型网关在前，推理服务在网关后面
- [[ai-gateway]] — `contrasts` 网关认会话与限流，推理服务负责生成
- [[inference-routing]] — `part-of` 子项：多副本之间按负载与缓存选落点的入口一层（InferencePool + EPP）

## 来源日记

- [[agentgateway的定位与扩展机制]] — Inference Routing 作为 ext_proc 扩展的完整例子（Claim 已移至 [[inference-routing]]）
- [[线性注意力时代的推理架构之一：Hybrid架构]] / [[线性注意力时代的推理架构之二：Prefix-Caching]] / [[线性注意力时代的推理架构之三：vLLM与SGLang]] — 架构、缓存失效、引擎现状
- [[SGLang与vLLM的基因之争]] — token-centric 与 prefix-centric
- [[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]] — 六层降本与每成功任务成本
- [[Scaling-Agentic-AI-with-NVIDIA-Dynamo-on-Azure]] — 控制面与引擎分层、agent 负载下的编排
- [[OpenAI-Jalapeño推理芯片解读]] — 硬件层与工作点读数
