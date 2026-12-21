---
title: "分层是能力结构，不必然是部署结构——Hi Robot 双模型分层 vs π0.5 同权重分层"
id: vision-language-action-model-c05
tags:
  - wiki
  - claim
---

### Claim: 分层是能力结构，不必然是部署结构——Hi Robot 双模型分层 vs π0.5 同权重分层
- **ID**：vision-language-action-model-c05
- **关于**：[[vision-language-action-model]]
- **来源**：[[VLA系列04：π0、FAST与Hi-Robot]]、[[机器人系统系列03：角色与实现的分离]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> Hi Robot 用同一 VLM 底座两种微调实现 System 2（约 1s 或收到语言反馈触发，实时语言反馈成为一等输入）/System 1（高频出块）双模型分层；π0.5 把同样的分层做在同一组权重里（统一分层推理）。"角色是接口、模型是实现"框架的最佳实例对：角色分离≠模型分离——VLA 内嵌世界模型有三种融合模式（UniPi 想象后动/WorldVLA 联合训练/网络内规划），一组权重可以同时扮演多个角色。
