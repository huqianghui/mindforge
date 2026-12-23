---
title: "截图式 computer use 是半双工在 GUI 域的翻版——\"截图、思考、动作、再截图\"就是轮次状态机；流式之后轮次判断内化进模型，用户一动鼠标就接管则意味着客户端有一条独立于模型的仲裁逻辑，与语音 barge-in 同构"
id: turn-taking-c09
tags:
  - wiki
  - claim
---

### Claim: 截图式 computer use 是半双工在 GUI 域的翻版——"截图、思考、动作、再截图"就是轮次状态机；流式之后轮次判断内化进模型，用户一动鼠标就接管则意味着客户端有一条独立于模型的仲裁逻辑，与语音 barge-in 同构
- **ID**：turn-taking-c09
- **关于**：[[turn-taking]]、[[computer-use]]
- **关于关系**：[[turn-taking]] `contrasts` [[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列10：从轮询到流式]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-16｜支持｜[[Computer-Use与Browser-Use系列10：从轮询到流式]]

> 本页"半双工卡在模型与对话层的轮次状态机，而非传输层"与"端到端架构把 turn-taking 内化为模型能力"两条，在 Skydive 上换了个域重现：回合制里 harness 决定每轮何时看一眼，流式后模型自己决定何时出手，所以能在用户话没说完时就开始第一步、在动画播完那一刻接着动（Meet Skydive 原文）。Meet Skydive 原文写的是"always prioritize user inputs over agent inputs, so you can take control at any time by moving your mouse"（2026-12-18 核对）；仲裁放在独立于模型的客户端逻辑里是作者推断，官方未公开实现。Voice Live 里的双通道传输、事件协议与打断处理，会原样出现在流式 computer use 的客户端与传输层（见 [[realtime-protocol-selection]]）。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b23883b1
