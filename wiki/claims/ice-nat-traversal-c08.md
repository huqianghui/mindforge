---
title: "\"relay 保底\"有一个隐含前提——浏览器的同一个本地 UDP 端口能分别到达多个对端；SSE 客户端把端口钉死在首个对端时，直连与 relay 在同一个原因上一起断，应用侧（下发 IP、强制 relay）都绕不开"
id: ice-nat-traversal-c08
tags:
  - wiki
  - claim
---

### Claim: "relay 保底"有一个隐含前提——浏览器的同一个本地 UDP 端口能分别到达多个对端；SSE 客户端把端口钉死在首个对端时，直连与 relay 在同一个原因上一起断，应用侧（下发 IP、强制 relay）都绕不开
- **ID**：ice-nat-traversal-c08
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]、[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-14
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-14｜支持｜[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]｜步骤：同一台 macOS 设备复现 + 同一 socket 多目标对照 + GSA 客户端日志佐证；Windows 未测
  - 推断｜2026-10-14｜支持｜[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **复核**：2026-11-16 确认——依据：来源 [[Global-Secure-Access：微软SSE的设计与实时媒体问题]]（2026-10-21 修订），修订后原文仍含本条的数字与结论

> ICE 用**一个本地端口**同时和三个对端通信：TURN（STUN 拿 srflx、Allocate）、TURN 以 `300 Try-Alternate` 重定向的备用服务器（拿 relay）、媒体服务器（连通检查）。Chrome 对每个回包核对两件事：事务 ID 对得上、**回包来自请求发往的那个地址**（RFC 8445 的防伪造要求）。macOS 透明代理把应用的一个 UDP socket 当作一条"流"交给扩展，Global Secure Access 扩展按第一个数据报的目标建流、做一次转发决定、自建 socket 并 `connect` 到该目标——之后同一应用 socket 发往任何地址的包都送到首个对端，回包也显示来自它。后果：发往备用 TURN 的 Allocate 被送回原 TURN、回包源不符被丢 → **没有 relay**；连通检查被送到 TURN、当无关响应丢弃 → `reqSent` 一直涨、`respRecv=0`，约 15 秒 `ice=failed`，DTLS 从未开始。这和"relay 是企业网保底"不矛盾：常见企业网问题是"出向 UDP 到媒体服务器被挡、TURN 可达"，保底接得住；这次是**端口语义被改**，保底依赖的前提不成立。应用侧无效：后端把 ICE 域名解析成 IP 下发无效（钉死与地址是否合成无关）；`iceTransportPolicy: "relay"` 无效（绕不开 300 重定向）；GSA 策略里配 bypass 也不一定有效（bypass 的 UDP 流同样由扩展代发、照样钉死）。**测量纪律**：每个目标新开 socket 的系统层 STUN 测试天然绕开钉死、会全部正常而误判"网络没问题"，必须用**同一个 socket 依次发往多个目标**的对照（发往无服务 IP 也收到回复 = 包被转发给首个对端，而非仅回包地址被改写）。凡"一个端口对多个对端"的 UDP 都在影响面内（浏览器 WebRTC、P2P/NAT 穿越、mesh VPN），一对一的 TCP 与单服务器 UDP 不受影响——所以"看视频没问题、开视频会议就有问题"。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.8（同一台 macOS 设备实测复现 + 同 socket 多目标对照 + GSA 客户端日志佐证；Windows 客户端未测）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 eb111c61
