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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-14｜支持｜[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
  - 官方文档｜2026-12-28｜支持｜[Known Limitations for Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations)｜Internet Access 不支持 QUIC，UDP 80/443 不能隧道；Windows 客户端 UDP 尚不支持、不支持 IPv6；iOS 高质量视频偶发停顿
  - 官方文档｜2026-12-28｜限定｜[How to manage the Internet Access profile](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile)｜默认获取策略仅 TCP 80/443；自定义获取可按需获取任意端口 UDP（通配目的地为预览）；QUIC 端到端转发仍不支持
- **复核**：2026-12-28 修订——依据：[Known Limitations for Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations)、[How to manage the Internet Access profile](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile)

> 官方已知限制：Internet Access "UDP isn't supported on this platform yet"；Windows/macOS 上 QUIC 不支持、UDP 80/443 不能隧道；iOS 端"播放高质量视频偶尔会卡顿"。Microsoft 365 网络连接原则要求延迟敏感流量（含 Teams 媒体 UDP 3478~3481）绕过代理与 VPN。危险区是**半接管**：Internet Access 全量接管后 DNS 已被接管（实测所有测试域名都解析成 `6.6.0.0/16` 合成 IP），UDP 却处理不好（默认获取策略只覆盖 TCP 80/443；自定义获取策略可按需获取任意端口的 UDP，通配目的地仍是预览，QUIC 端到端转发不支持）。另两条容易被忽略的行为：IPv6 不进隧道；被隧道流量的源 IP 变成 GSA 边缘节点（STUN 返回的公网地址就是 GSA 出口段）。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 90fb6717
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-10-24→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Known Limitations fo…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：判断仍成立（官方已知限制页仍写 QUIC 不支持、UDP 80/443 不能隧道、iOS 视频卡顿、IPv6 不进隧道），但官方现在有自定义获取策略可按需获取任意端口的 UDP（通配目的地为预览），"UDP 处理不好"需要带上这层限定。｜校验 cc3e17ea
