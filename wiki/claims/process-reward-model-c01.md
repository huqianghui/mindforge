---
title: "ORM vs PRM——打分对象、数据成本与风险的三重权衡"
id: process-reward-model-c01
tags:
  - wiki
  - claim
---

### Claim: ORM vs PRM——打分对象、数据成本与风险的三重权衡
- **ID**：process-reward-model-c01
- **关于**：[[process-reward-model]]
- **来源**：[[与AI相处之道系列02：内容工程师]]
- **首次出现**：2026-07-28
- **最近更新**：2026-08-04
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：ORM PRM

> ORM 打分对象是最终结果，数据需求是偏好对（便宜），风险是模型"碰运气"——中间过程不可靠但结果侥幸正确的轨迹会被强化；PRM 打分对象是推理轨迹的每一步，数据需求是步骤级标注（贵），换来泛化和可信度。实操路径通常是 ORM 起步、关键步骤补 PRM。代表工作：《Let's Verify Step by Step》用步骤级人工标注；Math-Shepherd 用"这一步之后能否走到正确答案"的 rollout 结果自动生成步骤标签，绕开人工标注成本。
