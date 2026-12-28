---
title: "macOS 客户端上 GSA 把 UDP 端口钉在首个对端——判断受影响面只看\"一个本地 UDP 端口是否对多个对端\""
id: global-secure-access-c02
tags:
  - wiki
  - claim
---

### Claim: macOS 客户端上 GSA 把 UDP 端口钉在首个对端——判断受影响面只看"一个本地 UDP 端口是否对多个对端"
- **ID**：global-secure-access-c02
- **关于**：[[global-secure-access]]
- **来源**：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]、[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]
- **首次出现**：2026-10-14
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-14｜旁证｜[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]｜步骤：同一台机器复现端口钉死，只支撑现象，不支撑"实现局限"的判断
  - 推断｜2026-10-14｜支持｜[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]
  - 官方文档｜2026-12-28｜限定｜[Known Limitations for Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations)｜官方只承认 UDP 支持不完整、客户端仅隧道 socket 发出的流量，未说明 UDP socket 与对端的绑定行为
- **复核**：2026-12-28 修订——依据：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]] 的 10-14 macOS 客户端复现（现象）、[Known Limitations for Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations)（官方只承认 UDP 不完整）

> **原论断**：UDP 端口钉死更像透明代理的实现局限而非刻意安全策略——判断受影响面只看"是否一个本地 UDP 端口对多个对端"
>
> **修订说明（2026-12-28 修订）**：原标题写"UDP 端口钉死更像透明代理的实现局限而非刻意安全策略——判断受影响面只看是否一个本地 UDP 端口对多个对端"，把有实测的现象与判据和一个推断放在一起。复核时官方只承认 UDP 支持不完整，不写实现细节，"实现局限而非安全策略"没有一手依据，降为正文里的推断；标题只留 10-14 在 macOS 客户端上复现过的部分。Windows 客户端未测。
>
> 以下为原记录：
>
> macOS 透明代理按"一个 socket 一条流"交给扩展，GSA 扩展为每条流 connect 一个只对首个目标的 socket，数据报自带的目标地址被忽略（客户端日志实测）。三点理由判为实现局限：UDP 正确粒度是五元组而非 socket；刻意的安全措施应丢弃而不是把发给 B 的数据送给 A；文档本身承认 UDP 不完整。受影响：WebRTC 类浏览器应用、依赖 NAT 穿越的 P2P、mesh VPN（被接管时）；不受影响：所有 TCP、一 socket 只对一台服务器的 UDP、基于 HTTP 自适应流的视频点播与直播——所以"看视频没问题、开视频会议有问题"。WebRTC 按 RFC 8445 拒收非请求地址的回包，是第一时间暴露问题的那一方；多数 UDP 程序不校验，数据可能被送错对端而未察觉。策略里判为 bypass 的 UDP 流仍由扩展自建 socket 发出、照样钉死，只配 bypass 不一定解决。对 ICE 的具体影响见 [[ice-nat-traversal]]。仅 macOS 客户端一例，Windows（LWF 驱动）未测。


> 2026-12-28 复核：上文"判为实现局限"的三点理由是推断，没有官方或一手依据；有实测的只是 macOS 客户端上的现象和"一个本地端口对多个对端"这条判据。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/旁证、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 901424ef
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-10-24→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 待定——依据：官方只承认 UDP 支持不完整，不写 so…；新增证据 官方文档/限定｜状态 stale→active｜待定：官方页面只确认 UDP 支持不完整（第三条理由），没有任何文字谈及 socket 绑定首个对端；"实现局限而非安全策略"与"受影响面判据"属实测推断，库内自 2026-10-14 后没有新的复测，本轮没有重新测，不能下"确认"。｜校验 9c87fc9f
- 2026-12-28 17:12｜/revalidate｜论断 UDP 端口钉死更像透明代理的实现局限而非刻意安全策略——判断受影响面只看"是…→macOS 客户端上 GSA 把 UDP 端口钉在首个对端——判断受影响面只看…；复核 2026-12-28 待定——依据：官方只承认 UDP 支持不完整，不写 so…→2026-12-28 修订——依据：Global-Secure-Access：…；引文改写｜不变｜修订：标题只保留有实测的现象与判据，"更像实现局限而非安全策略"降为正文里的推断（用户裁决）｜校验 5270e07a
