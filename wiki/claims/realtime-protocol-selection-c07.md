---
title: "ICE 门控快路径——等待目标从\"全量集\"收窄到\"够用集\"：对服务端行为有确定性知识时，等待条件可以收窄（兜底保留）"
id: realtime-protocol-selection-c07
tags:
  - wiki
  - claim
---

### Claim: ICE 门控快路径——等待目标从"全量集"收窄到"够用集"：对服务端行为有确定性知识时，等待条件可以收窄（兜底保留）
- **ID**：realtime-protocol-selection-c07
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-14
- **最近更新**：2026-10-02
- **置信度**：0.8（真实项目根因排查 + 生产环境 9/9 轮实测验证）
- **状态**：active

> WebRTC 传候选有 Trickle ICE（增量补发，RFC 8838）与 Vanilla ICE（offer 一次性带全候选）两种模式。Azure 数字人信令是一次性的（offer 以 base64 blob 经 `session.avatar.connect` 只发一次，无补发通道），所以"发前收集齐候选"是本信令通道下的标准做法——但 `complete` 信号的语义是"**所有**网络接口都了结"，被最慢最坏的接口绑架：VPN 虚拟网卡对 STUN/TURN 的 UDP 请求石沉大海（无响应也无错误）、mDNS 混淆地址解析、IPv6/代理路由黑洞，都让它在多网卡环境永远不来——每次连接硬等满 8s 兜底超时（开发者/企业办公电脑必现，"干净"家庭网络测不出）。修复的关键是**场景特化知识**：Azure 数字人 relay-only（下发的 `ice_servers` 只有一个带凭据 relay，无 STUN、无 P2P），胜出候选已知——SDP 里有第一个 relay candidate（+300ms 收敛窗收同批）就是"够用集"，后续 host 候选永远不会被选中，正确性零损失而 ICE 段 **8s→0.38s**（生产 n=9 全部走快路径、中位 0.54s，无一打满兜底）。可推广原则：**很多"标准做法"的等待，等的是通用假设下的最坏情况；对服务端行为有确定性知识时，等待条件就可以收窄**——前提是兜底全部保留（null candidate / `complete` / 超时三信号仍在，正常网络行为不变）。配套判据：兜底超时每次被打满即主信号失效，值得显式标记 + 报警。
>
> 2026-10-02 修正（Voice Live 系列10 / 12）：本条"Azure 数字人 relay-only、胜出候选已知为 relay"的前提已被系列12 弱网探针推翻——开发机实测选中候选对为 srflx ↔ srflx 直连、未走 TURN，Azure 媒体服务器公网可达，拓扑是**直连优先、relay 保底**。"全量集→够用集"结论不变，但成立理由改为"两类候选同源"：Azure 只下发一台兼做 STUN 的 TURN，srflx 与 relay 来自同一次往返、host 必输，胜出者只可能是这两类之一；且 300 ms 收敛窗是规则的一部分而非余量（relay 比首个可用候选晚约 140 ms，n=3 两次胜出者正是窗内才到的 relay）。换多 STUN / TURN 或 host 可胜出的服务端，捷径失效。协议层展开见下方"ICE / STUN / TURN 速览"Claim。
