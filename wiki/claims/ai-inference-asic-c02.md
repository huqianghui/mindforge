---
title: "benchmark 工作点读数法——1.9× 与 104× 不矛盾，它们是吞吐—延迟曲线上不同工作点的读数"
id: ai-inference-asic-c02
tags:
  - wiki
  - claim
---

### Claim: benchmark 工作点读数法——1.9× 与 104× 不矛盾，它们是吞吐—延迟曲线上不同工作点的读数
- **ID**：ai-inference-asic-c02
- **关于**：[[ai-inference-asic]]、[[throughput-latency-operating-point]]
- **关于关系**：[[throughput-latency-operating-point]] `grounds` [[ai-inference-asic]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-08-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：benchmark 工作点 TBT 吞吐延迟；OpenAI 官方稿称详细技术报告数月后发布，数字待核

> 三套指标各有语境：峰值 mixed TPS/kW（1.5~1.9×）=各自开到最大吞吐的极限产能；最低 TBT（2.7~4.1×）=单用户最快解码；**matched TBT 下的吞吐（53~104×）**=把对手的最快单用户速度设为共同约束、比较仍能承载的并发量——GB300 要达到自己的最低延迟必须把并发压到极低，Jalapeño 同约束下仍可满载。餐厅类比：不是"给单个顾客上菜快 104 倍"，而是"相同上菜速度约束下能服务的顾客数差 104 倍"。104× 是有价值但非常特定的服务能力指标，绝不能读成整体性能倍数。官方 Pareto frontier 主张：现有硬件在吞吐与延迟间二选一，Jalapeño 同一架构同时拿到两者。
