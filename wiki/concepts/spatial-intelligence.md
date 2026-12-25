---
title: "Spatial Intelligence（空间智能）"
created: "2026-09-25"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - embodied-ai
  - spatial-intelligence
  - 3d
aliases:
  - "空间智能"
related:
  - "[[embodied-ai]]"
  - "[[world-model]]"
  - "[[compute-locus-spectrum]]"
  - "[[personal-knowledge-compiler]]"
---

# Spatial Intelligence（空间智能）

## 摘要

空间智能（李飞飞 2024 提出）指 AI 感知、理解、推理三维世界的能力，强调"看到就能理解"。它被单独提出为一个方向的原因：3D/空间拓扑理解目前仍是大模型的明显短板——语言模型对"左边第二个抽屉"、"门后面"这类空间关系的推理远弱于文本关系推理。

结构上它是一个**分层栈**：① 感知与重建（传感器数据→3D 状态 s_t：VGGT/3DGS/SAM/SLAM）→ ② 3D 表征与空间推理（3D 语义地图、场景记忆）→ ③ 世界模型（状态转移 P(s_{t+1}|s_t,a_t)）→ ④ 规划与行动（VLA/MPC）。一句话区分：**重建/表征层管"状态"，世界模型层管"状态转移"**。日常语境的"空间智能"多指重建层；产业积累集中在重建层（管线成熟）与行动层（VLA 热点），**中间的世界模型层反而是栈里最薄的一层**。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[spatial-intelligence-c01]] 空间智能分层栈——重建层回答"世界现在什么样"，世界模型层回答"动作之下会怎么变"，两层常被混为一谈（待验证 · active）
- [[spatial-intelligence-c02]] 从几何到记忆隔着两层——3DGS 不是 Spatial Memory；Spatial Memory 不是一张地图而是一个数据库（待验证 · active）
- [[spatial-intelligence-c03]] 选用边界——需要 XYZ 才建显式 3D，且建到需求对应的那一层为止；显式与隐式是平行路线不是上下游（待验证 · active）
- [[spatial-intelligence-c04]] 神经 3D 生成的开源版图是三层分工——场景生成铺环境、资产生成出道具、Agent 操作引擎组装规则与物理（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[embodied-ai-c02]] 空间智能是具身智能的认知底座，具身智能是空间智能最重要的落地载体（待验证 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[world-model]]：[[spatial-intelligence-c01]]
- 本页 `part-of` [[embodied-ai]]：[[embodied-ai-c02]]
- [[world-model]] `uses` 本页：[[spatial-intelligence-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）

## 关联概念

- [[embodied-ai]] — `part-of` 具身智能五条主线的空间层，也是其认知底座（感知/理解/规划三段）
- [[world-model]] — `grounds` 分层栈的重建/表征层为世界模型提供状态与显式一致性基础

## 来源日记

- [[2026-09-17-周四]] — 3D 感知重建与世界模型关系成文
- [[2026-09-20-周日]] — 显式与隐式空间表达成文
- [[2026-09-21-周一]] — 神经 3D 生成开源版图成文

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 spatial-intelligence `part-of` embodied-ai｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 185af870
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 spatial-intelligence `contrasts` personal-knowledge-compiler｜—｜退役关系 [[spatial-intelligence]] `contrasts` [[personal-knowledge-compiler]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 12de352f
