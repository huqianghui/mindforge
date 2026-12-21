---
title: "π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）"
id: vision-language-action-model-c02
tags:
  - wiki
  - claim
---

### Claim: π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）
- **ID**：vision-language-action-model-c02
- **关于**：[[vision-language-action-model]]
- **来源**：[[VLA系列04：π0、FAST与Hi-Robot]]、[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> 官方论文核对后的精确表述：π0 两组专家权重（VLM 3B + 动作专家 300M 刻意做小）通过共享 self-attention 交互（非固定拼接+MLP——那是带噪动作与 flow timestep 的输入适配器；也非稀疏 MoE——按模态静态分配权重，无 learned router）；整块动作（H=50）经多步 flow matching 数值积分**联合**生成，与 π0-FAST 的自回归解码相对。Knowledge Insulation 的解法：梯度隔离 + 双目标单阶段协同训练——训练吃自回归的快、部署吃流匹配的快。
