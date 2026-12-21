---
title: "同一对硬件可以同时给出 1.9× 与 104× 两套不矛盾的数字——它们是吞吐—延迟曲线上不同工作点的读数"
id: throughput-latency-operating-point-c01
tags:
  - wiki
  - claim
---

### Claim: 同一对硬件可以同时给出 1.9× 与 104× 两套不矛盾的数字——它们是吞吐—延迟曲线上不同工作点的读数
- **ID**：throughput-latency-operating-point-c01
- **关于**：[[throughput-latency-operating-point]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-04
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 matched TBT（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 峰值 mixed TPS/kW（1.5~1.9×）=极限产能；最低 TBT（2.7~4.1×）=单用户最快解码；matched TBT 下的吞吐（53~104×）=把对手最快单用户速度设为共同约束后比较仍能承载的并发量。餐厅类比：104× 不是"上菜快 104 倍"而是"相同上菜速度下能服务的顾客数差 104 倍"。详版 Claim 归口 [[ai-inference-asic]] 与 [[hybrid-inference-framework-selection]]（08-30 注入）。
