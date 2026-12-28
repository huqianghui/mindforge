---
title: "Global Secure Access"
created: "2026-10-24"
updated: "2026-11-23"
tags:
  - wiki
  - concept
  - networking
  - zero-trust
  - sse
  - entra
aliases:
  - "Microsoft Entra Global Secure Access"
  - "GSA"
  - "Entra Internet Access"
  - "Entra Private Access"
  - "微软 SSE"
related:
  - "[[ice-nat-traversal]]"
  - "[[realtime-protocol-selection]]"
  - "[[weak-network-adaptive-degradation]]"
  - "[[voice-live-agent]]"
---

# Global Secure Access（微软 SSE）

## 摘要

Global Secure Access（GSA）是微软的 SSE（Security Service Edge）方案，在 Microsoft Entra 管理中心统一入口下包含 **Entra Internet Access**（基于身份的 SWG，替代出口代理）与 **Entra Private Access**（ZTNA，替代远程接入 VPN）。与传统 VPN / 出口代理最大的不同是把网络访问策略和身份绑定：每个连接都带着"谁、什么设备、是否合规、风险多高"的上下文，可直接写进 Conditional Access（如合规网络检查、通用租户限制）。流量由四个转发 profile 决定是否接管，评估顺序 Microsoft → Private Access → Internet Access，都不匹配则走本地网络。

本页关心的是它作为**端点网络截获层**对应用的影响：macOS 客户端用系统扩展 + 透明应用代理截获流量、接管 DNS 并返回合成 IP。由此引出两类与应用开发直接相关的问题——UDP 一对多的端口语义被改写（WebRTC 直连与 relay 同断），以及 Private Access 的 DNS 后缀规则残留与经通道的建连开销（一整类 Azure 服务同时解析超时、每个新连接多约 1 秒）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[global-secure-access-c01]] GSA 的 Internet Access 本质是以 TCP 为中心的 Web 网关——UDP 支持不完整，实时媒体按设计就不该经过 SSE 隧道（可用 · active）
- [[global-secure-access-c02]] macOS 客户端上 GSA 把 UDP 端口钉在首个对端——判断受影响面只看"一个本地 UDP 端口是否对多个对端"（待验证 · active）
- [[global-secure-access-c03]] Private Access 在 macOS 上以 `/etc/resolver` 文件实现 DNS 接管——通道断开而规则未撤时，命中后缀的域名全部解析超时，只刷 DNS 缓存清不掉（已验证 · active）
- [[global-secure-access-c04]] 只截 `privatelink.*` 后缀不够，必须从父域名开始截——代价是同一后缀下的公网资源也被一并截获（可用 · active）
- [[global-secure-access-c05]] 经 Private 通道访问公网 Azure OpenAI 每个新连接多约 1.1~1.3 秒、大头在 TLS——`--resolve` 指 IP 也绕不开，因为 Private Access 还按 IP 段截获（已验证 · active）
- [[global-secure-access-c06]] 开着 GSA 时 SSH 到 Azure VM 连上即被 reset；给云上构建机下发命令改走管理面的 run-command，构建机不开任何入站端口（已验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——c02 含义修订：标题收窄为 macOS 客户端上的现象与判据，"实现局限而非安全策略"降为推断（用户裁决）
- 2026-12-28：/revalidate——复核 3 条：修订 1（c01）、待定 1（c02）、确认 1（c04）
- 2026-11-23：/extract-knowledge 收入系列 14，新增"GSA 下 SSH 被 reset、改走 run-command"一条；与 UDP、DNS 两个案例无关的第 3 个 GSA 主题，但 GSA 与公司出口策略未分离，0.5。

- 2026-10-16：HOLD——产品页成文但两篇来源围绕同一数字人案例，机制论断分散建模到 [[ice-nat-traversal]]、[[voice-live-agent]]、[[realtime-protocol-selection]]、[[weak-network-adaptive-degradation]]。复核阈值：出现与数字人案例无关的第 2 个 GSA 主题。
- 2026-10-24：建页（用户 AskUserQuestion 裁决）。触发：产品页新增第八节"案例二"，Private Access 的 DNS 规则残留与性能开销是与 WebRTC 无关的第 2 个 GSA 主题，命中 HOLD 复核阈值。选择以产品概念页而非通用 `security-service-edge` 页归口（目前仅 GSA 一款 SSE 产品有实测材料）；已分散在其他页的 Claim 不搬动，本页只收产品层机制与案例二，UDP 部分只保留判断标准、细节指向 [[ice-nat-traversal]]。`udp-port-pinning` 独立建页的 HOLD 不受影响（仍只一个产品复现）。

## 关联概念

- [[ice-nat-traversal]] — `constrains` macOS 客户端把 UDP 端口钉死在首个对端，破坏了"relay 保底"的隐含前提，直连与 relay 同断
- [[realtime-protocol-selection]] — `constrains` 企业网络下 UDP 语义不完整，迫使实时媒体准备只走 TCP 的降级（WebSocket 下发 / TURN over TLS 443）
- [[weak-network-adaptive-degradation]] — `constrains` "端口语义被改写"是需要单独识别的一级降级触发条件（E′ 级：新会话 WS 下发）
- [[voice-live-agent]] — `constrains` 经 Private 通道每个新连接多约 1 秒、每请求多约 300~400 ms，直接压缩实时语音的首字节预算

## 来源日记

- [[2026-10-14-周三]] — Voice Live 系列 17 与 GSA 产品页成文（数字人无画无声案例）
- [[2026-10-21-周三]] — 诊断 Azure OpenAI 全部报网络错误（Private Access 断开、`/etc/resolver` 规则残留），做 GSA 与直连的性能对比，产品页新增案例二
- [[Global-Secure-Access：微软SSE的设计与实时媒体问题]] — 产品定位、四个转发 profile、客户端截获机制、UDP 案例、DNS 案例与性能实测（2026-10-14 建，2026-10-21 新增第八节）
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — 端口钉死排查与复现脚本（2026-10-14）
- [[AKS-Agent-Runtime系列14：让PoC能交给别人部署]] — GSA 下 SSH 被 reset，构建机改走 run-command（2026-11-21）

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[global-secure-access]] `constrains` [[ice-nat-traversal]]｜—｜批准关系 [[global-secure-access]] `constrains` [[ice-nat-traversal]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 65cf2602
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[global-secure-access]] `constrains` [[realtime-protocol-selection]]｜—｜批准关系 [[global-secure-access]] `constrains` [[realtime-protocol-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 65cf2602
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[global-secure-access]] `constrains` [[voice-live-agent]]｜—｜批准关系 [[global-secure-access]] `constrains` [[voice-live-agent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 65cf2602
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[global-secure-access]] `constrains` [[weak-network-adaptive-degradation]]｜—｜批准关系 [[global-secure-access]] `constrains` [[weak-network-adaptive-degradation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 65cf2602
