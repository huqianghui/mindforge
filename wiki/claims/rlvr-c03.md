---
title: "目标本身就能当监督信号——CodingDINO 不需要标准答案代码，reward 只看执行是否成功与渲染是否像目标；硬规则是失败一律 0 分"
id: rlvr-c03
tags:
  - wiki
  - claim
---

### Claim: 目标本身就能当监督信号——CodingDINO 不需要标准答案代码，reward 只看执行是否成功与渲染是否像目标；硬规则是失败一律 0 分
- **ID**：rlvr-c03
- **关于**：[[rlvr]]
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.8
- **状态**：active
- **证据类型**：实验论文

> 2026-12-18 打开论文 HTML 版核对（[arXiv 2611.40817 v2](https://arxiv.org/html/2611.40817v2) §7.3 与训练设置）：对每对目标图与渲染图，冻结的 DINOv2-L 与 DINOv3-L/16 编码整帧，取最后一层 CLS token 的余弦相似度；Three.js 与 Blender 另用 Depth Anything V2 Small 估相对深度，归一化后比一致性；GRPO 对每个目标比较 8 条 rollout，执行失败的 episode 以 0 分进入组内比较。基座 Qwen3.8-27B，先用 DeepSeek-V4.1-Flash 生成并验证过的轨迹做 SFT，再做多轮 agentic RL。这是 RLVR 在感知型任务上的一个完整公开样本：验证器是"执行器 + 冻结的视觉编码器"，不是规则或单测。
