---
title: "ICE 的五件事与 STUN / TURN 服务器无关——选路、连通性检测（学 prflx）、对端同意（consent freshness）、保活、换网（ICE restart）；STUN、TURN 服务器只用来多找候选，ICE 是验证并维持路径的机制"
id: ice-nat-traversal-c05
tags:
  - wiki
  - claim
---

### Claim: ICE 的五件事与 STUN / TURN 服务器无关——选路、连通性检测（学 prflx）、对端同意（consent freshness）、保活、换网（ICE restart）；STUN、TURN 服务器只用来多找候选，ICE 是验证并维持路径的机制
- **ID**：ice-nat-traversal-c05
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列16：传输层概念对齐]]
- **首次出现**：2026-10-08
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-08｜支持｜[[Voice-Live系列16：传输层概念对齐]]
  - 规范｜2026-10-08｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)
  - 规范｜2026-10-08｜支持｜[RFC 7675 STUN Usage for Consent Freshness](https://www.rfc-editor.org/rfc/rfc7675)
- **复核**：2026-11-16 确认——依据：来源 [[Voice-Live系列16：传输层概念对齐]]（2026-10-14 修订），修订后原文仍含本条的数字与结论

> "没有 STUN 服务器"不等于"没有 STUN 协议"。① **选路**：一台电脑有多个出口（Wi-Fi、有线、VPN、IPv4、IPv6），每个都是 host 候选，要逐一检测选最好的；② **连通性检测**：浏览器直接向对端候选发 STUN Binding Request（用 STUN 协议，不经 STUN 服务器），对端从包里学到映射地址（prflx）并回包；③ **对端同意（RFC 7675）**：浏览器绝不向没回应过 ICE 检测的地址发媒体，约每 5 秒复核一次——否则网页 JS 就能让浏览器向任意 IP 发 UDP 洪泛；ufrag / pwd 认证检测包，DTLS 握手与之绑定；④ **保活**：UDP 无连接，NAT 映射会过期；⑤ **换网**：Wi-Fi 切 4G 时 ICE restart 换路，不必重建会话。这回答了"一端明明是服务器、没有 STUN / TURN 服务器为什么还要 ICE"——安全（consent）与移动性（restart）这两件事 WebSocket 由 TCP 连接语义天然承担，UDP 上必须由 ICE 显式做。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、规范/支持、规范/支持｜等级 （无）→可用；置信度 0.85（RFC 8445 / RFC 7675 查证）→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9bbf7b38
