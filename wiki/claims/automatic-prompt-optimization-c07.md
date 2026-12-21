---
title: "评估信号消费强度沿 APO→SFT→RL 阶梯逐级升高——前置评估投资越发不可省略"
id: automatic-prompt-optimization-c07
tags:
  - wiki
  - claim
---

### Claim: 评估信号消费强度沿 APO→SFT→RL 阶梯逐级升高——前置评估投资越发不可省略
- **ID**：automatic-prompt-optimization-c07
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Evaluator reward 阶梯

> 同一份评估信号在三级阶梯上的消费强度不同：APO 只用它排序候选（`sorted()[:beam_width]`，错了下轮还能纠正）；SFT/RAFT 用它筛数据造标签（错误一次性固化进权重）；RL 把它当逐步梯度信号（错误被反复放大成系统性偏移）。级别越高，评估噪声与偏差的代价越不可逆——所以"先把 judge 做稳"（rubric 锚点、多次采样、盲选校准）的前置投资随阶梯升级从"划算"变成"必须"。这把本页"真正瓶颈是 reward 设计 + 评估噪声"的教训沿阶梯做了梯度化：地基打一次，三层共用。
