---
title: "给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile 且架构上是级联；\"not supported in this region\" 与 \"Bring Your Own Model\" 是两扇门而非矛盾"
id: voice-live-agent-c23
tags:
  - wiki
  - claim
---

### Claim: 给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile 且架构上是级联；"not supported in this region" 与 "Bring Your Own Model" 是两扇门而非矛盾
- **ID**：voice-live-agent-c23
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-05
- **最近更新**：2026-10-08
- **最近核实**：2026-10-05
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-05｜支持｜[[Voice-Live系列14：模型接入的三条路径]]｜步骤：同一资源上原生 model 与 BYOM 分别建连探测

> 三条路径是三组互斥的连接参数：① 原生 `model=<name>`，Azure 预部署全托管，清单是全局"支持"清单、开通按 region，文档领先 rollout（两次探测相隔 12 天就有模型从拒到收），能不能用要对目标资源实测；② BYOM `model=<你的 deployment>` + `profile`，模型在自己的 Foundry 资源里（普通 Speech 资源不支持，跨资源加 `foundry-resource-override`，chat / anthropic 模式需 managed identity 有 deployment 权限），**不查** region 清单；③ Agent 三件套（`agent_name` / `agent_version` / `project_name`），大脑与编排配在 Foundry 侧。**profile 不是配置档案而是集成模式**：它只作用在"想"这一步，选 Voice Live 用哪套上游协议调你的 deployment——`byom-azure-openai-realtime` 音频直通、`byom-azure-openai-chat-completion` 与 `byom-foundry-anthropic-messages` 级联（Voice Live 保留 STT / TTS / avatar，只把"想"以文本交出去）；协议定了音频路径就定了，"原生 Realtime vs 级联"的取舍在 BYOM 里变成一个 profile 开关。不能从部署名推断（名字是任意字符串、直通还是级联是主动架构选择、跨厂商协议是硬差异），一个 Responses API 也统一不掉三条（realtime 被**传输物理**隔开——要双向流式音频 WebSocket 而非 request/response；anthropic 被**厂商边界**隔开），所以 profile 短期不会消失。决定性证据：原生路径被拒的三个模型恰是文档点名"支持但未预部署、请走 BYOM"的三个；同名同资源原生拒、BYOM 通；BYOM 建连不校验部署名，但校验 profile 与协议匹配。方法学：`invalid_model` 区分不了"region 没开"与"名字不存在"，结论只写到证据能支持的那一步。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8（同资源原生 / BYOM 建连探测 + 官方 BYOM 专页与博客原话对照）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8fdbf4bd
