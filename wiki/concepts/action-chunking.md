---
title: "Action Chunking（动作块）"
created: "2026-09-25"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - embodied-ai
  - vla
aliases:
  - "动作块"
  - "Real-Time Chunking"
  - "RTC"
related:
  - "[[vision-language-action-model]]"
  - "[[agent-loop-architecture]]"
  - "[[diffusion-model]]"
---

# Action Chunking（动作块）

## 摘要

动作块（action chunking）：VLA 策略**一次预测未来几十步连续动作序列**（如 π0 的 H=50，50 步 × 7 自由度 = 350 维联合分布），而非逐步出动作——与神经科学的 motor chunking（人类把连招固化成一个运动单元）类比。它回答了"动作明明有先后因果怎么还能并行生成"：**块内**双向注意力+迭代去噪并行收敛（真正的因果依赖不在块内），**块间**闭环重规划（receding horizon）承担因果——拿新观测进下一轮。这与软件 Agent loop 的"一次生成完整工具调用计划 + 拿 observation 进下一轮"同构，区别只在频率与代价。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[action-chunking-c01]] 块内并行去噪 + 块间闭环重规划的分工——因果依赖由重规划承担，不由生成顺序承担（待验证 · active）
- [[action-chunking-c02]] RTC 把动作块边界的执行停顿转化为 inpainting——延迟约束下闭环重规划的工程形态（可用 · active）
- [[action-chunking-c03]] 三个频率口径必须分开——块生成延迟 ≠ 串行推理调用速率 ≠ 控制执行频率 ≠ 重规划频率（待验证 · active）
- [[action-chunking-c04]] 实时推理的两难——同步推理每个动作块之间要停、异步推理不停但新块基于过期观察——已有五种解法：RTC 冻结必执行的动作补全其余、VLASH 条件化在推演出的未来状态、FASTER 把反应时间定义为首动作时间与执行步长共同决定、StreamingVLA 放弃分块改动作流匹配、事件触发式推理按场景变化调推理间隔（可用 · active）
<!-- CLAIMS:END -->

## 冲突与演进

（暂无）
- 2026-12-18：注入实时推理五种解法一条（Computer Use 系列十第六节，论文仅摘要核对）。09-23 HOLD 的 `real-time-chunking` 仍归口本页，不单独建页。

## 关联概念

- [[vision-language-action-model]] — `part-of` VLA 连续动作头的输出单位
- [[diffusion-model]] — `uses` 块内几十步动作由扩散 / flow matching 一次联合去噪生成

## 来源日记

- [[2026-09-17-周四]] — 扩散与 Transformer 分工成文（块内/块间机制）
- [[2026-09-21-周一]] — RTC 与频率口径校准（VLA04/05）
- [[Computer-Use与Browser-Use系列10：从轮询到流式]] — 同步停顿与异步过期观察的两难、RTC / VLASH / FASTER / StreamingVLA / 事件触发五种解法

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 action-chunking `extends` agent-loop-architecture｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 1946b2aa
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 action-chunking `part-of` vision-language-action-model｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 1946b2aa
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜批准关系 [[action-chunking]] `uses` [[diffusion-model]]｜—｜批准关系 [[action-chunking]] `uses` [[diffusion-model]]：动作块由扩散 / flow matching 策略生成（Diffusion Policy、π0）（2026-12-25 用户确认）｜校验 1946b2aa
