---
title: "GPT-Live-1 触发前提重评估，方向是坐标系更换而非切换 E2E；\"切换成本降到配置级\"的副作用是控制面归属随之翻转"
id: cascaded-vs-e2e-voice-c04
tags:
  - wiki
  - claim
---

### Claim: GPT-Live-1 触发前提重评估，方向是坐标系更换而非切换 E2E；"切换成本降到配置级"的副作用是控制面归属随之翻转
- **ID**：cascaded-vs-e2e-voice-c04
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]、[[Voice-Live系列05：两类数字人头像]]、[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-19
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-19｜旁证｜[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]｜步骤：见来源文章，GPT-Live-1 部件实测，"重评估方向"是判断
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列05：两类数字人头像]]
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]
  - 官方文档｜2026-12-28｜限定｜[Use GPT-Live with the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-gpt-live)｜托管 GPT-Live 走独立 live 路由与 session.start 事件，仅内置音色、不支持自定义音色，预览
  - 官方文档｜2026-12-28｜支持｜[Voice Live region support](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/regions?tabs=voice-live)｜region 表明确不覆盖 BYOM 与 agent
- **复核**：2026-12-28 修订——依据：turn-taking-c05 的 12-28 复核依据（Use GPT-Live in a voice agent：GPT-Live-1 deprecated，迁移到 GPT-Live-1.1）
- **支持**：[[cascaded-vs-e2e-voice-c03]] — "region 可用性才是真分水岭"获机制化解释与实测扣合

> GPT-Live-1（原生全双工）触发了本决策页的前提重评估触发器，但方向不是"该切端到端了"，而是坐标系更换：把"对话层半双工/全双工"与"推理层委派"拆成两个独立配置维度。S2S 与混合式的真开关是 `voice` 配置字段而非模型选择——数字人的 viseme 闸门约束"谁来出声"（TTS 必在链路 → 数字人必落混合式/级联式，对 video/photo 两类头像均成立；另注：托管 GPT-Live（gpt-live-1，预览）在官方文档里走独立的 live 路由与 `session.start` 事件，只支持内置 GPT-Live 音色、不支持自定义音色，换到它是换协议路由，而不只是改 `voice` 字段），不约束"头怎么动"。副作用补充：配置级切换的同时**控制面归属翻转**——级联（文本）模型下 `modalities: audio` 是假的（音频由 Azure TTS 合成，韵律控制面在 `voice.rate` 等 Speech 层参数而非 LLM 提示词）、转写主链路/旁路随模型翻转；且级联式在 Voice Live 内有协议层约束：没有直达 TTS 的事件，文本进 TTS 的唯一入口是 response。

> 2026-10-08 补充（Voice Live 系列14 第三、六节）：上一条「region 可用性才是真分水岭」获机制化解释与实测扣合——"not supported in this region" 只从**原生路径**抛出，原生清单是全局支持清单、开通按 region 且文档领先 rollout；同资源探测里原生被拒的三个模型恰是文档点名"支持但未预部署、请走 BYOM"的三个，同名走 BYOM 即通（BYOM 不查 region 清单）。所以"配了不可用模型"的出路不止换 region 可用模型，还可以走 BYOM；部署检查项应改为"对目标资源实测 ACCEPTED"而非查文档清单。三条路径细节见 [[voice-live-agent]]。


> 2026-12-28 型号更替：GPT-Live-1 已标为弃用、2027-06-01 下线，官方迁移目标是 GPT-Live-1.1；1.1 是否已在 Voice Live 托管清单里本轮未核。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/旁证、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 62512e30
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Use GPT-Live with th…；新增证据 官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：判断（对话层与推理层委派是两个维度；数字人要 Azure TTS 在链路里）与官方文档一致，但官方现把托管 GPT-Live 放在独立路由和独立事件协议上，"配置级切换"对 GPT-Live 不是改一个字段，需注明。｜校验 fec928a9
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜复核 2026-12-28 修订——依据：[Use GPT-Live with th…→2026-12-28 修订——依据：turn-taking-c05 的 12-…；引文改写｜不变｜修订：冲突 #6：补型号更替——GPT-Live-1 已标弃用、2027-06-01 下线，迁往 GPT-Live-1.1｜校验 8f44bd18
