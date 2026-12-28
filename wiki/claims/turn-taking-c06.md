---
title: "\"端点之后\"还有三个应用层判断——\"该不该 response\"拆成四问；两段式提交把判断延迟藏进用户自己的停顿里"
id: turn-taking-c06
tags:
  - wiki
  - claim
---

### Claim: "端点之后"还有三个应用层判断——"该不该 response"拆成四问；两段式提交把判断延迟藏进用户自己的停顿里
- **ID**：turn-taking-c06
- **关于**：[[turn-taking]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜create_response 与判停（turn_detection 类型）是独立字段，默认 true
  - 官方文档｜2026-12-28｜支持｜[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)｜关掉 turn_detection 后由客户端触发每次 response；interim_response 填补等待
- **复核**：2026-12-28 确认——依据：[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)

> "Turn-Taking≠端点检测"的最强续证：把一个布尔开关拆成四问——说完了没（EOU 模型/Speech 层/几十 ms）、答完了没（LLM judge/应用层/几百 ms~1s 且知道任务）、要不要致谢（跨轮状态规则/零时延）、说什么（分档内容源+代码校验）；混在一起就退回布尔开关。判停（VAD）→开轮（create_response）→生成（LLM）是三个独立决策点，Voice Live 把判停与开轮在协议上拆开。两段式提交状态机（LISTENING→PENDING→COMPLETE）：T1 试探性预生成不出声、T2 确认后播出、之间用户开口即丢弃，阈值按说话人 95 分位自适应——"把判断延迟藏进用户自己的停顿里"是延迟工程治体感的第三实例（与 VL03 思考过渡语、interim_response 同族）。度量与演进：误判完成率（COMPLETE 后 3s 内 speech_started 比例）/完成延迟/致谢重复率三指标，事件流回放到不同阈值组合画曲线选拐点（与 LiveKit eot-bench 同思路）；演进顺序：规则+两段式 → EOU+拉长 silence（1200~1500ms）→ LLM judge → 音频原生模型——"话轮判停是决策参数而非技术延迟"的度量方法补充。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c9eba61e
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-09-25→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[How to use the Voice…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：作为"产品事实"的那一小部分——Voice Live 协议把判停（turn_detection）与开轮（create_response）拆开、response.create 可由客户端触发、interim_response 存在——都核到官方原文；其余是作者设计方法，不随产品版本过期，建议改类并确认。｜校验 4d7fe424
