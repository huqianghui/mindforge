---
title: "Diffusion Model（扩散模型 / Flow Matching）"
created: "2026-09-25"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - diffusion
  - generative-methods
aliases:
  - "扩散模型"
  - "flow matching"
  - "流匹配"
related:
  - "[[vision-language-action-model]]"
  - "[[world-model]]"
  - "[[action-chunking]]"
  - "[[rejection-sampling-finetuning]]"
---

# Diffusion Model（扩散模型 / Flow Matching）

## 摘要

先正名：**扩散是一种"生成方法"（训练目标+生成过程），不是一种网络结构**——对网络结构无要求，训出来的网络才叫扩散模型。底层机制：训练学的不是均值而是**修正方向场（score）**；生成 = 从纯噪声出发的多步小修正，由粗到细。它把"一步生成一个复杂分布的样本"这个难题拆成很多个简单问题。

选型判据一句话：**要生成的对象落在"高维、连续、多峰"这个问题形状里时，扩散是目前综合最优的生成方法**——这解释了为什么世界模型（未来帧）和 VLA（动作块）两处都用它：不是被"加入"的组件，而是输出对象恰好共享三属性。反之，离散决策、低维确定性输出、毫秒级延迟且单峰分布的场景不该用它。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[diffusion-model-c01]] 高维/连续/多峰三属性是扩散的选型判据——三属性的精确含义须与 LLM 逐一对照（待验证 · active）
- [[diffusion-model-c02]] 扩散与 flow matching 是同一框架的两种参数化——谱系 DDPM → score-based SDE → flow matching，直线路径换来步数优势与确定性复现（待验证 · active）
- [[diffusion-model-c03]] flow matching 已成具身域跨线路共同底座；Cosmos 双轨是"表示连续还是离散决定生成机制"的受控对照（可用 · active）
- [[diffusion-model-c04]] 视频世界模型渲染"后果"的机制——片段内部后果是"联合浮现"，跨片段才是自回归；两种"因果"要分清（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[vision-language-action-model-c02]] π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）（可用 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[vision-language-action-model]]：[[vision-language-action-model-c02]]
- 本页 `grounds` [[world-model]]：[[diffusion-model-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）

## 关联概念

- [[vision-language-action-model]] — `grounds` 连续动作头（扩散/flow matching）的方法论地基
- [[world-model]] — `grounds` 像素路线视频生成的方法论地基

## 来源日记

- [[2026-09-18-周五]] — 扩散模型基础成文（含 flow matching 谱系追问）
- [[2026-09-21-周一]] — Cosmos 双轨与 π 系列 flow matching 实例

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 diffusion-model `contrasts` rejection-sampling-finetuning｜—｜退役关系 [[diffusion-model]] `contrasts` [[rejection-sampling-finetuning]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d75a8a26
