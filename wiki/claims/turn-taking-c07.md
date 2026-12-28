---
title: "\"轮\"有三种要分开——生成轮次（response）、对话历史里的 assistant 轮、语音轮（`turn_detection` 的 turn）；脚本朗读的 `pre_generated` 算前两种不算第三种；历史完整恰是模型漂移的原因，切回自由轮次要显式声明阶段切换"
id: turn-taking-c07
tags:
  - wiki
  - claim
---

### Claim: "轮"有三种要分开——生成轮次（response）、对话历史里的 assistant 轮、语音轮（`turn_detection` 的 turn）；脚本朗读的 `pre_generated` 算前两种不算第三种；历史完整恰是模型漂移的原因，切回自由轮次要显式声明阶段切换
- **ID**：turn-taking-c07
- **关于**：[[turn-taking]]
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列09：脚本朗读的机制化]]
  - 官方文档｜2026-12-28｜支持｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜pre_generated_assistant_message 是 response.create 参数，绕过模型文本推理，消息进入对话历史
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜Turn detection 指检测用户何时开始和停止说话
- **复核**：2026-12-28 确认——依据：[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)、[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)

> `pre_generated_assistant_message` 读题"算不算一个 turn"要按三种"轮"分开看：作**生成轮次（response）**算——仍是一次 `response.create`，事件流照常、同一时刻只能有一个活跃 response 的约束照常、"`response.created` 次数等于读题次数"的验证标准照常，只是模型推理空转、`input_tokens` 为 0；作**对话历史里的 assistant 轮**算——以一条 `role: assistant` 的 message item 落进 conversation，与模型自己生成的回答无区别；作**语音轮（`turn_detection` 里的 turn）**不算——那个 turn 指用户这一段话的起止。中途把整段内容交给模型时历史主线是完整的（system item、每次读出的题目与 nudge、候选人每段转写），不在历史里的有四类：per-turn `instructions`（只在那一个 response 内生效）、后端 judge 的判断过程（只有被说出的 nudge 进了历史）、被打断截掉的部分（`auto_truncate` 截到用户实际听到的位置，`pre_generated` 被打断同样如此）、重连之前的一切（新会话历史清零，要延续得用 `conversation.item.create` 回放）。一个实际风险：**历史完整正是 prompt 约束读法漂掉的原因**——到中后段这段历史看起来就是一场进行中的面试，模型一旦拿到自由轮次第一反应很可能是出下一题或致谢；切回自由轮次时要在 `response.create` 上带明确的 per-turn `instructions`（模型模式）或先塞一条 system item 说明"接下来是自由问答，不要再出题"（两种模式都可），不要指望它从历史里自己读懂阶段切换。这是本页"Turn-Taking ≠ 端点检测"的又一层：端点之外的"轮"本身就不是一个对象。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 eded05df
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API Refer…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方 Reference 原文印证 pre_generated_assistant_message 是 response.create 的参数、绕过模型文本推理、消息被加入对话历史；"语音轮"指 turn_detection 里用户说话的起止也与官方定义一致。漂移风险与"切回自由轮次要显式声明"没有官方来源，属本人推断，保持原等级。｜校验 1e430fc5
