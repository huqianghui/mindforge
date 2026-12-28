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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[Voice-Live系列14：模型接入的三条路径]]
  - 官方文档｜2026-12-28｜限定｜[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)｜Foundry 语音 agent 是 kind=voice 的专用定义，架构（realtime 或级联）由所选模型决定，含 instructions、turn_detection 等
  - 官方文档｜2026-12-28｜支持｜[Build a voice agent with hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)｜Hosted 路线：容器内 invocations_ws 原始音频；或托管文本 agent 加受管语音包装
  - 官方文档｜2026-12-28｜支持｜[Voice Live API Reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)｜Voice Live 连接用 model 或 agent-name / agent-project-name 二选一
- **复核**：2026-12-28 修订——依据：[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)、[Build a voice agent with hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)、[Voice Live API Reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)

> Foundry 语音 agent：在 Foundry 里建 `kind: voice` 的语音 agent（或给 Prompt Agent 打开 Voice mode 并把配置存进 agent metadata），几乎零代码，提示词、轮次检测等配置存在 agent 定义里；架构（realtime 或级联）由所选模型决定。经 Voice Live 连接 agent 时，指令在 agent 侧而不是会话代码里。Hosted + Voice Live：自己的代码跑在托管容器里，要么暴露 `invocations_ws` 自己处理原始音频，要么只收发文本与对话控制事件、由受管语音包装交给 Voice Live 做识别与合成；planner 与模型自控，但重连与续传要自己做。直接调 Voice Live API：自己的后端建会话，每一轮都能介入，代价是轮次控制成了一门工程。Voice Live 本身被官方画成 "Voice Live API / Agent Platform"，所有路线都能把推理和工具委派给 Foundry agent 或自带后端。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 12127932
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Configure a voice ag…；新增证据 官方文档/限定、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：三条路线都还在，Voice Live 也仍把 agent 与 model 作为连接参数二选一；但第一条路线的描述过时：Foundry 语音 agent 现在是 `kind: voice` 的专用 agent 定义（带 `instructions`、可选 realtime 或级联、已 GA 部分功能预览），架构由所选模型决定；Hosted 路线也多了"托管文本 agent + 受管语音包装（conversationEngine）"的变体，与 `invocations_ws` 原始音频路线并存。｜校验 3c2eb4f6
