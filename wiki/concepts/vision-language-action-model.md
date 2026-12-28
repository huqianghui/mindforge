---
title: "VLA（Vision-Language-Action Model）"
created: "2026-09-25"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - embodied-ai
  - vla
aliases:
  - "VLA"
  - "视觉语言动作模型"
related:
  - "[[embodied-ai]]"
  - "[[world-model]]"
  - "[[action-chunking]]"
  - "[[diffusion-model]]"
  - "[[computer-use]]"
---

# VLA（Vision-Language-Action Model）

## 摘要

VLA（Vision-Language-Action）模型在 VLM 骨干上接动作输出，让同一个模型看图、听指令、直接出动作——**把"动作"当成和图像、语言并列的一种模态来预测**。代表：Google RT-2、OpenVLA、Physical Intelligence π 系列、NVIDIA GR00T、微软 Rho-alpha。各家共同点是复用 VLM 的视觉语言理解，差异在数据来源（遥操作/仿真/人类视频）、模态覆盖（是否加触觉/力）、跨形态迁移成本三处。

理解 VLA 架构的主线是**输出方式的两代演进**：第一代把动作离散化成 token（RT-2/OpenVLA，2023–2024），第二代用独立的连续动作头（扩散/flow matching，π0 起）——转向的根本原因是动作输出的问题形状（连续、高频、多峰、维度耦合）与 structured output 的收益模型冲突。π 系列（openpi 开源）是把原理对到真实模型演进的最佳样本。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[vision-language-action-model-c01]] 动作输出从离散 token 转向连续动作头的四个原因——精度平滑性、频率延迟、多峰分布（最本质）、维度间耦合；主流系统仍是分层的（待验证 · active）
- [[vision-language-action-model-c02]] π0 证明 VLM 知识可以接到连续控制上——双专家共享 self-attention 交互 + 流匹配整块生成；但权重分离 ≠ 梯度隔离，动作损失仍侵蚀 VLM 主干（KI 因此而生）（可用 · active）
- [[vision-language-action-model-c03]] FAST 证明离散路线的瓶颈在分词而非离散本身——离散/连续是分工不是替代（可用 · active）
- [[vision-language-action-model-c04]] π0.5 的开放世界泛化靠数据组合而非架构魔法——97.6% 预训练数据来自非目标平台，环境数 3→104 性能单调上升（待验证 · active）
- [[vision-language-action-model-c05]] 分层是能力结构，不必然是部署结构——Hi Robot 双模型分层 vs π0.5 同权重分层（可用 · active）
- [[vision-language-action-model-c06]] 评估 VLA 声明的维度清单——新环境/新物体/新技能是三件事，成功率必须挂实验设置，三个频率口径必须分开（待验证 · active）
- [[vision-language-action-model-c07]] VLA 选型看场景而非排名——GR00T/π0/OpenVLA 定位本质不同（待验证 · active）
- [[vision-language-action-model-c08]] Skydive 对 VLA 是"印证并加速"而非"改变"——第一次在前沿通用推理模型的规模上证明连续流进、动作流出可行；但云端推理容忍得了 GUI 的百毫秒延迟，容忍不了 50 Hz 的机械臂，机器人侧仍会落成边缘小模型加云端大模型的快慢分工（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[computer-use-c25]] "桌面上的流式感知加动作"在 Skydive 之前分散在三个互不往来的社区——流式视频理解做"边看边说"、GUI agent 做"看懂界面"、机器人 VLA 做"边做边想"；GUI agent 停在回合制，主因是基准是回合制的（待验证 · active）
- [[embodied-ai-c05]] 入场点由能力级别决定而非模型新旧——Level 0 传统方案 → L1 模仿学习（ACT，几十条 demo）→ L2 VLA → L3 世界模型，升级触发条件是任务泛化需求与数据量（待验证 · active）
- [[prefix-caching-c11]] 推理基建判据跨域成立——VLA 的 prefill/decode 类比与视频 token 自回归的 KV cache 继承（待验证 · active）

**说明本页关联的 Claim**

- [[diffusion-model]] `grounds` 本页：[[vision-language-action-model-c02]]
- 本页 `contrasts` [[computer-use]]：[[computer-use-c25]]
- 本页 `contrasts` [[world-model]]：[[embodied-ai-c05]]
- 本页 `part-of` [[embodied-ai]]：[[embodied-ai-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- "structured output 在物理控制域不成立"（VLA01，09-17）被 FAST（VLA04，09-21）修正强度为"离散可行但代价在推理侧、瓶颈在分词"——两条 Claim 并存记录演进。
- 2026-12-18：注入 Skydive 对 VLA 方向的影响一条（Computer Use 系列十）。

## 关联概念

- [[embodied-ai]] — `part-of` 具身智能五条主线的行动层
- [[computer-use]] — `contrasts` 同为"模型操作世界"，输出问题形状相反：离散命令+确定性执行器 vs 连续多峰控制信号；桌面是没有物理与传感器噪声的具身环境，流式 computer use 与 VLA 同为"连续感知、连续动作"，延迟约束差一到两个数量级
- [[world-model]] — `contrasts` 信息流方向相反：VLA 条件里有目标、产生动作；世界模型任务中立、消费动作预测后果

## 来源日记

- [[2026-09-17-周四]] — VLA 输出架构演进两篇成文
- [[2026-09-20-周日]] — 分层选型决策
- [[2026-09-21-周一]] — π 系列（π0/FAST/Hi Robot/π0.5/KI/RTC）两篇成文
- [[Computer-Use与Browser-Use系列10：从轮询到流式]] — 印证并加速、云端延迟与 50 Hz 控制的差距、快慢分工仍在

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 vision-language-action-model `part-of` embodied-ai｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 fe2999c9
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[vision-language-action-model]] `uses` [[action-chunking]]｜—｜批准关系 [[vision-language-action-model]] `uses` [[action-chunking]]：VLA 策略按动作块输出（2026-12-25 第三轮）｜校验 fe2999c9
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 vision-language-action-model `uses` action-chunking｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 d67c03c7
