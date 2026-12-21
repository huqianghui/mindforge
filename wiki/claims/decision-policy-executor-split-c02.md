---
title: "与轻量 LLM 路由器的八维区别——封闭选项构造上不越界、confidence 是训练目标、单次前向亚秒、输入极低输出免费；代价是无理由、无推理、数据出租户"
id: decision-policy-executor-split-c02
tags:
  - wiki
  - claim
---

### Claim: 与轻量 LLM 路由器的八维区别——封闭选项构造上不越界、confidence 是训练目标、单次前向亚秒、输入极低输出免费；代价是无理由、无推理、数据出租户
- **ID**：decision-policy-executor-split-c02
- **关于**：[[decision-policy-executor-split]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.7
- **状态**：active

> 轻量 LLM（如 Luna）读上下文输出模型名：生成文本或 JSON 要解析校验、可能输出不在候选里的名字；可以让它写一个置信数但 RLHF 训练的模型没被训练成让这个数与正确率对应；自回归秒级（受控对照里同类单步判断 Astra 2~3 秒）；按输入输出 token 计费；能给理由便于调试；可思维链处理模糊长任务更稳；与执行模型同 Azure 资源数据不出租户；同家族给自家排序可能有偏。Jev：封闭分布不越界、confidence 是 RLCD 训练目标（仍需在自己任务上校准）、0.2~0.5 秒、输入 $0.042/M 输出免费、不给理由、一次前向不做复杂推理、近期文字发往 TypeSafe 需评估数据边界、第三方判别器。两者可叠：Jev 做每次任务开始的快判，仅在返回 uncertain 且任务被判 demanding 时才让 LLM 读更长上下文二次判断——当前实现未做。
