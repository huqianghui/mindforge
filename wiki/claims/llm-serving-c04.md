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
- **关于关系**：[[hybrid-inference-framework-selection]] `belongs-to` [[llm-serving]]；[[llm-serving]] `grounds` [[cost-per-task]]；[[cost-per-task]] `uses` [[llm-serving]]
- **来源**：[[SGLang与vLLM的基因之争]]、[[线性注意力时代的推理架构系列03：vLLM与SGLang]]、[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[SGLang与vLLM的基因之争]]
  - 推断｜2026-11-16｜支持｜[[线性注意力时代的推理架构系列03：vLLM与SGLang]]
  - 推断｜2026-11-16｜支持｜[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]

> 选型的具体分档（llama.cpp / SGLang / vLLM）与"SGLang 领先是设计基因"的论证在 [[hybrid-inference-framework-selection]]；这里补的是选型要带的两个前提。一是日期：SGLang 在 Hybrid 上的领先是先发优势与时间窗口，不是永久护城河，vLLM 在追（跟踪 Hybrid 前缀缓存的 tracking issue），所以选型结论要写明是哪个时间点的快照。二是读数：同一套硬件能同时给出 1.9× 与 104× 两个不矛盾的数，它们是吞吐—延迟曲线上不同工作点的读数；per-kW 与 per-chip、峰时与谷时是不同分母（[[throughput-latency-operating-point]]）。最后的口径是每成功任务成本——便宜模型重试三次就可能比一次做对的贵模型更贵（[[cost-per-task]]）。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e12a3d3b
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜关于关系 hybrid-inference-framework-selection `p…→hybrid-inference-framework-selection `b…｜不变｜关于关系随边改为 belongs-to｜校验 7b9344f8
