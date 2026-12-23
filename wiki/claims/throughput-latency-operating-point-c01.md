---
title: "同一对硬件可以同时给出 1.9× 与 104× 两套不矛盾的数字——它们是吞吐—延迟曲线上不同工作点的读数"
id: throughput-latency-operating-point-c01
tags:
  - wiki
  - claim
---

### Claim: 同一对硬件可以同时给出 1.9× 与 104× 两套不矛盾的数字——它们是吞吐—延迟曲线上不同工作点的读数
- **ID**：throughput-latency-operating-point-c01
- **关于**：[[throughput-latency-operating-point]]、[[ai-inference-asic]]
- **关于关系**：[[throughput-latency-operating-point]] `grounds` [[ai-inference-asic]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-26｜支持｜[[OpenAI-Jalapeño推理芯片解读]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 matched TBT（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 峰值 mixed TPS/kW（1.5~1.9×）=极限产能；最低 TBT（2.7~4.1×）=单用户最快解码；matched TBT 下的吞吐（53~104×）=把对手最快单用户速度设为共同约束后比较仍能承载的并发量。餐厅类比：104× 不是"上菜快 104 倍"而是"相同上菜速度下能服务的顾客数差 104 倍"。详版 Claim 归口 [[ai-inference-asic]] 与 [[hybrid-inference-framework-selection]]（08-30 注入）。

> 2026-12-23 合并重复 Claim：ai-inference-asic-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ca06b23d
- 2026-12-23 12:04｜Claude Code（合并重复）｜关于 [[throughput-latency-operating-point]]→[[throughput-latency-operating-point]]、…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 6868e954
- 2026-12-23 13:02｜Claude Code（合并修复）｜关于关系 （无）→[[throughput-latency-operating-point]] …｜不变｜合并重复时漏并被删条目的「关于关系」，从 git 历史取回补上｜校验 7dbdd789
