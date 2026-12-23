---
title: "benchmark 解读先辨工作点——峰值吞吐、最低 TBT、matched TBT 三读数各有语境"
id: hybrid-inference-framework-selection-c03
tags:
  - wiki
  - claim
---

### Claim: benchmark 解读先辨工作点——峰值吞吐、最低 TBT、matched TBT 三读数各有语境
- **ID**：hybrid-inference-framework-selection-c03
- **关于**：[[hybrid-inference-framework-selection]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-08-30
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-26｜支持｜[[OpenAI-Jalapeño推理芯片解读]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 工作点 / matched TBT / Jalapeño（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章；方法论不随产品版本变化

> 推理性能选型读 benchmark 时的可复用方法论（Jalapeño vs GB300 实例）：同一对硬件/框架能同时给出 1.9× 和 104× 两套数字而不矛盾，因为它们是**吞吐—延迟曲线上不同工作点**的读数——峰值 mixed TPS/kW 描述极限产能、最低 TBT 描述单用户最快解码、matched TBT 下的吞吐描述"相同响应速度约束下的并发承载"（后者对交互式 serving 选型最相关，但绝不能读成整体性能倍数）。mixed TPS 口径含输入+输出 token 总量、除以标称功耗，非单用户输出速度。该方法同样适用于 vLLM/SGLang 等框架对比：先问测的是曲线上哪个点、功耗/并发口径是什么，再比数字。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3ff4baa7
