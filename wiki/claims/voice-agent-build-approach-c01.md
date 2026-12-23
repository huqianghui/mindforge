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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[Voice-Live系列14：模型接入的三条路径]]

> Foundry 语音 agent：Prompt Agent 打开 Voice mode，配置存在 agent metadata 里，几乎零代码，但大脑在 agent 侧、会话 `instructions` 不可用、架构是级联。Hosted + Voice Live：自己的代码在容器里调 Voice Live、暴露 `invocations_ws`，planner 与模型自控，但重连与续传要自己做。直接调 Voice Live API：自己的后端建会话，每一轮都能介入，代价是轮次控制成了一门工程。Voice Live 本身被官方画成 "Voice Live API / Agent Platform"，所有路线都能把推理和工具委派给 Foundry agent 或自带后端。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 12127932
