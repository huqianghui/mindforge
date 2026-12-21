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
- **最近更新**：2026-11-08
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 直接调 Voice Live API 时，原生 `model=`、BYOM、agent 绑定按会话选，不是全产品统一一种。agent 的价值等于交给它的内容决定权：应用开轮 + 现成文本逐字读的会话里，挂 agent 反而丢 per-turn instructions、多一圈 runtime，应走 model 模式；需要追问、内容无法预写、多 persona 共享同一大脑的会话，才挂 agent。
