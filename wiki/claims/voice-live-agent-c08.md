---
title: "要获得数字人最佳体验才需要 WebRTC——WebSocket-only 并非必然被淘汰"
id: voice-live-agent-c08
tags:
  - wiki
  - claim
---

### Claim: 要获得数字人最佳体验才需要 WebRTC——WebSocket-only 并非必然被淘汰
- **ID**：voice-live-agent-c08
- **关于**：[[voice-live-agent]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-05-22｜支持｜[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]｜步骤：企业安全客户端下 WebRTC 不通时改走 WebSocket 下发数字人，实测可用
  - 推断｜2026-05-22｜支持｜[[WebSocket与WebRTC深度对比]]
- **复核**：2026-11-07 降级——依据：依据：Azure/VoiceLive/Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析.md 第 276 行起：数字人可改走 WebSocket 下发作为企业安全客户端下的降级；说明 WS 并非不可用，只是体验较差

> **修订说明（2026-11-07 降级）**：“WS 触顶必然升级”收窄为“要获得 avatar 的最佳体验才需要 WebRTC”
>
> 以下为原记录：
> WebSocket 传音频的缺陷：TCP 队头阻塞导致延迟抖动、丢包重传带来延迟尖峰、无法利用浏览器 AEC/NS、无 AV sync、无法支持 Avatar 视频。当场景从 demo 进入 production + avatar + low-latency 时，WebSocket 作为音频传输通道的技术天花板被触碰。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 50d2bdba
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 3e7a3cb3
