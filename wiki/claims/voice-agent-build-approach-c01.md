---
title: "语音 agent 的构建方式按\"每一轮由谁控制\"排成梯度——Foundry 语音 agent、Hosted + Voice Live、直接调 Voice Live API，控制力递增、托管程度递减"
id: voice-agent-build-approach-c01
tags:
  - wiki
  - claim
---

### Claim: 语音 agent 的构建方式按"每一轮由谁控制"排成梯度——Foundry 语音 agent、Hosted + Voice Live、直接调 Voice Live API，控制力递增、托管程度递减
- **ID**：voice-agent-build-approach-c01
- **关于**：[[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-08
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务

> Foundry 语音 agent：Prompt Agent 打开 Voice mode，配置存在 agent metadata 里，几乎零代码，但大脑在 agent 侧、会话 `instructions` 不可用、架构是级联。Hosted + Voice Live：自己的代码在容器里调 Voice Live、暴露 `invocations_ws`，planner 与模型自控，但重连与续传要自己做。直接调 Voice Live API：自己的后端建会话，每一轮都能介入，代价是轮次控制成了一门工程。Voice Live 本身被官方画成 "Voice Live API / Agent Platform"，所有路线都能把推理和工具委派给 Foundry agent 或自带后端。
