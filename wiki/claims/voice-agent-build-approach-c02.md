---
title: "真实客户项目大多落在直接调 Voice Live API——\"要不要逐轮控制\"是最容易被低估的选型问题"
id: voice-agent-build-approach-c02
tags:
  - wiki
  - claim
---

### Claim: 真实客户项目大多落在直接调 Voice Live API——"要不要逐轮控制"是最容易被低估的选型问题
- **ID**：voice-agent-build-approach-c02
- **关于**：[[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[Voice-Live系列14：模型接入的三条路径]]
  - 官方文档｜2026-12-28｜限定｜[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)｜Foundry 语音 agent 可关闭服务端 turn detection，由客户端触发每次 response，逐轮控制在托管路线上也部分可行
- **复核**：2026-12-28 待定——依据：[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)

> 托管的语音 agent 适合"一个能对话的 agent 加上声音"；一旦业务要求控制每一轮——什么时候开口、说哪句原文、何时打断、网络差时怎么降级——就需要会话在自己手里（Foundry 语音 agent 虽可关闭服务端轮次检测、由客户端触发每次回答，但说哪句原文、网络降级这类控制仍要自己的会话层）。客户在 POC 阶段通常觉得托管够用，进入真实业务才发现要控制每一轮；答案是"可能需要"时，前期就按直接调 API 设计会话层，比后期迁出便宜得多。一个数字人面试案例：会话全部走 model 模式，Voice Live 只当"一张嘴"，追问由会话外的 judge 决定。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 495aa3a4
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-11-08→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 待定——依据：[Configure a voice ag…；新增证据 官方文档/限定；引文改写｜状态 stale→active｜待定：这是项目经验判断，官方文档无从证实或推翻；查到的官方文档只给出一个限定——Foundry 语音 agent 现在也能关掉服务端 turn detection、由客户端触发每次 response，所以"托管 = 没有逐轮控制"不再绝对成立。｜校验 ab91068f
