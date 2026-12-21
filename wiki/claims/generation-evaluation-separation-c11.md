---
title: "验证陈述纪律家族的表征域/合成数据域/自我改进域三实例——潜空间验证五步法（探针要弱）、生成与判官分立、\"改了之后敢不敢信\""
id: generation-evaluation-separation-c11
tags:
  - wiki
  - claim
---

### Claim: 验证陈述纪律家族的表征域/合成数据域/自我改进域三实例——潜空间验证五步法（探针要弱）、生成与判官分立、"改了之后敢不敢信"
- **ID**：generation-evaluation-separation-c11
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[世界模型系列04：潜空间路线与V-JEPA-2]]、[[世界模型系列05：像素路线与Cosmos]]、[[2026-09-22-Dream-RSI]]、[[空间智能系列03：3D内容生产的两条路线]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> ① 表征域：潜空间验证五步法（linear probe 有无 → controlled contrast 是否分离 → latent intervention 因果 → counterfactual rollout 符合物理 → closed-loop planning 能否指导行动；弱解释①②/强解释③④⑤分级），两条纪律——**探针必须弱**（frozen encoder + 最弱可用探针，否则分不清是模型学会还是探针推理）、**latent 误差≠物理误差**（须同时报告位置/速度误差随步长曲线）；"离理解物理世界还有多远要靠实验逐项回答，不靠 benchmark 分数宣告"。② 合成数据域：WFM 生成训练视频必须配物理常识质检员（Cosmos Reason 当判官：生成→过滤→再入库）——生成器与评判器分立两个模型，"否则是用幻觉污染训练集"。③ 自我改进域：自我改进的瓶颈是"改了之后敢不敢信"——SkillOpt 用 held-out validation gate 换可靠性、Dream-RSI 用 replay simulator 换可靠性，同一命题两种解法：评估侧可靠性是自我改进循环的成立条件。附闭环旁证：Astra 用"写代码→渲染→看图→修正"闭环绕过大模型原生 3D 空间理解短板（BenchCAD 95.9%，"LLM 不会算数但会调计算器"同构）——外部验证器补模型短板的又一实例。
