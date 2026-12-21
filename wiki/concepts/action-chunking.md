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

### Claim: 块内并行去噪 + 块间闭环重规划的分工——因果依赖由重规划承担，不由生成顺序承担
- **ID**：action-chunking-c01
- **来源**：[[VLA系列02：扩散与Transformer的分工]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 动作块内部用双向注意力+迭代收敛（图像扩散同理：像素间有约束但并行去噪；NLP 旁证：BERT），控制论视角下"这本来就是规划的正确形状"——规划天然是对一段未来的联合优化。真正的因果依赖在块间：执行部分动作后拿新观测重新规划（receding horizon）。策略层内部的这个结构，是分层多频率控制回路里"策略层内部再做一次时间尺度分离"。

### Claim: RTC 把动作块边界的执行停顿转化为 inpainting——延迟约束下闭环重规划的工程形态
- **ID**：action-chunking-c02
- **来源**：[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> 同步执行的块边界必然停顿，且"停止-重启"引发模型未见过的动力学突变。RTC（Real-Time Chunking）把新旧块衔接转化为 inpainting：重叠段冻结为已承诺动作、之后约束渐弱——推理时版无需重训（vs 训练时版需改训练），只适用扩散/流匹配策略。实验：延迟 >300ms（占预测时域 30%+）仍稳定、整体快约 20%。与软件 Agent 的流式工具调用/speculative execution 同构："边执行边生成"。

### Claim: 三个频率口径必须分开——块生成延迟 ≠ 串行推理调用速率 ≠ 控制执行频率 ≠ 重规划频率
- **ID**：action-chunking-c03
- **来源**：[[VLA系列04：π0、FAST与Hi-Robot]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> π0 附录 D 一手数字：动作块生成延迟本机约 73ms（14+32+27），换算的"10Hz"只是最大串行推理调用速率；控制执行频率是 50Hz 级（块内动作逐步执行）；重规划频率是实验设置（20Hz 平台 16 步重规划 ≈1.25Hz），"实验设置非架构上限"。对照：π0 整块 flow matching 联合生成（10 步积分）vs π0-FAST 串行解码 30–60 token——生成方式决定延迟结构。

### Claim: 实时推理的两难——同步推理每个动作块之间要停、异步推理不停但新块基于过期观察——已有五种解法：RTC 冻结必执行的动作补全其余、VLASH 条件化在推演出的未来状态、FASTER 把反应时间定义为首动作时间与执行步长共同决定、StreamingVLA 放弃分块改动作流匹配、事件触发式推理按场景变化调推理间隔
- **ID**：action-chunking-c04
- **来源**：[[Computer-Use与Browser-Use系列十：从轮询到流式]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.5
- **状态**：active
- **证据类型**：实验论文

> 仅摘要：2026-12-18 逐篇打开 arXiv 摘要核对（[2506.07339](https://arxiv.org/abs/2506.07339)、[2512.01031](https://arxiv.org/abs/2512.01031)、[2603.19199](https://arxiv.org/abs/2603.19199)、[2603.28565](https://arxiv.org/abs/2603.28565)、[2609.22587](https://arxiv.org/abs/2609.22587)），描述与文章一致。RTC 不需重训，适用于任何扩散或流匹配 VLA，在执行当前块时生成下一块；VLASH 用上一块动作把机器人状态推演到执行时刻，摘要称反应延迟比同步推理最多低 11.8 倍；FASTER 指出反应时间服从由 TTFA 与执行步长共同决定的均匀分布，并用 Horizon-Aware Schedule 把即时反应的去噪压到一步；StreamingVLA 摘要称延迟加速 2.4 倍、执行停顿减少 6.5 倍；事件触发式推理按上次推理以来的场景变化调推理间隔，摘要称真实环境平均成功率 95%、比最强基线高 55 个百分点。这些数字都在各自实验设置下，未读全文，不跨论文比较。这一串工作是 Skydive"边做边想"在机器人侧的对应（见 [[computer-use]]）。

## 冲突与演进

（暂无）
- 2026-12-18：注入实时推理五种解法一条（Computer Use 系列十第六节，论文仅摘要核对）。09-23 HOLD 的 `real-time-chunking` 仍归口本页，不单独建页。

## 关联概念

- [[vision-language-action-model]] — `part-of` VLA 连续动作头的输出单位
- [[agent-loop-architecture]] — `extends` "块内一次联合生成 + 块间拿 observation 重规划"是 agent loop 在高频控制域的实例化
- [[diffusion-model]] — `uses` 块内几十步动作由扩散 / flow matching 一次联合去噪生成

## 来源日记

- [[2026-09-17-周四]] — 扩散与 Transformer 分工成文（块内/块间机制）
- [[2026-09-21-周一]] — RTC 与频率口径校准（VLA04/05）
- [[Computer-Use与Browser-Use系列十：从轮询到流式]] — 同步停顿与异步过期观察的两难、RTC / VLASH / FASTER / StreamingVLA / 事件触发五种解法

