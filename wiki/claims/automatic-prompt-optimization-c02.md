---
title: "文本梯度 = Critic 写、Editor 改，因 prompt 离散不可微而借 LLM 模拟方向信号"
id: automatic-prompt-optimization-c02
tags:
  - wiki
  - claim
---

### Claim: 文本梯度 = Critic 写、Editor 改，因 prompt 离散不可微而借 LLM 模拟方向信号
- **ID**：automatic-prompt-optimization-c02
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[Agent-Lightning系列04补充：APO算法深解]]
- **首次出现**：2026-06-25
- **最近更新**：2026-06-25
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：文本梯度

> 一轮 APO 迭代有四个角色接力，对应神经网络训练：**Evaluator/Judge**（grader 的 model，给数值分，类比判分老师）→ **Critic/Teacher**（gradient_model，看低分轨迹写文本梯度＝自然语言诊断，类比写评语的导师）→ **Editor**（apply_edit_model，按批评改写出新候选，类比按评语改作文）→ **Beam Search**（无模型纯算法，选 top-k）。关键区分：Judge 给"分数"（标量）、Critic 给"方向"（文本），常被混为一谈。Critic 和 Editor 故意分两个模型：Critic 要强推理（诊断难，用更强模型）、Editor 只需会改写（机械，用便宜模型），分离后还能独立约束两个 prompt 注入点。文本梯度的优势是不仅说"错了"还说"为什么错、具体怎么改"——代价是每步都调强模型，比数值梯度贵几个数量级，所以才需要有预算约束的 beam search 控爆炸。
