---
title: "引擎选型要带日期、带负载形态——按部署规模分档，Hybrid 与 agent 这类前缀复用重的负载 SGLang 先发；读 benchmark 先辨工作点和分母，最后落到每成功任务成本"
id: llm-serving-c04
tags:
  - wiki
  - claim
---

### Claim: 引擎选型要带日期、带负载形态——按部署规模分档，Hybrid 与 agent 这类前缀复用重的负载 SGLang 先发；读 benchmark 先辨工作点和分母，最后落到每成功任务成本
- **ID**：llm-serving-c04
- **关于**：[[llm-serving]]、[[hybrid-inference-framework-selection]]、[[cost-per-task]]
- **关于关系**：[[llm-serving]] `part-of` [[hybrid-inference-framework-selection]]；[[hybrid-inference-framework-selection]] `part-of` [[llm-serving]]；[[llm-serving]] `grounds` [[cost-per-task]]；[[cost-per-task]] `uses` [[llm-serving]]
- **来源**：[[SGLang与vLLM的基因之争]]、[[线性注意力时代的推理架构之三：vLLM与SGLang]]、[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 选型的具体分档（llama.cpp / SGLang / vLLM）与"SGLang 领先是设计基因"的论证在 [[hybrid-inference-framework-selection]]；这里补的是选型要带的两个前提。一是日期：SGLang 在 Hybrid 上的领先是先发优势与时间窗口，不是永久护城河，vLLM 在追（跟踪 Hybrid 前缀缓存的 tracking issue），所以选型结论要写明是哪个时间点的快照。二是读数：同一套硬件能同时给出 1.9× 与 104× 两个不矛盾的数，它们是吞吐—延迟曲线上不同工作点的读数；per-kW 与 per-chip、峰时与谷时是不同分母（[[throughput-latency-operating-point]]）。最后的口径是每成功任务成本——便宜模型重试三次就可能比一次做对的贵模型更贵（[[cost-per-task]]）。
