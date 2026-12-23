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
- **最近核实**：2026-09-21
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-21｜支持｜[[世界模型系列05：像素路线与Cosmos]]
  - 推断｜2026-09-21｜支持｜[[VLA系列04：π0、FAST与Hi-Robot]]
  - 实验论文｜2026-09-21｜支持｜[Cosmos World Foundation Model Platform for Physical AI（arXiv 2501.03575）](https://arxiv.org/abs/2501.03575)｜论文原文
  - 实验论文｜2026-09-21｜支持｜[π0: A Vision-Language-Action Flow Model for General Robot Control](https://www.physicalintelligence.company/download/pi0.pdf)｜论文原文

> 跨线路实例：π0 动作专家（10 步积分、300M 刻意做小）、Cosmos Predict 2.5 改用 flow 统一三任务、TRELLIS.2 4B flow-matching 生成器。Cosmos 1.0 双轨：tokenizer 是分岔点——CV8x8x8 连续潜变量→扩散（画质上限）、DV8x16x16 FSQ 离散→自回归（低延迟、天然继承 LLM 全套基建 KV cache/投机解码），Enhancer 互补、自回归轨最终借扩散之手交付，2.5 收敛到 flow 统一。扩散 vs 自回归权衡的三个实例：动作（π0 vs FAST）、视频（Cosmos 双轨）、训练-部署（KI/π0.5"训练吃自回归的快、部署吃流匹配的快"）。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、实验论文/支持、实验论文/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 18501c03
