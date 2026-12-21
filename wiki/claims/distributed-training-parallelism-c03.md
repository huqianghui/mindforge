---
title: "FSDP 多卡是\"提效的副本\"，TP/PP 多卡是\"否则算不了的协作\""
id: distributed-training-parallelism-c03
tags:
  - wiki
  - claim
---

### Claim: FSDP 多卡是"提效的副本"，TP/PP 多卡是"否则算不了的协作"
- **ID**：distributed-training-parallelism-c03
- **关于**：[[distributed-training-parallelism]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：FSDP 副本 TP/PP 协作

> FSDP 下每卡逻辑上都能跑完整模型，多卡动机是提效（显存分片到 1/N、吞吐撑 batch 1024/2048、算力压 wall-clock 到 1/N），卡间互为副本各喂不同数据、最后同步梯度——去掉冗余卡仍能跑只是更慢。TP/PP 多卡是"否则根本算不了"（单卡放不下一层/一次计算），卡间协同组成一个模型缺一不可。这条区别是 FSDP 归属"数据并行家族"而非"模型并行家族"的判定依据。切换边界：只要单卡还能逐层跑完一次前向/反向 FSDP 就够用；一旦连单层都放不下，才必须上 TP/PP。
