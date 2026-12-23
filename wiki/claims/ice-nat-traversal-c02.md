---
title: "ICE / STUN / TURN 速览——三类候选是三个视角的地址，一次性信令（Vanilla ICE）逼出门控，\"够用集\"捷径成立的前提是\"两类候选同源\"且 300 ms 收敛窗是规则一部分；TURN 不是联邦网络，自建只替换浏览器一侧、默认中继是默认答案"
id: ice-nat-traversal-c02
tags:
  - wiki
  - claim
---

### Claim: ICE / STUN / TURN 速览——三类候选是三个视角的地址，一次性信令（Vanilla ICE）逼出门控，"够用集"捷径成立的前提是"两类候选同源"且 300 ms 收敛窗是规则一部分；TURN 不是联邦网络，自建只替换浏览器一侧、默认中继是默认答案
- **ID**：ice-nat-traversal-c02
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列10：ICE、STUN与TURN]]、[[Voice-Live系列11：自建TURN中继]]、[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-11
- **最近核实**：2026-09-30
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列10：ICE、STUN与TURN]]｜步骤：真机抓 SDP 与 onicecandidate 事件，对照三类候选
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列11：自建TURN中继]]
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]
  - 规范｜2026-09-30｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)

> **三类候选**：**host** 本机网卡（局域网门牌，零往返，只有同局域网对端能用）/ **srflx** STUN 反射出的公网出口（小区大门，一次 UDP 往返，要 NAT 放行入向）/ **relay** TURN 分配的中继端口（邮局信箱，谁都寄得到、多一跳）。STUN（RFC 8489）只"照镜子"产出 srflx；TURN（RFC 8656）在其上加 Allocate / Permission，承载全部媒体产出 relay，要带宽与短期 HMAC 凭据。SDP 里每个候选一行 `a=candidate:… typ host|srflx|relay`，`priority` 量级 host 2.1e9 > srflx 1.7e9 > relay 4e7。**门控为什么存在**：Trickle ICE（RFC 8838）的前提是信令通道能反复双向传；Azure 数字人 offer 经 `session.avatar.connect` 只发一次、没有补发消息，退回 Vanilla ICE——一个包必须自带所有会用到的候选，发前必须等"胜出者进包"。"先到先得"不成立：先到的 host 恰恰必输。"等 `complete`"是教科书解，但 `complete` 的语义是"所有网卡都了结"，被悬着的 VPN 网卡绑架到 8 秒兜底。**捷径的前提**：Azure 只下发一台兼做 STUN 的 TURN，srflx 与 relay 来自同一次往返、host 必输，胜出者只可能是这两类之一；relay 稳定晚约 140 ms（n=3），300 ms 收敛窗兜住的是同一次往返内两个候选的到达间隔，不是冗余保险；`iceTransportPolicy: "relay"` 不是解——门控的关键是"不等最坏的网卡"而非"少收集"。ICE 的必要成本只有几百毫秒加一次到中继的往返，那 7.6 秒是等待策略不是 ICE。**TURN 非联邦**（系列11）：一台 TURN 只做转发，自建 TURN（如 coturn）通过 `session.avatar.ice_servers` 传入即原样回显、只替换浏览器一侧的中继，前提是你的 TURN 能出向到达 Azure answer 里的候选；六项要求（公网可达 UDP 3478 + TCP/TLS 443、短期 HMAC 凭据后端现算、允许对端为 Azure 公网地址、按并发 × 码率预留配额、放在两端之间、真实证书）、三处验证（`session.updated` 回显、`getStats()` 选中对的 relay 地址、TURN 日志）。**默认中继零运维且含在分钟费里**，只在出向白名单只允许自家域名 / 合规要求媒体经自有基础设施 / 客户离 Azure 中继接入点很远三种情况下值得自建。
>
> 本条 2026-10-02 曾压缩收入 [[realtime-protocol-selection]]（用户当时裁决暂不建本页）；2026-10-11 用户读完系列16 后解除 HOLD，原样迁回本页。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持、推断/支持、规范/支持｜等级 （无）→已验证；置信度 0.8（RFC 8445 / 8489 / 8656 / 8838 核对 + 真机 SDP / `onicecandidate` 抓取；收敛窗 n=3 单一网络；自建 TURN 部分为文档核对尚未实施，0.7）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d2c9ffd4
