---
title: "延迟排查的分解测量方法学——确定性常数与随机变量分开对账；测量口径受架构限制时构造对照组（延迟域续证）"
id: generation-evaluation-separation-c10
tags:
  - wiki
  - claim
---

### Claim: 延迟排查的分解测量方法学——确定性常数与随机变量分开对账；测量口径受架构限制时构造对照组（延迟域续证）
- **ID**：generation-evaluation-separation-c10
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-14
- **最近更新**：2026-11-29
- **置信度**：0.8（生产环境 Playwright n=11 + 多 session 对照实测）
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-29 确认——依据：[[Voice-Live系列03：数字人出场延迟优化]] 10-01 补测沿用同一方法（浏览器 getStats audioLevel 跨底噪判开口、分段中位）；"avatar 模式 WS 上没有 response.audio.delta"获后续实测续证：[[Voice-Live系列12：数字人弱网表现]] 10-14 验证 `output_protocol` 改 websocket 后下行为 `response.video.delta`（音视频同一路分片 MP4），仍无单独的 `response.audio.delta`，[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] 同口径
- **支持**：[[generation-evaluation-separation-c09]] — 同族测量纪律：先把机制上必然如此与真正待解释的变量分开

> 延迟优化的评估侧四条纪律：① **先实测分解再定位，不猜**——"数字人慢"候选嫌疑五六个，console 计时器一跑，8/16 秒落在 ICE 段一目了然；② **确定性常数与随机变量分开对账**——修复消灭的是确定性常数（8s 兜底每次打满、方差为零），其余各段是随机变量，单次总量对比会把确定性收益和采样噪声混在一起（总量只降 4.73s ≠ 修复只值这么多；按典型值折算期望差恰是 ~7.6s）——**分段数字才是修复效果的干净证据**；③ **多轮实测把典型值从单样本变统计事实**——n=11 Playwright 自动化把首帧从单次样本 3.5s 修正为中位 2.4s，还暴露了单次测量永远看不到的长尾异常（session.updated 17s），"主信号缺席 + 超时告警"与"兜底被打满即主信号失效、值得报警"同源；④ **测量口径受架构限制时构造对照组**——avatar 模式下回复音频只走 WebRTC 轨、WS 上没有 `response.audio.delta`，「语音返回」只能在同区域同配置的无 avatar 直连对照组测到。与缓存域纪律（上一条）同族：评估的第一步是把"机制上必然如此"与"真正待解释的变量"分开。
