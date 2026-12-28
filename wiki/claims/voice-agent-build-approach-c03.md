---
title: "一个产品里多种构建方式并存是常态——自由对话的会话挂 agent，脚本化、强控制的会话只挂模型"
id: voice-agent-build-approach-c03
tags:
  - wiki
  - claim
---

### Claim: 一个产品里多种构建方式并存是常态——自由对话的会话挂 agent，脚本化、强控制的会话只挂模型
- **ID**：voice-agent-build-approach-c03
- **关于**：[[voice-agent-build-approach]]
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-05
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-05｜支持｜[[Voice-Live系列14：模型接入的三条路径]]
  - 官方文档｜2026-12-28｜支持｜[Voice Live API Reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)｜model 与 agent-name / agent-project-name 是每个连接的二选一参数，同一资源下可按会话选
- **复核**：2026-12-28 确认——依据：[Voice Live API Reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)

> 直接调 Voice Live API 时，原生 `model=`、BYOM、agent 绑定按会话选，不是全产品统一一种。agent 的价值等于交给它的内容决定权：应用开轮 + 现成文本逐字读的会话里，挂 agent 反而丢 per-turn instructions、多一圈 runtime，应走 model 模式；需要追问、内容无法预写、多 persona 共享同一大脑的会话，才挂 agent。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f12cfb9d
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API Refer…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Voice Live 官方连接方式就是按会话二选一（model 参数，或 agent-name + agent-project-name），"按会话选"成立；"挂 agent 反而丢 per-turn instructions"是作者基于项目的设计判断，不是官方事实，未核。｜校验 e9f5a84d
