---
title: "GSA 的 Internet Access 本质是以 TCP 为中心的 Web 网关——UDP 支持不完整，实时媒体按设计就不该经过 SSE 隧道"
id: global-secure-access-c01
tags:
  - wiki
  - claim
---

### Claim: GSA 的 Internet Access 本质是以 TCP 为中心的 Web 网关——UDP 支持不完整，实时媒体按设计就不该经过 SSE 隧道
- **ID**：global-secure-access-c01
- **关于**：[[global-secure-access]]
- **来源**：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-14
- **最近更新**：2026-10-24
- **置信度**：0.8
- **状态**：active

> 官方已知限制：Internet Access "UDP isn't supported on this platform yet"；Windows/macOS 上 QUIC 不支持、UDP 80/443 不能隧道；iOS 端"播放高质量视频偶尔会卡顿"。Microsoft 365 网络连接原则要求延迟敏感流量（含 Teams 媒体 UDP 3478~3481）绕过代理与 VPN。危险区是**半接管**：Internet Access 全量接管后 DNS 已被接管（实测所有测试域名都解析成 `6.6.0.0/16` 合成 IP），UDP 却处理不好。另两条容易被忽略的行为：IPv6 不进隧道；被隧道流量的源 IP 变成 GSA 边缘节点（STUN 返回的公网地址就是 GSA 出口段）。
