---
title: "内核级读数 ≠ 端到端读数；\"相对自己\"的提升 ≠ 可横比的优势——第 2 次实践把方法从硬件对比扩展到架构降本归因"
id: throughput-latency-operating-point-c02
tags:
  - wiki
  - claim
---

### Claim: 内核级读数 ≠ 端到端读数；"相对自己"的提升 ≠ 可横比的优势——第 2 次实践把方法从硬件对比扩展到架构降本归因
- **ID**：throughput-latency-operating-point-c02
- **关于**：[[throughput-latency-operating-point]]
- **来源**：[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-08-31
- **最近更新**：2026-09-04
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 matched TBT（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 六层降本解剖通篇是读数法的第二场景实践：QSA"Prefill 7.6×"是注意力内核级而非 API 端到端；GLM"3 倍端到端"是相对相同硬件初始基线的自我提升；"训练 1/9 FLOPs"是激活 1/3 × token 1/3 的乘积读法；峰谷分时计费（DeepSeek 峰谷 2× 价差）把"何时测"也变成口径变量。方法的适用面由此从"芯片 benchmark"扩展到"架构优化的降价归因"——两个场景共享同一套动作：定位工作点 → 还原口径 → 区分层级 → 换算自身负载。
