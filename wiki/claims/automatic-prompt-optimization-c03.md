---
title: "APO 选 beam search 的首要理由是评估成本，不是它最优"
id: automatic-prompt-optimization-c03
tags:
  - wiki
  - claim
---

### Claim: APO 选 beam search 的首要理由是评估成本，不是它最优
- **ID**：automatic-prompt-optimization-c03
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[Agent-Lightning系列04补充：APO算法深解]]
- **首次出现**：2026-06-25
- **最近更新**：2026-06-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-25｜支持｜[[Agent-Lightning系列04补充：APO算法深解]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：beam search 评估成本

> 搜索策略谱系都在解"候选树里找最优节点"，区别在每层保留几个：greedy（留 1，易陷局部最优）、BFS（全留，O(b^d) 爆炸）、DFS（深挖一条，无明确终止深度）、beam search（top-k，O(k·b) 可控）、Tree-of-Thought（带 LLM 自评估，更贵）、Self-Consistency（正交降噪，可叠加）。APO 选 beam search 的首要理由是评估太贵——每个候选要在验证集跑大量 rollout，beam_width 把 BFS 的指数爆炸压成线性；又比 greedy（beam_width=1）多留缓冲，对抗评估噪声（同 prompt 打分可摆动 0.2）的 max-over-noise。进阶方向：把"等额评估+max 选择"升级为 bandit（UCB / Successive Rejects）的"自适应预算分配"，是对症"虚高候选"问题的统计学解药。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d1268616
