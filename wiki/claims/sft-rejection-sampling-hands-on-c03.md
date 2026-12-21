---
title: "当前 demo 用阈值过滤 reward>0，不是固定切 50%"
id: sft-rejection-sampling-hands-on-c03
tags:
  - wiki
  - claim
---

### Claim: 当前 demo 用阈值过滤 reward>0，不是固定切 50%
- **ID**：sft-rejection-sampling-hands-on-c03
- **关于**：[[sft-rejection-sampling-hands-on]]
- **来源**：[[Agent-Lightning系列06：SFT实战]]
- **首次出现**：2026-06-26
- **最近更新**：2026-06-29
- **置信度**：0.8
- **状态**：stale
- **证据类型**：实测经验
- **复核**：2026-11-07 待定——依据：描述的是当时 demo 的实现细节，需对照 agent-lightning 当前源码核查，本轮未查
- **支持**：[[rejection-sampling-finetuning-c03]] — 同一份实跑日志（Keeping 80 with reward greater than 0.0）

> 实跑日志 `Keeping 80 with reward greater than 0.0` 推翻了读源码时「固定切 50%」的推断——当前版本已做阈值过滤，0 分样本不会被凑满比例带进训练集，系列05 担心的污染坑在 demo 里不存在。这是「边搭边写活文档」的价值：实跑直接纠正读码推断。
