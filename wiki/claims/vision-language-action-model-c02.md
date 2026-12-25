---
title: "π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）"
id: vision-language-action-model-c02
tags:
  - wiki
  - claim
---

### Claim: π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）
- **ID**：vision-language-action-model-c02
- **关于**：[[vision-language-action-model]]、[[diffusion-model]]
- **关于关系**：[[diffusion-model]] `grounds` [[vision-language-action-model]]
- **来源**：[[VLA系列04：π0、FAST与Hi-Robot]]、[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **最近核实**：2026-09-21
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-21｜支持｜[[VLA系列04：π0、FAST与Hi-Robot]]
  - 推断｜2026-09-21｜支持｜[[VLA系列05：π0.5与实时分块]]
  - 实验论文｜2026-09-21｜支持｜[π0: A Vision-Language-Action Flow Model for General Robot Control](https://www.physicalintelligence.company/download/pi0.pdf)｜论文原文

> 官方论文核对后的精确表述：π0 两组专家权重（VLM 3B + 动作专家 300M 刻意做小）通过共享 self-attention 交互（非固定拼接+MLP——那是带噪动作与 flow timestep 的输入适配器；也非稀疏 MoE——按模态静态分配权重，无 learned router）；整块动作（H=50）经多步 flow matching 数值积分**联合**生成，与 π0-FAST 的自回归解码相对。Knowledge Insulation 的解法：梯度隔离 + 双目标单阶段协同训练——训练吃自回归的快、部署吃流匹配的快。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、实验论文/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 12070bd2
- 2026-12-25 14:23｜/edge-claims｜关于 vision-language-action-model→vision-language-action-model、diffusion-…；关于关系 （无）→diffusion-model `grounds` vision-langua…｜不变｜边 Claim 归位：π0 用流匹配整块生成动作（2026-12-25 第三轮，用户确认准则）｜校验 53b59675
