---
title: "Weak-Network Adaptive Degradation"
aliases:
  - "弱网自适应降级阶梯"
  - "Weak Network Degradation Ladder"
  - "Graceful Degradation for Avatar WebRTC"
  - "Network Grade A-E Baseline"
  - "关画面保声音"
created: "2026-10-02"
updated: "2026-10-16"
tags:
  - wiki
  - method
  - voice
  - webrtc
  - avatar
  - networking
  - performance
method_type: "layered-strategy"
related_concepts:
  - "[[voice-live-agent]]"
  - "[[realtime-protocol-selection]]"
  - "[[generation-evaluation-separation]]"
  - "[[compute-locus-spectrum]]"
related_methods:
  - "[[pre-run-three-number-accounting]]"
---

# Weak-Network Adaptive Degradation（弱网自适应降级阶梯）

## 摘要

解决的问题：云端渲染推流的数字人（音频与视频同走一条 WebRTC 传输）部署到客户办公网后，丢包 1% 到 3%、RTT 几百毫秒的弱网会让 1080p 画面一帧都解不出却仍吃约 1 Mbps，并把同车的说话声饿到三分之一由丢包隐藏算法合成——用户听不清题目，会话直接作废。核心思路有四条：① **码率自适应 Azure 发送端已做**（REMB 反馈，2382→718 kbps 贴着接收端估计走），应用不重复实现，唯一静态杠杆是建会话时的 `session.avatar.video.bitrate`；② 应用层只做**形态决策**——"要不要脸"这个布尔值，而不是调码率：开场前先测 UDP 门加 RTT / 丢包 / 下行三个数对号入座 A 到 E 级定起始形态，运行时用**免阈值主触发**（视频字节在涨而解码帧不增）立刻关画面保声音；③ 两条 Azure 硬约束（`session.avatar.connect` 每会话只接受一次、avatar 会话创建有速率限制）决定降级必须**不对称**——关画面立即、开画面冷却 60 秒且失败门槛翻倍；④ UDP 被整个封死时既无画也无声，兜底是重建不带 avatar 的会话让音频以 PCM 走 WebSocket。

它是 [[pre-run-three-number-accounting]]"开跑前先算三个数"纪律在网络基线上的同构：先用一次 60 秒探针会话读出三个数，再决定形态与配置，而不是让用户先看一段卡死的画面再被降级。全部数字来自 2026-09-30 真机实测（亚洲开发机到 Sweden Central，无限速 RTT 约 300 ms，OS 层 UDP 限速四档），实测锚点与推导区间分开标。

## 适用条件

- **前置依赖**：浏览器侧可读 `RTCPeerConnection.getStats()`（inbound-rtp / candidate-pair）；应用能重建整条会话（WS + WebRTC）并恢复轮次状态；有 OS 层限速台架（macOS dnctl + pfctl，只限 UDP）做复现——Chrome DevTools 网络限速不影响 WebRTC 的 UDP 媒体。
- **适用场景**：音视频同走一条 RTP 传输的云端渲染数字人；用户到媒体服务器 RTT 约 300 ms 起（跨区域）；客户办公网（共享上行、VPN、1% 到 3% 丢包）。
- **不适用场景**：纯 WebSocket 音频会话（无 WebRTC 媒体面，失效链不存在）；用户与媒体服务器同区域、RTT 几十毫秒（1% 丢包下重传仍落在抖动缓冲内，1080p 不会死，直接 A 级）；Azure 若放开会话中重协商或下发 TCP TURN 候选，步骤 3 与步骤 5 需重审。

## 步骤

### Step 1: 开场前探测与定级（P2）

- **输入**：一次 60 秒探针会话（说明页预热阶段顺带采样，或交付前在客户真实座位真实时段跑）。
- **操作**：先过 **UDP 3478 门**（avatar 连接能否到 connected；ICE 候选里是否出现 srflx 或 relay）；再读三个数——candidate-pair `currentRoundTripTime` 取 p95、音频轨 `packetsLost/(packetsReceived+packetsLost)`、`availableIncomingBitrate` 取 p50；上行带宽单独测（与形态无关，300 kbps 必败）。每处跑三次取最差一组，上班高峰与 VPN 开关各一遍，测的是到**目标数字人区域**。
- **输出**：A 到 E 级 + 起始形态（见决策点表）。
- **判断标准**：RTT 的对端是选中候选对的远端（无固定域名的媒体服务器），不是公网网关 ping；到中继的 STUN RTT 不代表区域 RTT（本机 80 ms vs Sweden Central TCP 建连 252 ms），拿它当"网络很好"会把 B/C 级误判成 A 级。

### Step 2: 建会话时定死静态杠杆

- **输入**：Step 1 的分级。
- **操作**：按级设 `session.avatar.video.bitrate`（会话中 `session.update` 改码率被静默忽略、客户端 SDP `b=AS` 被忽略，这是唯一杠杆）、形象（视频数字人 / 照片数字人 / 无画面 / 无 avatar）、`input_audio_sampling_rate: 16000`（前后端同改，一边改声音变调转写废）、离**用户**最近且支持数字人的区域。
- **输出**：会话配置。
- **判断标准**：`session.updated` 回显断言每个旋钮确实生效（"旋钮不等于生效"）。

### Step 3: 运行时主触发降级——关画面立即（P0）

- **输入**：每 2 秒一次 `getStats()` 采样。
- **操作**：主触发**免阈值**——视频 `bytesReceived` 仍在增长但 `framesDecoded` 不再增长（即"0 fps 却仍吃 1 Mbps"的直接判据）。判决成立立刻关掉仍在吃带宽的旧连接，请求上层重建不带视频轨的会话（保留 `m=video` 但 `a=inactive`，音频 `recvonly`；去掉 `m=video` 会被 Azure 拒绝）。界面切为音波球并提示已切换语音模式。`freezeCount` 明确禁用（1080p 解不出帧就不产生 freeze 事件，0 看起来比照片数字人的 90 次"好"实则完全不动）。
- **输出**：纯音频会话，约 5 秒重建期。
- **判断标准**：关画面走没有任何等待的路径——它是救场动作，晚一秒用户就多听一秒合成音。首读的门从"等首帧"改为"等媒体就绪"（音轨或首帧任一），纯音频不再白等 6 秒。

### Step 4: 不对称冷却恢复

- **输入**：纯音频状态下的持续采样。
- **操作**：自动恢复条件——链路健康保持 45 秒 **且** 距上次降级至少 60 秒，恢复资格要求可听补偿率低于 3%；失败一次门槛翻倍（45→90→180 秒），两次失败本场永久纯音频；手动开关在冷却期内禁用。自动恢复次数上限做成常量，改 0 即只留手动。
- **输出**：重建带视频轨的会话。
- **判断标准**：**执行层的否决必须回传决策层**，决策层只在执行确认后才更新形态记录——否则被冷却否决的切换被记成"已发生"，决策层以为画面已开、永不再问，画面永远回不来（真机只差 1 秒抓到正面）。

### Step 5: 媒体死亡自愈与 UDP 兜底（P3 / P4）

- **输入**：视频码率归零、ICE disconnected、或 Step 1 判 E 级。
- **操作**：码率归零即提示，不等 ICE 报错（原空窗 4 秒界面仍显示已连接）；ICE disconnected 按翻倍退避重建；重试耗尽回到音波球。UDP 3478 不可达（E 级）则重建一个不带 `avatar` 的会话，音频以 PCM 走 WebSocket，下行可用 `output_audio_format` 的 `pcm16_16000hz` 从 384 压到 256 kbps；交付手册写明放行 UDP 3478。
- **输出**：任何网络下至少有声音。
- **判断标准**：E 级是物理限制不是设计缺陷——Azure 只下发 UDP TURN 且无 TCP 候选，UDP 封死时画面与声音一起消失。

## 决策点

**五级网络基线 → 起始形态**（实测锚点与推导区间分开标）：

| 条件（RTT 到媒体服务器 / UDP 丢包 / 下行） | 选择 | 理由 |
|------|------|------|
| **A**：RTT ≤ 150 ms，丢包 ≤ 0.5%，下行 ≥ 4 Mbps 稳定 | 视频数字人，默认码率 | 重传一次仍落在约 370 ms 抖动缓冲内，失效链不触发；下行按静音期突发 3.5 Mbps 定。**推导值**（亚洲到 Sweden Central 做不出 150 ms 以下，待同区域台架实证） |
| **B**：RTT 150~300 ms，丢包 ≤ 0.5%，下行 ≥ 2 Mbps | 照片数字人，默认码率 | 实测锚点 baseline：照片数字人 24 fps 零冻结补偿 0%；同点 1080p 能解码但 38 秒冻结 18.5 秒——"好网络上就已经在卡" |
| **C**：RTT 300~500 ms，丢包 0.5~1%，下行 1.5~4 Mbps | 照片数字人，`video.bitrate` 压到 300 k | 实测：照片数字人 24 fps 但冻结 19~29 秒 / 39 秒；1080p 在 1% 丢包下 0 fps 仍吃 1 Mbps，主触发十几秒内就会关掉它，以它起步等于白花一次重建。300 k 减少冻结为推导 |
| **D**：丢包 ≥ 3%，或 RTT ≥ 600 ms，或下行 < 1 Mbps | 纯音频起步（avatar 会话、视频轨 `inactive`） | 实测：照片数字人也在 42 秒媒体死亡；纯音频把 31% 原始补偿压到 2.5%，但不保证连接不死，靠媒体层自愈 |
| **E**：UDP 3478 不可达 | 纯音频走 WebSocket（不带 avatar） | 无论其余指标多好；Azure 只下发 UDP 中继无 TCP 候选 |
| **E′**：UDP 能通但端口语义被改（企业安全客户端，如 Global Secure Access 把端口钉死在首个对端：ICE 停在 `checking`、`respRecv=0`、无 relay 候选） | **新建会话**，avatar 改 `output_protocol: websocket`（分片 MP4 经 WS 下发） | 2026-10-14 实测可用；系统层"每目标一个 socket"的测试全通会误判为 A~D，须用同 socket 多目标对照识别。E 级同样可先试此路保留数字人，弱网表现待按本方法重测 |

**触发信号的选择**：

| 条件 | 选择 | 理由 |
|------|------|------|
| 视频字节增长、解码帧不增 | 主触发开火，立刻关画面 | 免阈值、不需标定；正是 1080p 失效链的直接判据 |
| 画面正常、声音单独变差 | 不动（承认的缺口） | 音频补偿率的健康基线随数字人差一个数量级（1080p 视频数字人 0.3~0.5% vs 照片数字人 8~19.3%），全局阈值不可行；要加回来做成与"视频确实在吃带宽"的**合取**，且等真实案例 |
| 字节不再流入、声音也断 | 媒体层自愈接管 | 主触发不开火（字节不涨），归零即提示、ICE 断开即重建 |
| 两个都差 | 先关画面，关画面永不等待 | 带宽全留给声音；仍连不上再重建纯音频并翻倍退避；耗尽回音波球 |

分级只决定起点，不替代运行时降级：任何一级都开着主触发，分级的作用是让用户不必先看一段卡死的画面再被降级，并决定降级会多频繁开火。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[weak-network-adaptive-degradation-c01]] Azure 数字人发送端已做 REMB 码率自适应，应用不重复实现；客户端没有带宽杠杆——SDP `b=AS` 被忽略、会话中 `session.update` 改码率被静默忽略，唯一杠杆是建会话时的 `session.avatar.video.bitrate`（已验证 · active）
- [[weak-network-adaptive-degradation-c02]] 自适应救不了 1080p——抖动缓冲预算（369 ms）小于 RTT（609 ms）时 NACK 重传永远迟到，P 帧依赖让整个 GOP 报废，0 fps 却仍吃约 1 Mbps；起作用的单位是每帧 RTP 包数而非像素或带宽；`freezeCount` 为 0 是假象（已验证 · active）
- [[weak-network-adaptive-degradation-c03]] 胖视频饿死同车音频——3% 丢包下 1080p 死前原始补偿率 31%，关掉视频轨后 2.5%、RTT 876→534 ms，对照组两轮复现；关画面买的是带宽与可解码性而不是每轮延迟；纯音频不等于不死（已验证 · active）
- [[weak-network-adaptive-degradation-c04]] 两条 Azure 硬约束决定降级必须不对称——`session.avatar.connect` 每会话只接受一次（中途不可重协商，开关画面都要重建会话约 5 秒）、avatar 会话创建有速率限制（精测每滚动 60 秒最多新建 3 个、关闭不退还；另有同时活跃最多 5 个的并发上限）；关画面立即、开画面冷却 60 秒且失败门槛翻倍（已验证 · active）
- [[weak-network-adaptive-degradation-c05]] 触发信号——主触发免阈值（字节涨帧不涨），音频补偿率不做全局阈值（健康基线随数字人差一个数量级），次触发关闭、未来形状是与"视频在吃带宽"的合取且等真实案例；两个都差先关画面（可用 · active）
- [[weak-network-adaptive-degradation-c06]] 麦克风上行是自伤源——PCM16 24 kHz 加 base64 加 JSON 封装实测 540~680 kbps，在 300 kbps 上行下把自己的 SDP 挤死；降 16 kHz 约 400 kbps 直接消除，A/B 词错误率均 0.0%；UDP 被封则 WebRTC 下发无画无声，兜底改为 avatar 经 WebSocket 下发或放弃 avatar（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[voice-live-agent-c20]] 数字人弱网表现的事实清单与两条 Azure 硬约束——Azure 已做码率自适应、静态杠杆只能建会话时定（bitrate，另有 resolution / crop / scene）、1080p 一帧解不出仍吃带宽、胖视频饿死同车音频、关画面保声音、上行自伤、UDP 封锁无画无声；`session.avatar.connect` 每会话一次与 avatar 创建速率限制决定"关画面立即、开画面冷却"（已验证 · active）

**说明本页关联的 Claim**

- 本页 `addresses` [[voice-live-agent]]：[[voice-live-agent-c20]]
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-09-30 — 题库驱动语音数字人产品的弱网落地（六轮限速真机）

- **应用场景**：P0 / P1 / P3 按设计交给 coding agent 实现后，在 OS 层 UDP 限速（3% 丢包档）真机上验证端到端触发与阈值标定；被测对象钉为 1080p 视频数字人。
- **实际结果**：成功（第六轮）——第 16 秒主触发关画面（视频字节在涨、解码帧不增，RTT 872 ms）；降级后 64 秒自动开回（预估约 66 秒），恢复后 10 个采样窗口解码帧 +357、视频约 3.0 MB，画面真的在动而不只是 SDP 多了一条 `m=video`；恢复资格成立（约 283 万音频样本中可听补偿率 0.475%，低于 3% 门槛）。
- **偏差与调整**：① 原设计 P0 用音频补偿率 10% 阈值 → 改为两级触发、主触发免阈值、次触发关闭（标定发现健康基线随数字人差一个数量级）；② 原设计路 A 同连接内切换 → 真机发现 `session.avatar.connect` 每会话只接受一次，开关画面都要重建会话约 5 秒，并由速率限制推出不对称冷却；③ 第一次恢复判决被冷却否决（还剩 1 秒）却被决策层记成"已发生"——修法是执行层把否决回传、决策层只在执行确认后更新形态记录，2 秒后第二次判决通过画面回来；④ 2026-10-01 补测关画面不改每轮延迟（中位 1069 vs 1076 ms），降级一次性代价约 4.9 秒。
- **经验教训**：六轮里五轮无效全在测试工具而非被测逻辑——假麦克风音频路径是占位符、Chromium 静默接受不存在的文件喂进去的是静音；指标把静音当损伤（程序一直以为网络很糟、画面不敢开回来）；探针脚本在 ES module 环境下取自身路径失效、JSON 根本没落盘；最贵的一条是没钉住被测数字人——默认形象是照片数字人，它在丢包下解码毫无问题，主触发在这个配置下不可能开火，前五轮都在测一个不可能触发的条件。真正让局面转向的改动不是任何一个修复，而是**让工具报告它测到了什么而不只是通过或失败**（每个采样窗口落一行 JSON、可听与原始补偿率并排打印、采样器每十个样本吐摘要）。另一条方法学：限速必须在 OS 层且只限 UDP，限全部流量会把后端到 Azure 的 TLS 握手也弄死，与生产拓扑（后端在 Azure 内，客户网只承载浏览器两条流）不符。
- **置信度影响**：Claims 1~4 由设计推断升为真机实测级（0.85）；"决策层与执行层各记一份状态"的失同步在任何带冷却或限速的自动切换里都会出现，单元测试难构造只差 1 秒的时序，真机才抓得到。

## 关联概念

- [[voice-live-agent]] — `addresses` 数字人在办公网弱网下画面卡死并饿死音频的问题；本方法是该页弱网 Claim 的实施形态
- [[realtime-protocol-selection]] — `uses` RTP / RTCP 统计量（inbound-rtp、candidate-pair）与 ICE 候选类型（只有 host = UDP 门没过；srflx↔srflx 直连 / 含 relay 中继）作为判决与分级输入；"媒体面始终浏览器↔Azure 直连、控制面经后端"决定弱网收益与测点都落在浏览器侧
- [[generation-evaluation-separation]] — `uses` 测量工具可观测性纪律与"实测锚点 / 推导区间分开标"的验证陈述纪律（候选）
- [[compute-locus-spectrum]] — `extends` 为云端渲染推流层补弱网维度：像素→比特→包数三步换算，层内判据从并发单位成本扩到每帧包数与可解码性

## 关联方法


## 来源

- [[Voice-Live系列12：数字人弱网表现]] — 核心来源：测量方法、四档限速数据、失效机制、关画面对照、P0~P4 设计、7.4 硬约束与不对称冷却、7.5 实测回填、7.6 客户网络基线与三个脚本
- [[Voice-Live系列01：Agent实现架构]] — 4.5.1 上行 24 kHz 的来历与降 16 kHz 的代价账
- [[Voice-Live系列10：ICE、STUN与TURN]] — RTP/RTCP 与 UDP 的分工、媒体层自愈
- [[Voice-Live系列11：自建TURN中继]] — Azure 只下发 UDP TURN 的部署含义
- [[2026-09-30-周三]] — 落地回填、实测回填与客户网络基线三段的当日记录
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — E′ 级（端口语义被改）识别与 WS 下发兜底实测

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c05）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 weak-network-adaptive-degradation `extends` pre-run-three-number-accounting｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 93cf5572
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 weak-network-adaptive-degradation `extends` compute-locus-spectrum｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 93cf5572
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 weak-network-adaptive-degradation `uses` generation-evaluation-separation｜—｜改为候选 [[weak-network-adaptive-degradation]] `uses` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 186522a4
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[weak-network-adaptive-degradation]] `uses` [[realtime-protocol-selection]]｜—｜批准关系 [[weak-network-adaptive-degradation]] `uses` [[realtime-protocol-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 186522a4
