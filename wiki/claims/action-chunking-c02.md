---
title: "RTC 把动作块边界的执行停顿转化为 inpainting——延迟约束下闭环重规划的工程形态"
id: action-chunking-c02
tags:
  - wiki
  - claim
---

### Claim: RTC 把动作块边界的执行停顿转化为 inpainting——延迟约束下闭环重规划的工程形态
- **ID**：action-chunking-c02
- **关于**：[[action-chunking]]
- **来源**：[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> 同步执行的块边界必然停顿，且"停止-重启"引发模型未见过的动力学突变。RTC（Real-Time Chunking）把新旧块衔接转化为 inpainting：重叠段冻结为已承诺动作、之后约束渐弱——推理时版无需重训（vs 训练时版需改训练），只适用扩散/流匹配策略。实验：延迟 >300ms（占预测时域 30%+）仍稳定、整体快约 20%。与软件 Agent 的流式工具调用/speculative execution 同构："边执行边生成"。
