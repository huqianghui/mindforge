---
title: "flow matching 已成具身域跨线路共同底座；Cosmos 双轨是\"表示连续还是离散决定生成机制\"的受控对照"
id: diffusion-model-c03
tags:
  - wiki
  - claim
---

### Claim: flow matching 已成具身域跨线路共同底座；Cosmos 双轨是"表示连续还是离散决定生成机制"的受控对照
- **ID**：diffusion-model-c03
- **关于**：[[diffusion-model]]
- **来源**：[[世界模型系列05：像素路线与Cosmos]]、[[VLA系列04：π0、FAST与Hi-Robot]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 跨线路实例：π0 动作专家（10 步积分、300M 刻意做小）、Cosmos Predict 2.5 改用 flow 统一三任务、TRELLIS.2 4B flow-matching 生成器。Cosmos 1.0 双轨：tokenizer 是分岔点——CV8x8x8 连续潜变量→扩散（画质上限）、DV8x16x16 FSQ 离散→自回归（低延迟、天然继承 LLM 全套基建 KV cache/投机解码），Enhancer 互补、自回归轨最终借扩散之手交付，2.5 收敛到 flow 统一。扩散 vs 自回归权衡的三个实例：动作（π0 vs FAST）、视频（Cosmos 双轨）、训练-部署（KI/π0.5"训练吃自回归的快、部署吃流匹配的快"）。
