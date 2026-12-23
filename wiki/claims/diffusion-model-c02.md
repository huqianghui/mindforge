---
title: "扩散与 flow matching 是同一框架的两种参数化——谱系 DDPM → score-based SDE → flow matching，直线路径换来步数优势与确定性复现"
id: diffusion-model-c02
tags:
  - wiki
  - claim
---

### Claim: 扩散与 flow matching 是同一框架的两种参数化——谱系 DDPM → score-based SDE → flow matching，直线路径换来步数优势与确定性复现
- **ID**：diffusion-model-c02
- **关于**：[[diffusion-model]]
- **来源**：[[VLA系列03：扩散模型基础]]
- **首次出现**：2026-09-18
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-18｜支持｜[[VLA系列03：扩散模型基础]]

> 三步谱系在 probability flow ODE/DDIM 处汇合；对照维度：路径（曲线 vs 直线）、预测目标（噪声/score vs 速度场）、采样（随机 vs 确定性）。直线路径步数少（π0 十步积分、SD3/Flux 用 rectified flow），确定性采样带来复现优势。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6123de6a
