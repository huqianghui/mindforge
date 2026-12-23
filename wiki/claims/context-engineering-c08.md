---
title: "上下文压缩是否有损，取决于任务状态存在哪里——进度已经落在外部环境里的任务几乎无损，状态只在上下文里的任务越压越差，而且压缩不只会漏信息，还会改写信息"
id: context-engineering-c08
tags:
  - wiki
  - claim
---

### Claim: 上下文压缩是否有损，取决于任务状态存在哪里——进度已经落在外部环境里的任务几乎无损，状态只在上下文里的任务越压越差，而且压缩不只会漏信息，还会改写信息
- **ID**：context-engineering-c08
- **关于**：[[context-engineering]]
- **来源**：[CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.25673)、[You don't need long context](https://arxiv.org/abs/2611.05306)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-23｜支持｜[CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.25673)｜待确认是否读过全文
  - 实验论文｜2026-11-23｜支持｜[You don't need long context](https://arxiv.org/abs/2611.05306)｜待确认是否读过全文

> CompAct-Bench 从 200 条压缩前三次都能做对的成功轨迹出发，在执行到 25%、50%、75% 处插入压缩边界，让 12 个前沿模型各自压缩前面的上下文，再由同一个执行器从对应的环境状态接着做。压缩后平均准确率掉到 56.7%，最好的 Claude Opus 5 也只有 68.5%。损失不均匀：搜索类（BrowseComp）随边界后移从 52.9% 降到 42.6%、34.6%，编码类（SWE-bench）反而从 64.0% 升到 72.7%、86.1%——编码的进度已经写进代码仓库，仓库充当了外部记忆，压缩丢的是历史而不是状态；搜索的证据只在上下文里。失败有两条路：信息被漏掉时 agent 重复做已做过的事直到预算耗尽；信息被改写（把待定的证据写成结论、把已有的进展弄丢）时 agent 提前结束。另一篇 You don't need long context 的结论是频繁压缩几乎不掉精度，甚至每做一个动作就压一次，Claude Opus 4.5 在 SWE-bench Verified 上持平、Terminal-Bench 上高 4.6 个百分点，GPT 5.6 Sol 分别低 2.0 和 3.3 个百分点；它测的正是状态落在环境里的软件工程类任务，所以和 CompAct-Bench 不矛盾。该文还给出压缩的动机：开源前沿模型上越靠后的 token 生成越贵，最多差 7 倍。两篇都是外部论文结论，没有在自己的 harness 上复测。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、实验论文/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 62747356
