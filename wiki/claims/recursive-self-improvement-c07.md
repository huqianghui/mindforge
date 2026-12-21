---
title: "RSI 不必动权重——三层学习位置 × 三层搜索位置的正交坐标，Dream-RSI 是\"在搜索的第三层上做学习的第三层\""
id: recursive-self-improvement-c07
tags:
  - wiki
  - claim
---

### Claim: RSI 不必动权重——三层学习位置 × 三层搜索位置的正交坐标，Dream-RSI 是"在搜索的第三层上做学习的第三层"
- **ID**：recursive-self-improvement-c07
- **关于**：[[recursive-self-improvement]]
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **置信度**：0.6
- **状态**：active

> 递归自我改进（RSI）的成立条件被放宽：不必动权重、甚至不训任何网络——**能改自己的探索策略代码、且能可靠评价改动**即成立。三层学习位置：Model 权重（fine-tuning）/ Skill 技能（SkillOpt）/ Search 搜索策略（Dream-RSI）；三层搜索位置：训练时 RL 真搜索 ✅ / 推理时单轨 CoT 非搜索（是摊销搜索——AlphaZero 类比：训练时 MCTS 搜、推理时策略网络一次前向是摊销产物；软回溯 vs 硬回溯、错误 token 留在 context 继续污染条件分布）/ 推理时外层显式编排 ✅（best-of-N→ToT→Dream-RSI）。这个正交坐标把本页既有的 CL-RL 四篇全景与 LifeSkill hybrid 架构放进更大定位图：技能层用完即消失的问题、参数化路径的成本，都是"学习位置"选择的后果。（论文初读，置信度留低）
