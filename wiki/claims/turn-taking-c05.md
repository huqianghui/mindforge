---
title: "全双工/半双工的两层判定——半双工卡在模型/对话层的轮次状态机，而非传输层"
id: turn-taking-c05
tags:
  - wiki
  - claim
---

### Claim: 全双工/半双工的两层判定——半双工卡在模型/对话层的轮次状态机，而非传输层
- **ID**：turn-taking-c05
- **关于**：[[turn-taking]]
- **来源**：[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]
- **首次出现**：2026-09-19
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-19｜支持｜[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]
  - 官方文档｜2026-12-28｜支持｜[Use GPT-Live in a voice agent (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/gpt-live-integration)｜realtime 协议为 turn-based 且可配置 turn detection，Live 协议为 full duplex
  - 官方文档｜2026-12-28｜支持｜[OpenAI GPT-Live-1 发布文章](https://openai.com/index/introducing-gpt-live-1-in-the-api)｜Full Duplex Bench 比 GPT-Realtime-2.1 高 30 个百分点；GPT-Live-1 非 turn-based 但原生支持 turn detection
  - 官方文档｜2026-12-28｜限定｜[GPT-Live-1 Model](https://developers.openai.com/api/docs/models/gpt-live-1)｜gpt-live-1 已 Deprecated，2027-06-01 下线，迁移到 gpt-live-1.1
- **复核**：2026-12-28 修订——依据：[Use GPT-Live in a voice agent (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/gpt-live-integration)、[OpenAI GPT-Live-1 发布文章](https://openai.com/index/introducing-gpt-live-1-in-the-api)、[GPT-Live-1 Model](https://developers.openai.com/api/docs/models/gpt-live-1)

> 传输层（WebSocket/WebRTC/RTP）本来就是全双工的；半双工的根源在模型/对话层的轮次状态机——系统只有"听"和"说"两个状态。GPT-Live 系列（首发为 GPT-Live-1，已标为弃用并迁往 GPT-Live-1.1）把判停、打断、附和原生化为模型能力（OpenAI 自报 Full Duplex Bench 比 GPT-Realtime-2.1 高 30 个百分点），是"端到端架构将 Turn-Taking 内化为模型能力"论断在全双工方向的最新证据层；对数字人场景 AEC 从可选变必选。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1bce5e27
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-09-25→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[Use GPT-Live in a vo…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：两层判定（传输层本就双向、半双工在模型层的轮次状态机）与官方描述一致——Foundry 文档把 realtime 协议写作"Turn-based, with configurable turn detection"、Live 协议写作"Full duplex: GPT-Live listens while it speaks"；OpenAI 官方文章确有"+30 个百分点"原话。但 GPT-Live-1 已被官方标为 Deprecated（2027-06-01 下线，迁移到 GPT-Live-1.1），正文需改称 GPT-Live 系列并注明；Voice Live 已托管 GPT-Live（预览）。"AEC 从可选变必选"是推断，未核。｜校验 20e2de9f
