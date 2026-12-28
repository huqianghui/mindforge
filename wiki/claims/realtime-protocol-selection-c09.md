---
title: "WebRTC 与 WebSocket 建连成本的差异本质是\"对等\"与\"客户端-服务器\"——WebRTC 在拓扑已退化为客户端-服务器时仍付 ICE 固定开销；TURN over TCP/443 是协议能力但 Azure 默认不下发 TCP 候选，\"防火墙严格限 UDP → 只用 WebSocket\"的选型条件获实测续证"
id: realtime-protocol-selection-c09
tags:
  - wiki
  - claim
---

### Claim: WebRTC 与 WebSocket 建连成本的差异本质是"对等"与"客户端-服务器"——WebRTC 在拓扑已退化为客户端-服务器时仍付 ICE 固定开销；TURN over TCP/443 是协议能力但 Azure 默认不下发 TCP 候选，"防火墙严格限 UDP → 只用 WebSocket"的选型条件获实测续证
- **ID**：realtime-protocol-selection-c09
- **关于**：[[realtime-protocol-selection]]、[[ice-nat-traversal]]
- **关于关系**：[[ice-nat-traversal]] `grounds` [[realtime-protocol-selection]]
- **来源**：[[Voice-Live系列10：ICE、STUN与TURN]]、[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列10：ICE、STUN与TURN]]
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]
  - 规范｜2026-09-30｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)
  - 规范｜2026-12-28｜支持｜[RFC 8656 TURN](https://www.rfc-editor.org/rfc/rfc8656)｜TURN 客户端到服务器可用 UDP、TCP、TLS over TCP
  - 官方文档｜2026-12-28｜限定｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜avatar.ice_servers 可选，可指定自己的 ICE 服务器
  - 官方文档｜2026-12-28｜限定｜[Real-time synthesis for text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/real-time-synthesis-avatar)｜默认中继的防火墙规则列出 UDP 3478 与 TCP 443
- **复核**：2026-12-28 降级——依据：[RFC 8656 TURN](https://www.rfc-editor.org/rfc/rfc8656)、[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[Real-time synthesis for text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/real-time-synthesis-avatar)

> WebSocket 没有配对问题不是因为更聪明，而是它**放弃了对等**：一方必须是公网可达服务器，连接方向固定（客户端发起，NAT 天然允许出向 TCP + 回包）、地址已知（DNS 名），"双工"建在这条单向发起的连接之上——HTTP / gRPC / MQTT 全都如此。WebRTC 为 peer-to-peer 媒体设计，两端都可能在 NAT 后、谁也不能"被连"、走哪条路取决于双方 NAT 类型，所以必须 ICE（收集候选 → 交换 → 同时互发探测打洞 → 选胜出者）；它走 UDP 又让 NAT 映射更短命、规则更杂。Azure 数字人"一端明明是服务器"却仍要 ICE，是因为 WebRTC 没有"跳过 ICE"的模式——媒体服务器公网可达、能直连就直连，同时给一台 TURN 保底（企业网对 UDP 极不友好），走 TURN 并回落 TCP/443 时做的事本质上和 WebSocket 一模一样（客户端出向连已知地址、媒体在隧道里双向走），但协议机器照走，ICE 的必要成本只有几百毫秒加一次到中继的往返。对本页选型框架的续证："防火墙严格限 UDP → 只用 WebSocket"这条 05 月条件在 Azure 数字人上在 Azure 默认中继下成立得更硬——默认下发的 `ice_servers` 只有 `turn:…:3478` UDP、没有 `?transport=tcp` 候选，客户端不能往 Azure 那份列表里追加（凭据是 Azure 的）；但 avatar 配置的 `ice_servers` 是可选字段，传入自建 TURN（含 `turns:` 443/TCP）即可替换，所以"UDP 严格受限"并非只剩 WebSocket 一条路，自建 TURN 与数字人 WebSocket 下发都可选（见系列 11、本页 c12），Chromium 禁用非代理 UDP 时 avatar 连接 60 秒从未 connected；UDP 封死则既无画面也无声音，唯一兜底是重建不带 avatar 的会话让音频以 PCM 回到 WebSocket（可用 `output_audio_format` 的 `pcm16_16000hz` / G.711 变体压码率）。〔**2026-10-16 更正**："唯一兜底"已不成立——系列17 实测 avatar 设 `output_protocol: websocket` 后数字人音视频经 WS 下发、无 ICE，数字人在 UDP 不可用时也能保留，见下一条 Claim。〕媒体面 / 控制面续证：ICE 候选类型本身即是客户网络的分段测点——只有 host 候选 = UDP 门没过；srflx↔srflx = 直连；含 relay = 中继且 RTT 多一跳；选中候选对的 `currentRoundTripTime` 才是到媒体服务器的真实 RTT（无固定域名、不能事先 ping），到中继的 STUN RTT 不代表区域 RTT（本机 80 ms vs 区域 TCP 建连 252 ms）。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、规范/支持｜等级 （无）→可用；置信度 0.85→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4057de9a
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 降级——依据：[RFC 8656 TURN](https…；新增证据 规范/支持、官方文档/限定、官方文档/限定；引文改写｜状态 stale→active｜降级：ICE 的"对等"本质与 TURN 可走 TCP 有 RFC 原文支持；但"客户端也不能自加、UDP 严格受限只能 WebSocket"被官方文档和库内系列 11 限定——avatar 配置的 `ice_servers` 是可选字段、可换成自建 TURN（含 443/TCP），Speech 文档的防火墙规则也同时列了默认中继的 TCP 443。｜校验 d9c8809d
