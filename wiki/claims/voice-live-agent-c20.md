---
title: "数字人弱网表现的事实清单与两条 Azure 硬约束——Azure 已做码率自适应、静态杠杆只能建会话时定（bitrate，另有 resolution / crop / scene）、1080p 一帧解不出仍吃带宽、胖视频饿死同车音频、关画面保声音、上行自伤、UDP 封锁无画无声；`session.avatar.connect` 每会话一次与 avatar 创建速率限制决定\"关画面立即、开画面冷却\""
id: voice-live-agent-c20
tags:
  - wiki
  - claim
---

### Claim: 数字人弱网表现的事实清单与两条 Azure 硬约束——Azure 已做码率自适应、静态杠杆只能建会话时定（bitrate，另有 resolution / crop / scene）、1080p 一帧解不出仍吃带宽、胖视频饿死同车音频、关画面保声音、上行自伤、UDP 封锁无画无声；`session.avatar.connect` 每会话一次与 avatar 创建速率限制决定"关画面立即、开画面冷却"
- **ID**：voice-live-agent-c20
- **关于**：[[voice-live-agent]]、[[weak-network-adaptive-degradation]]
- **关于关系**：[[weak-network-adaptive-degradation]] `addresses` [[voice-live-agent]]
- **来源**：[[Voice-Live系列12：数字人弱网表现]]、[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]｜n=6（真机四档 UDP 限速 + 六轮端到端验证）
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **复核**：2026-12-21 修订（冲突 #1）——依据：[[realtime-protocol-selection-c12]]（系列17 实测 avatar 经 WS 下发可用），第 ⑦ 条补上 WS 下发数字人这条路，"唯一兜底"的说法更正

> 七条已确认事实：① Azure 发送端协商 REMB 并随接收端估计自动降码率（1080p 2382→718 kbps），应用不重复做；② 客户端 `b=AS` 被忽略、会话中 `session.update` 改 `avatar.video.bitrate` 被静默忽略，码率只能建会话时定；③ 1% 丢包 + RTT 约 600 ms 下 1080p 一帧解不出却仍吃约 1 Mbps（抖动缓冲 369 ms < RTT，NACK 迟到，GOP 报废），`freezeCount` 为 0 是假象，同档位 512×512 照片数字人照播；④ 画面与声音共用一条 RTP 传输，3% 丢包下 1080p 死前原始补偿率 31%、关视频轨后 2.5%、RTT 少 340 ms，两轮复现；⑤ 关画面留声音可行（保留 `m=video` 但 `a=inactive`，去掉 `m=video` 被拒）但只能建连时定；⑥ 麦克风上行 PCM16 24 kHz 加封装 540~680 kbps 在 300 kbps 上行下挤死自己的 SDP（自伤），降 16 kHz 消除且 A/B 词错误率均 0.0%；⑦ Azure 只下发 UDP 3478 TURN 无 TCP 候选，UDP 被封既无画面也无声音（avatar 模式下 WS 上不发 `response.audio.delta`），现行兜底（[[weak-network-adaptive-degradation]] 第 4 步）是重建不带 avatar 的会话让 PCM 走 WS，但它不再是唯一出路：avatar 设 `output_protocol: websocket` 后音视频以分片 MP4 经 WS 下发、无 ICE（系列17 在端口被改写的企业网络下实测可用，见 [[realtime-protocol-selection]]），UDP 封死时也可先试这条路保留数字人，其弱网表现待重测。（2026-12-21 按冲突 #1 修订，原写法把"重建不带 avatar 的会话"当成唯一兜底）**照片数字人的码率优势只约 2.4 倍**（645 vs 1548 kbps）而非一个数量级——修正系列05 / 11 口径，真正差异是每帧 1~2 包 vs 5 包以上带来的可解码性；原「说话 / 静音码率倒挂（静音期 2.5~3.5 Mbps 最贵）」结论**已于 2026-10-03 作废且不再复测**：两次复现均持平（约 1.6~1.8 Mbps），差别在读题期 12.5 fps / 每帧 17 KB 对静音期 25 fps / 每帧 8 KB，乘积持平，下游不再按静音期突发取值。「唯一杠杆是 bitrate」也已更正：SDK 生成模型里 `VideoParams` 还有 `resolution` / `crop`，`AvatarConfig.scene` 的 `zoom` 已实测有效（0.78 得头肩像）。**前提是 RTT 约 300 ms 起**（亚洲到 Sweden Central），用户在区域附近则同样丢包率不触发——这就是同区域 Azure Virtual Desktop 跑浏览器演示效果更好的机制，选离用户最近的数字人区域比任何码率调优更有效。**两条硬约束**（落地才撞到）：`session.avatar.connect` 每会话只接受一次、中途不可重协商（再发 offer 回 "WebRTC connection is in connected state"），开关画面都要重建整条会话约 5 秒；avatar 会话创建有速率限制（精测每滚动 60 秒最多新建 3 个、关闭不退还；早先「约 20 秒」是错误反推，2026-10-03 更正），被拒会耗尽重连预算把会话打成"语音不可用"——与系列02 备忘的配额不是同一限制（单会话最长 60 分钟、数字人说话态 30 分钟 / 空闲 5 分钟、每资源 30 新连接/分钟；移动端 iOS Safari autoplay 与蓝牙回声不在已验证范围）。由此降级必须不对称：关画面立即、开画面冷却 60 秒且失败门槛 45→90→180 翻倍。实施形态（P0~P4 全自动、A~E 五级网络基线、免阈值主触发、六轮真机实践）归方法页 [[weak-network-adaptive-degradation]]；ICE 候选与直连 / 中继拓扑归 [[realtime-protocol-selection]]。五条明确不做：不给用户选网络档位、不自己实现码率自适应、不用 `b=AS`、不用冻结次数当健康指标、上行不改走 WebRTC（官方 WebRTC 模式不支持 avatar）。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.85（2026-09-30 真机四档 UDP 限速 + 落地回填 + 六轮端到端验证；2026-10-03 速率限制与可调字段两处更正）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8b86e29c
