---
title: "ICE-lite（只公布 host、只应答、固定 controlled、SDP 带 `a=ice-lite`）是给始终公网可达一端的精简实现；云上 1:1 NAT 的 full ICE 服务器会公布 srflx——Azure 数字人对端候选实测为 srflx 且主动发 12 次检测，基本排除 ICE-lite"
id: ice-nat-traversal-c06
tags:
  - wiki
  - claim
---

### Claim: ICE-lite（只公布 host、只应答、固定 controlled、SDP 带 `a=ice-lite`）是给始终公网可达一端的精简实现；云上 1:1 NAT 的 full ICE 服务器会公布 srflx——Azure 数字人对端候选实测为 srflx 且主动发 12 次检测，基本排除 ICE-lite
- **ID**：ice-nat-traversal-c06
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列16：传输层概念对齐]]、[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-10-08
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-08｜支持｜[[Voice-Live系列16：传输层概念对齐]]｜n=2（两条独立实测证据；以 SDP answer 无 a=ice-lite 定案尚未抓取）
  - 推断｜2026-10-08｜支持｜[[Voice-Live系列12：数字人弱网表现]]
  - 推断｜2026-10-08｜限定｜作者判断｜最终以 SDP answer 无 a=ice-lite 定案，尚未抓取
- **复核**：2026-11-16 确认——依据：来源 [[Voice-Live系列16：传输层概念对齐]]（2026-10-14 修订），修订后原文仍含本条的数字与结论

> full ICE（浏览器）收集 host / srflx / relay、主动检测、与 lite 对接时一定 controlling；ICE-lite（媒体服务器）只列网卡上绑定的地址、不问 STUN 不申请 TURN、不主动发检测只回应。lite 够用的原因：客户端在 NAT 后无所谓，它主动发检测过来，服务器从包里看到真实源地址（prflx）照着回即可；前提是必须真的公网可达。lite 常加一条 `tcptype passive` 的 host 候选（ICE-TCP，RFC 6544）给 UDP 被封的客户端兜底。**云上特例**：网卡只有内网 IP、公网 IP 是平台 1:1 NAT 映射——lite 服务器配"对外宣告地址"把公网 IP 当 host 写（对端看到 `typ host`），full ICE 服务器经 STUN 或静态映射得公网 srflx（对端看到 `typ srflx`）。开源对照：mediasoup 只支持 lite（announced address）、Janus 两种都支持并有 1:1 NAT 配置、Jitsi Videobridge 用 full ICE。**Azure 判定**：系列12 探针测到 srflx ↔ srflx、系列16 截图对端 `srflx` 且"STUN requests received / responses sent = 12 / 12"——lite 一端不主动发起检测，两条证据合起来 Azure 更像云上 1:1 NAT 后的 full ICE。推论：若如此，"Azure 只应答、浏览器包办选路"不成立，relay 胜出问题必须按两端都在检测分析。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持、推断/限定｜等级 （无）→已验证；置信度 0.7（两条独立实测证据；最终以 SDP answer 无 `a=ice-lite` 定案，尚未抓取）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b6146381
