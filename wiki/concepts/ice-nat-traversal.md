---
title: "ICE NAT Traversal"
created: "2026-10-11"
updated: "2026-10-16"
tags:
  - wiki
  - concept
  - webrtc
  - ice
  - networking
  - voice-agent
aliases:
  - "TURN"
  - "STUN"
  - "ICE NAT 穿透"
  - "ICE / STUN / TURN"
  - "Interactive Connectivity Establishment"
related:
  - "[[realtime-protocol-selection]]"
  - "[[voice-live-agent]]"
  - "[[weak-network-adaptive-degradation]]"
---

# ICE NAT Traversal（ICE NAT 穿透）

## 摘要

ICE（Interactive Connectivity Establishment，RFC 8445）是 WebRTC 建连前回答"双方到底用哪一对地址互发 UDP 包"的机制：两端各自收集候选（host / srflx / relay，外加检测中学到的 prflx）、经信令交换、两两配对、并行发 STUN 检测、由 controlling 一方选定一对，之后持续做对端同意与保活。STUN 与 TURN 服务器只负责"多找候选"（srflx / relay），ICE 本身无论有无服务器都要跑——WebRTC 没有"跳过 ICE"的模式。

这套机制**属于 WebRTC 而不属于数字人**：在 Voice Live 里只有数字人默认走 WebRTC，所以看起来像数字人带进来的。本页收齐 Voice Live 系列10（候选类型与一次性信令门控）、系列11（自建 TURN）、系列16（两端对称、五件事、ICE-lite 判定与验证方法）的协议层知识；协议选型（WS vs WebRTC 何时选谁）留在 [[realtime-protocol-selection]]，弱网降级实施归 [[weak-network-adaptive-degradation]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ice-nat-traversal-c01]] ICE / STUN / TURN 属于 WebRTC 而不属于数字人——纯语音 WS 四者全无，语音改走 WebRTC 则 ICE 必有、STUN / TURN 取决于服务端下发；不配 TURN 能通但无 relay 保底（可用 · active）
- [[ice-nat-traversal-c02]] ICE / STUN / TURN 速览——三类候选是三个视角的地址，一次性信令（Vanilla ICE）逼出门控，"够用集"捷径成立的前提是"两类候选同源"且 300 ms 收敛窗是规则一部分；TURN 不是联邦网络，自建只替换浏览器一侧、默认中继是默认答案（已验证 · active）
- [[ice-nat-traversal-c03]] 候选是"接收地址"不是源地址；host 与 srflx 共用同一个本地 socket（base）；prflx 是对端从检测包学到的地址；STUN 与 TURN 候选同时收集——"直连优先、relay 保底"是选择顺序而非时间顺序（可用 · active）
- [[ice-nat-traversal-c04]] ICE 两端对称——一条路径 = 我的候选 × 对端的候选，controlling 方 nominate；候选对优先级由 min(G, D) 主导，所以只要一端是 relay 整对就排后，但排序只决定"都通时选谁"，实测 UDP 通的网络上 relay 4 次胜出 3 次（已验证 · active）
- [[ice-nat-traversal-c05]] ICE 的五件事与 STUN / TURN 服务器无关——选路、连通性检测（学 prflx）、对端同意（consent freshness）、保活、换网（ICE restart）；STUN、TURN 服务器只用来多找候选，ICE 是验证并维持路径的机制（可用 · active）
- [[ice-nat-traversal-c06]] ICE-lite（只公布 host、只应答、固定 controlled、SDP 带 `a=ice-lite`）是给始终公网可达一端的精简实现；云上 1:1 NAT 的 full ICE 服务器会公布 srflx——Azure 数字人对端候选实测为 srflx 且主动发 12 次检测，基本排除 ICE-lite（已验证 · active）
- [[ice-nat-traversal-c07]] 验证 ICE 实际走了哪条路只看 nominated 候选对两端的 candidateType——webrtc-internals / getStats 几分钟内可读；TURN 可达性用 `iceTransportPolicy: "relay"` 单独探测，不必开整场会话（已验证 · active）
- [[ice-nat-traversal-c08]] "relay 保底"有一个隐含前提——浏览器的同一个本地 UDP 端口能分别到达多个对端；SSE 客户端把端口钉死在首个对端时，直连与 relay 在同一个原因上一起断，应用侧（下发 IP、强制 relay）都绕不开（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[realtime-protocol-selection-c09]] WebRTC 与 WebSocket 建连成本的差异本质是"对等"与"客户端-服务器"——WebRTC 在拓扑已退化为客户端-服务器时仍付 ICE 固定开销；TURN over TCP/443 是协议能力但 Azure 默认不下发 TCP 候选，"防火墙严格限 UDP → 只用 WebSocket"的选型条件获实测续证（可用 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[realtime-protocol-selection]]：[[realtime-protocol-selection-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- **2026-10-02**：extract 首次自主建本页（5 Claims），用户以"暂时不建，没怎么看懂"撤回，内容压成一条速览 Claim 收入 [[realtime-protocol-selection]]，登记 LOOP_STATE HOLD。
- **2026-10-11**：用户读完 Voice Live 系列16（传输层概念对齐前置篇）后解除 HOLD 建页——速览 Claim 原样迁回本页，新增系列16 的六条 Claim（归属 WebRTC 非数字人 / 候选四个易混点 / 两端对称与优先级公式 / 五件事 / ICE-lite 判定 / 验证方法）。修正一处旧认知：10-02 速览里"Azure 只应答、浏览器包办选路"的隐含假设，被"对端主动发检测、基本非 lite"推翻。
- **待验**（系列16 第九节）：relay 在直连可行时为何胜出；SDP answer 是否 `a=ice-lite`；封 UDP 后经 TURN TCP / TLS 能否恢复画面；Voice Live 语音 WebRTC 是否下发 TURN。
- **2026-10-16**：注入系列17 + GSA 产品页的"端口钉死"Claim——给"直连优先、relay 保底"补上隐含前提（同一端口可分别到达多个对端），并补一条测量纪律（同 socket 多目标对照）。排查过程中两条中间解释被推翻：①"Chrome 解析不了 TURN 域名"——`701` / `-105` 只出现在 IPv6 端口，是 GSA 不处理 IPv6 的噪声；②"回包源地址与合成 IP 不一致"——只能解释一次现象，同 socket 对照才定位机制。新待验：钉死是否有空闲超时、Windows（LWF 驱动）是否同样、自建不做重定向的 TURN over TLS 443 能否绕开。

## 关联概念

- [[realtime-protocol-selection]] — `grounds` ICE 的固定开销与 UDP 依赖是"WS vs WebRTC"选型条件（限 UDP → 只用 WS、建连成本差异）的协议层根据
- [[weak-network-adaptive-degradation]] — `grounds` 候选类型即客户网络分段测点、UDP 封锁无画无声是降级决策表的输入
- [[voice-live-agent]] — `part-of` 数字人 WebRTC 下行通道的建连层

## 来源日记

- [[2026-10-08-周四]] — 进一步了解 WebRTC 协议，成文系列16 并补 ICE-lite / webrtc-internals 截图解读 / WS 分层工具
- [[Voice-Live系列10：ICE、STUN与TURN]] — 候选三类型、一次性信令与门控、只下发一台 TURN
- [[Voice-Live系列11：自建TURN中继]] — TURN 非联邦、自建六项要求与三处验证
- [[Voice-Live系列12：数字人弱网表现]] — srflx↔srflx 直连实测
- [[Voice-Live系列16：传输层概念对齐]] — 核心来源
- [[2026-10-14-周三]] — 诊断 GSA 下数字人无画无声，成文系列17 与 GSA 产品页
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — 端口钉死、同 socket 多目标对照、Chrome 侧验证工具箱
- [[Global-Secure-Access：微软SSE的设计与实时媒体问题]] — 透明代理按 socket 建流、客户端日志证据、影响面

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ice-nat-traversal `part-of` voice-live-agent｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8e9cb132
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[ice-nat-traversal]] `grounds` [[weak-network-adaptive-degradation]]｜—｜批准关系 [[ice-nat-traversal]] `grounds` [[weak-network-adaptive-degradation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8e9cb132
