---
title: "Azure 数字人发送端已做 REMB 码率自适应，应用不重复实现；客户端没有带宽杠杆——SDP `b=AS` 被忽略、会话中 `session.update` 改码率被静默忽略，唯一杠杆是建会话时的 `session.avatar.video.bitrate`"
id: weak-network-adaptive-degradation-c01
tags:
  - wiki
  - claim
---

### Claim: Azure 数字人发送端已做 REMB 码率自适应，应用不重复实现；客户端没有带宽杠杆——SDP `b=AS` 被忽略、会话中 `session.update` 改码率被静默忽略，唯一杠杆是建会话时的 `session.avatar.video.bitrate`
- **ID**：weak-network-adaptive-degradation-c01
- **关于**：[[weak-network-adaptive-degradation]]
- **来源**：[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **最近核实**：2026-09-30
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]｜步骤：getStats 探针 + OS 层四档 UDP 限速真机实测

> SDP 协商到 `goog-remb` 加 `abs-send-time`（无 transport-cc），1080p 视频数字人随网络恶化 2382 → 1415 → 1053 → 718 kbps，全程贴着 `availableIncomingBitrate` 走——"让程序按带宽调码率"Azure 已经做了，重复实现只会互相打架。杠杆试验：客户端加 `b=AS:500` 后 1080p 仍以 1.9 Mbps 发送；连接后 12 秒经语音 WS 发 `session.update` 携带完整 `session.avatar` 对象改 `video.bitrate=400000`，Azure 回 `session.updated` 但回显仍 2000000、码率不变；服务端建会话时设 500 k 则 1080p 从 1.5 Mbps 降到 460 kbps、设 300 k 则照片数字人 645→276 kbps。顺带从回显拿到的默认值：`video.bitrate=2000000`、`gop_size=10`（25 fps 下每 0.4 秒一个关键帧，解释 3 Mbps 级突发）、`output_protocol=webrtc`。**说话与静音码率倒挂**：1080p 读题期间约 1.1~1.4 Mbps，`switch_to_idle` 后跳到 2.5~3.5 Mbps——数字人"听对方说话"的静音阶段是最贵的阶段，而对话大部分时间正是它；照片数字人无此现象，全程约 650 kbps。服务端 avatar 可调项复核：没有任何接收端缓冲参数（jitter buffer 归接收端，页面侧唯一入口是 `RTCRtpReceiver.jitterBufferTarget`），`video.codec` 目前仅 h264 且在"客户机器配置不可控"场景下 H.264 的普适硬解比 VP9/AV1 的编码效率更重要；`gop_size`（1~2000）/ `output_protocol=websocket` / `output_audit_audio` 三个字段与弱网直接相关但待验。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85（getStats 探针 + OS 层限速四档真机实测）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f7244015
