---
title: "度量口径即立场——per-kW vs per-chip、峰时 vs 谷时，读任何厂商数字前先确认分母"
id: throughput-latency-operating-point-c03
tags:
  - wiki
  - claim
---

### Claim: 度量口径即立场——per-kW vs per-chip、峰时 vs 谷时，读任何厂商数字前先确认分母
- **ID**：throughput-latency-operating-point-c03
- **关于**：[[throughput-latency-operating-point]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]、[[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-04
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 matched TBT（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> OpenAI 主张 per-kW（电力是数据中心第一约束——合理叙事，但 700W vs 1400W 的功耗口径贡献了一半账面优势）；DeepSeek 用峰谷分时把"什么时段"变成价格分母。口径选择既是工程叙事也是营销框架，两次实践中口径还原都改变了直接读数的结论方向。
