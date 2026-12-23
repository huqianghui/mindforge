---
title: "压缩照做、另存一份只追加的完整日志、需要细节时 grep 回来——比纯摘要和观察遮蔽准确得多，token 开销多数情况下接近"
id: context-engineering-c09
tags:
  - wiki
  - claim
---

### Claim: 压缩照做、另存一份只追加的完整日志、需要细节时 grep 回来——比纯摘要和观察遮蔽准确得多，token 开销多数情况下接近
- **ID**：context-engineering-c09
- **关于**：[[context-engineering]]
- **来源**：[Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-23｜支持｜[Forget Freely, Grep Later: Lossless, Index-Free Memory for Long-Horizon LLM Agents](https://arxiv.org/abs/2611.25123)｜待确认是否读过全文
- **支持**：[[context-engineering-c08]] — 不删原件、只换工作集，缓解压缩改写信息的问题

> GrepMem 把有损的上下文摘要和无损的轨迹日志配在一起：日志是 agent 全部历史的纯文本、只追加，agent 只多一个 `grep_history` 工具按正则取回细节，不需要 embedding、检索索引或额外模型。用强化学习在五种上下文管理策略下训练 Qwen3.5-9B 对比：ContextBench 上准确率 95%~97%，SUPO 式摘要和观察遮蔽最多 21%；BCP-Multi 上比 SUPO 高 8.8 个百分点、比 MemGPT 高 7.0。token 开销：比 SUPO 在 BCP-Multi 多 6%、ContextBench 多 19%，只有 MemGPT 的 29%；例外是 AMA-Bench stream，token 是 SUPO 的 2.3 倍、每条轨迹调 grep 约 19 次，准确率只略高。优势最大的场景是"上下文窗口之外的精确细节后面还要用"。证据是一篇论文、一个 9B 模型，置信度留在 0.6；它和上一条一起说明，压缩的问题可以用"不删原件、只换工作集"来缓解，这与 [[claude-code-memory-system]] 里"压缩后哪些指令从磁盘重新注入"是同一个思路。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 307af8ba
