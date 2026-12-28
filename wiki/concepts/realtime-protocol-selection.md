---
title: "Realtime Protocol Selection"
created: "2026-05-24"
updated: "2026-11-22"
tags:
  - wiki
  - concept
  - websocket
  - webrtc
  - protocol
  - realtime
  - voice-agent
aliases:
  - "实时通信协议选型"
  - "WebSocket vs WebRTC"
  - "Control Plane vs Data Plane"
related:
  - "[[voice-live-agent]]"
---

# Realtime Protocol Selection

## 摘要

实时语音 Agent 系统的协议选型核心是 **Control Plane（控制面）与 Data Plane（数据面）的分离**。WebSocket 定位为"系统控制总线"（TCP、可靠、JSON 事件/控制指令），WebRTC 定位为"实时传输通道"（UDP/SRTP、超低延迟、音视频帧）。两者不是替代关系而是协作——通过 SDP（会话描述协议）经由 WebSocket 信令完成协商后，WebRTC PeerConnection 承载媒体流。Azure Voice Live API 从 WebSocket-only 到双通道的演进证明：协议升级是产品成熟度驱动的必然结果。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[realtime-protocol-selection-c01]] WebSocket 是控制总线，WebRTC 是实时传输通道（可用 · active）
- [[realtime-protocol-selection-c02]] SDP 是"协商格式"而非通信协议，WebSocket 是其传输渠道（可用 · active）
- [[realtime-protocol-selection-c03]] Voice Live 事件主要走 WebSocket，DataChannel 非必需（待验证 · active）
- [[realtime-protocol-selection-c04]] WebSocket 传音频有五个结构性缺陷（待验证 · active）
- [[realtime-protocol-selection-c05]] 协议选型决策框架——场景驱动而非技术偏好（待验证 · active）
- [[realtime-protocol-selection-c06]] 渐进式架构升级是通用设计原则（待验证 · active）
- [[realtime-protocol-selection-c07]] ICE 门控快路径——等待目标从"全量集"收窄到"够用集"：对服务端行为有确定性知识时，等待条件可以收窄（兜底保留）（已验证 · active）
- [[realtime-protocol-selection-c08]] 媒体面/控制面的术语精确化与双通道的代价面——uplink 音频 WebRTC 化后后端收缩为"纯控制面"；音频播放路径分叉导致服务端 AEC 参考失配（可用 · active）
- [[realtime-protocol-selection-c09]] WebRTC 与 WebSocket 建连成本的差异本质是"对等"与"客户端-服务器"——WebRTC 在拓扑已退化为客户端-服务器时仍付 ICE 固定开销；TURN over TCP/443 是协议能力但 Azure 默认不下发 TCP 候选，"防火墙严格限 UDP → 只用 WebSocket"的选型条件获实测续证（可用 · active）
- [[realtime-protocol-selection-c10]] RTP / RTCP 与 UDP 的分工及弱网失效链——UDP 决定包怎么送到，RTP 决定包里是什么、何时播、丢了怎么知道；"丢了就丢了"是抖动缓冲 + FEC + 按需 NACK 而非放任；抖动缓冲 < RTT 时 NACK 迟到→GOP 报废，码率自适应调带宽不调包数；音视频同车则胖视频饿死音频；WebSocket 传 PCM 无 RTP 头，抖动直接变延迟累积（已验证 · active）
- [[realtime-protocol-selection-c11]] WebRTC 与 WebSocket 的差别远不止 UDP 换 TCP——丢包、编码、抖动缓冲、拥塞控制、发送节奏、媒体经不经过后端全都不同；最大的取舍是媒体直连后后端只剩签发 token 与信令，可观测性也随之不对称（待验证 · active）
- [[realtime-protocol-selection-c12]] 数字人也可以只走 WebSocket——avatar `output_protocol: websocket` 把音视频合成一路分片 MP4 经 `response.video.delta` 下发、整条链路无 ICE；"UDP 不可用 → 只用 WS"从"放弃数字人"变为"数字人改 WS 下发"，代价是 TCP 队头阻塞、约多 30% 流量、前端改 MSE（已验证 · active）

**说明本页关联的 Claim**

- [[ice-nat-traversal]] `grounds` 本页：[[realtime-protocol-selection-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 4 条：修订 1（c08）、降级 1（c09）、确认 2（c10 c12）
- **2026-08-16**：全部 6 条 Claims 证据停在 2026-05-24，距今 84 天超过 60 天线，维护标 stale，等新证据复核（复核素材已见 08-09 loop-weekly 语音三连发条目）。
- **2026-09-16**：注入 Voice Live 系列03 ICE 门控 Claim（"全量集→够用集"）——页面获得首条生产实测级 WebRTC 协议工程续证，脱离全 stale 状态；sufficient-set-waiting 按裁决不独立建页，原则收入本条。
- **2026-10-02**：ICE 门控 Claim 的"relay-only"前提按系列12 探针实测加修正注（直连优先、relay 保底，成立理由改为"两类候选同源 + 收敛窗是规则一部分"）；注入系列10 / 11 / 12 三条 Claim（ICE / STUN / TURN 速览；对等 vs 客户端-服务器的建连成本本质 + Azure 只下发 UDP TURN 对"限 UDP → 只用 WS"选型条件的续证；RTP/RTCP 分工与弱网失效链对"WS 传音频五缺陷"的机制续证）。ICE / STUN / TURN 协议层压成一条速览 Claim 收入本页（extract 曾自主建 ice-nat-traversal 页，用户裁决暂不建、撤回），弱网降级实施归 [[weak-network-adaptive-degradation]]。
- **2026-10-11**：用户读完 Voice Live 系列16 后解除 ice-nat-traversal HOLD——ICE / STUN / TURN 速览 Claim 迁出至 [[ice-nat-traversal]]（本页只留选型层）；注入系列16 一条 Claim（WebRTC 与 WS 的全维度差别、媒体直连后的后端职责重设计、可观测性不对称与 WS 分层工具）。
- **2026-10-16**：注入系列17 一条 Claim（avatar `output_protocol: websocket` 实测可用），**更正** 10-02 Claim 里"UDP 封死唯一兜底是重建不带 avatar 的会话"——数字人可经 WS 以分片 MP4 下发保留，选型从"放弃数字人"变为"默认 WebRTC、建连失败降级 WS 下发"。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、长效 4
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1

## 关联概念

- [[voice-live-agent]] — `part-of` 协议选型是 Voice Live Agent 架构的基础设施层决策

## 来源日记

- [[2026-05-22-周五]] — 整理 WebSocket 与 WebRTC 深度对比文章
- [[WebSocket与WebRTC深度对比]] — 核心来源
- [[Voice-Live系列03：数字人出场延迟优化]] — ICE 门控快路径根因剖析与生产实测（Trickle vs Vanilla ICE、"全量集→够用集"）
- [[Voice-Live系列10：ICE、STUN与TURN]] — 对等 vs 客户端-服务器、ICE 必要成本定位、RTP/RTCP 与 UDP 分工、relay 定位四处校正
- [[Voice-Live系列11：自建TURN中继]] — TURN 非联邦、`ice_servers` 替换入口与六项要求、何时值得自建
- [[Voice-Live系列12：数字人弱网表现]] — srflx↔srflx 直连实测、UDP-only TURN 与 UDP 封锁行为、弱网失效链与音视频同车、Opus 时钟标签
- [[2026-09-30-周三]] — 系列10/11/12 成文与"直连推翻 relay-only"修正记录
- [[Voice-Live系列16：传输层概念对齐]] — WebRTC vs WS 全维度对比、媒体直连的架构代价、WS 分层观测工具；ICE 部分归 [[ice-nat-traversal]]
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — avatar 走 WS 下发实测、TCP 一对一不受端口钉死影响

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 realtime-protocol-selection `part-of` voice-live-agent｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 5d7bf17b
