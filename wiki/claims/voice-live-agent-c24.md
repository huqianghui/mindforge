---
title: "一个「模型」字段承载两种互不兼容的语义是 region 报错的根因——judge、打分、agent 底层模型都吃自有 deployment，唯独 Voice Live 原生 `model=` 不吃；修法是拆成「推理模型」与「语音会话模型」，而 realtime 能产文本却只走自己的 WS 协议，给拆分补上实测依据"
id: voice-live-agent-c24
tags:
  - wiki
  - claim
---

### Claim: 一个「模型」字段承载两种互不兼容的语义是 region 报错的根因——judge、打分、agent 底层模型都吃自有 deployment，唯独 Voice Live 原生 `model=` 不吃；修法是拆成「推理模型」与「语音会话模型」，而 realtime 能产文本却只走自己的 WS 协议，给拆分补上实测依据
- **ID**：voice-live-agent-c24
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]（第七节）、[[Voice-Live系列15：realtime模型与数字人]]（第七节）
- **首次出现**：2026-10-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-05｜支持｜[[Voice-Live系列14：模型接入的三条路径]]｜步骤：单产品配置链梳理 + 文本面逐个探测
  - 推断｜2026-10-05｜支持｜[[Voice-Live系列15：realtime模型与数字人]]
  - 官方文档｜2026-12-28｜支持｜[Bring Your Own Model with Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-bring-your-own-model)｜byom-azure-openai-realtime（for streaming voice interactions）与文本模型的 byom-foundry-openai-responses / byom-azure-openai-chat-completion 分开；realtime 部署调 chat completions / Responses 全部 unsupported 为 10-05 实测，本轮未重测
- **复核**：2026-12-28 确认——依据：[Bring Your Own Model with Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-bring-your-own-model)

> 用到模型的四处里，三处（judge、评估打分、Foundry agent 底层模型）走 Foundry 的 deployment 寻址，自有 deployment 名是唯一正确填法；第四处 Voice Live 原生 `model=` 只认本 region 预部署清单。一个字段同时喂这四处，填自有 deployment 则 chat 侧全对、语音侧立刻 `invalid_model`——毛病不在"自有 deployment 不该用"，而在一个字段两种语义。修法：推理模型（judge / 打分 / agent 同步）与语音会话模型（独立模型名 + native / byom 开关 + profile）分开；原生下拉只列**对本资源实测 ACCEPTED** 的模型（文档清单会混进 region 没开的），保存前再实测复校。**嘴型会话不必为口径一致拖进 BYOM**：语音腿不推理（连不存在的部署名都能建连），换 BYOM 只换宿主与计费口径，却要付 Foundry 资源、权限、级联延迟的代价。系列15 补实测：realtime 部署经自己的 WS 协议 `modalities: ["text"]` 能返回精确 JSON，但 chat completions / Responses（HTTP 与 WS 模式）全部 unsupported——推理侧是一批并发 HTTP 调用，所以语音会话模型可以是 realtime（混合式）、推理模型不可以，"不是能力不够，是协议对不上"。顺带：部署 `capabilities` 里没有 realtime 正向标记（只是 `chat_completion` 为 false），BYOM realtime 下拉若复用 chat 清单会一个可选值都没有。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75（单产品配置链梳理 + 文本面逐个探测）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 baea6fd9
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-10-08→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Bring Your Own Model…；新增证据 官方文档/支持｜状态 stale→active｜确认：BYOM 文档把 realtime 单列一种 profile、与文本模型的 Responses / Chat Completions profile 分开，支持"realtime 只走自己的协议、不能当推理模型"；拆字段是产品设计判断｜校验 970055f5
