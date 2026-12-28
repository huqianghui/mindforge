---
title: "本产品落在「混合式」而非「语音到语音」的真正原因是逐字念题必须走 Azure TTS——逐字念题不能押在模型的指令跟随上，靠 `pre_generated` 机制保证；realtime 宿主上文本驱动数字人已验证；此前\"realtime 用不了\"错在 EoU 实现而非路线本身"
id: cascaded-vs-e2e-voice-c06
tags:
  - wiki
  - claim
---

### Claim: 本产品落在「混合式」而非「语音到语音」的真正原因是逐字念题必须走 Azure TTS——逐字念题不能押在模型的指令跟随上，靠 `pre_generated` 机制保证；realtime 宿主上文本驱动数字人已验证；此前"realtime 用不了"错在 EoU 实现而非路线本身
- **ID**：cascaded-vs-e2e-voice-c06
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[Voice-Live系列15：realtime模型与数字人]]、[[Voice-Live系列14：模型接入的三条路径]]（第六节）
- **首次出现**：2026-10-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-05｜支持｜[[Voice-Live系列15：realtime模型与数字人]]｜n=6（四种组合会话实测 + 浏览器计时；念题对照两个模型各 3 次）
  - 推断｜2026-10-05｜支持｜[[Voice-Live系列14：模型接入的三条路径]]
  - 官方文档｜2026-12-28｜支持｜[Voice Live API overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live)｜gpt-realtime 系列可配 Azure TTS 音色
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜pre_generated 绕过模型推理
- **复核**：2026-12-28 确认——依据：[Voice Live API overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live)、[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)

> 数字人是平台级输出，四条路线都能挂，但口型由谁驱动取决于"说"落在哪——只有 Azure TTS 产 viseme 时间轴。题库文本经 `pre_generated_assistant_message` 走 Azure TTS，在级联与 realtime 宿主上都逐字一致（realtime 宿主耗时 1.4 s 对级联 1.8 s，指示性）。让模型自己念则取决于指令跟随：assistant item 方式两个受测模型都 0/3（把题目当对话输入去回答）；`response.instructions` 要求逐字念，`gpt-realtime-2.1` 1/3、`gpt-5-mini` 3/3——这是两个具体模型各 3 次的指令跟随样本，**不推广为"realtime 类比 chat 类更易念错"**，换模型或版本结论可能变。决策含义与模型无关：逐字念题是硬需求，不能寄托在任何模型的指令跟随上，所以留在 `pre_generated`（零推理、3/3）；只要走 Azure TTS 数字人就顺带成立，因此 realtime 配 Azure 音色的混合式可行、纯语音到语音（声音归模型）不合适。此前判断 realtime 不可用，是生产会话用了只在级联可用的文本型 EoU，换音频型后 realtime 整列可达（见 [[end-of-turn-detection]]）。组合原则：speech in 由模型定、speech out 由 `voice` 的家族定、建会话那一刻定死。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75（四组合会话实测 + 浏览器端计时；念题对照仅两个模型各 3 次，只作指令跟随样本）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fa5c8117
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-08→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API overv…；新增证据 官方文档/支持、官方文档/支持｜状态 stale→active｜确认：官方文档仍支持其产品面前提：realtime 模型（gpt-realtime 系列）可配 Azure TTS 音色、`pre_generated_assistant_message` 绕过模型生成直接合成；模型指令跟随的 1/3、3/3 是具体样本，Claim 自己已声明不外推。｜校验 a2a72c19
