---
title: "FSDP 切的是\"存储\"，TP/PP 切的是\"计算\"——这是数据并行与模型并行的分野"
id: distributed-training-parallelism-c01
tags:
  - wiki
  - claim
---

### Claim: FSDP 切的是"存储"，TP/PP 切的是"计算"——这是数据并行与模型并行的分野
- **ID**：distributed-training-parallelism-c01
- **关于**：[[distributed-training-parallelism]]
- **来源**：[[Slime与VERL架构对比]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-29｜支持｜[[Slime与VERL架构对比]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：FSDP TP PP

> FSDP（Fully Sharded Data Parallel）本质仍是数据并行（DP）+ 参数分片，没有 TP 也没有 PP。以 `y=xW` 为例：TP（切计算）把 W 按列切成 W1|W2，GPU0 只算 y1=xW1、GPU1 只算 y2=xW2 再拼回，每张卡只完成一半矩阵乘；FSDP（切存储）平时各存半个 W 省显存，真要算时先 all-gather 把完整 W 临时拼到每张卡、各自独立算出完整 y（喂不同数据批），算完立即释放。一句话：TP 让多卡"合作完成一次计算"，FSDP 让每卡"独立完成全部计算、只是平时不囤全部参数"。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bf5da86f
