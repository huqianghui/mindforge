---
title: "VLA 选型看场景而非排名——GR00T/π0/OpenVLA 定位本质不同"
id: vision-language-action-model-c07
tags:
  - wiki
  - claim
---

### Claim: VLA 选型看场景而非排名——GR00T/π0/OpenVLA 定位本质不同
- **ID**：vision-language-action-model-c07
- **关于**：[[vision-language-action-model]]
- **来源**：[[落地实践系列03：分层选型决策]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-20｜支持｜[[落地实践系列03：分层选型决策]]

> 人形/Isaac 生态/快速 POC 选 GR00T N1.7（cross-embodiment 设计：relative end-effector action space、state/action 132 维、horizon 40；Policy Server 形态嵌控制回路，TensorRT 加速 H100 上 11.7→35.9Hz——无 NIM 是产品形态差异非能力缺陷）；研究 flow policy 选 π0；改架构做 baseline 选 OpenVLA；机械臂先 benchmark 再定。单篇咨询讨论成文，无自身实测。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cdc340f4
