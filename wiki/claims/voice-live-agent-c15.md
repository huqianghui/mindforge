---
title: "S2S 与混合式的真开关是 voice 配置字段而非模型选择——\"架构决策降级为配置项\"在输出侧再次上演"
id: voice-live-agent-c15
tags:
  - wiki
  - claim
---

### Claim: S2S 与混合式的真开关是 voice 配置字段而非模型选择——"架构决策降级为配置项"在输出侧再次上演
- **ID**：voice-live-agent-c15
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]
- **首次出现**：2026-09-19
- **最近更新**：2026-10-05
- **最近核实**：2026-09-19
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-19｜支持｜[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]｜步骤：真 Azure 自有区域资源上的通路矩阵实测（模型 × endpoint × 下行）

> 四条路线（级联/混合/S2S/全双工）中，gpt-realtime 配 azure-custom voice 即滑入混合式（Speech-LLM + Azure TTS），解锁 viseme/avatar；纯 openai 原生音色锁死纯语音——数字人的 viseme 闸门由 voice 配置决定。GPT-Live-1（全双工）把判停/打断/附和原生化，吃掉平台"轮次机器"。产品组问答五点：① GPT-Live-1×avatar 是结构性难题（viseme 控制面缺失，"换嘴"退路对全双工不成立）；② gpt-live-1 尚未上线 Voice Live（当前 gpt-realtime 2.1/1.5）；③ "prompt agent + gpt-live-1"走 Voice Live 可行；④ 中文轮次判断产品组自己打问号需实测；⑤ **更正记录："Agent 选不到 gpt-realtime"确认是 bug 且已于 2026-09 修复，非解耦设计**——此前系列02 曾按"解耦设计结果"解读，已原地更正；本页解耦/三模式/会话绑定三条 Claim 不以"bug=设计"为核心论断、不受影响；Agent+gpt-realtime 组合当前可用，为选型光谱左端新增可用组合点。落地量化：$0.05/分钟按秒计、按并发会话数限流、只支持音频+文本无图像。


> 2026-10-05 补充（Voice Live 系列15 §5.1）：`session.voice` 是**会话级**开关，还决定逐字念题这一帧交给谁念。两条路线配置逐字段比对只差 EoU 检测器，`voice` 等其余字段相同，发送的 `pre_generated_assistant_message` 帧也相同，分叉全在服务端：voice 为 Azure 音色时两条路线都走 Azure TTS 出声；voice **缺失**时级联被 Azure 自动补 `azure-standard` 照样念、毫无症状，realtime 则音频归模型、没有 TTS 可用，把这帧渲染成 `response.text.delta`，无 audio 事件、不切说话态、**error 帧为 0**——一个只在 realtime 上暴露的静默失效点，症状来自 voice 却容易被归因到模型。修法不在发送侧而在检测侧：校验 Azure 回显 `session.updated` 里 voice 生效成了什么。两种规制互斥，而且是**协议层硬限制**：同一会话中途 `session.update` 把音色从 Azure 家族改成 OpenAI 家族被拒（`invalid_request_error`，`param=voice`，"Cannot update voice from AzureVoice to OpenAIVoice"），被拒后会话保持原音色、后续念题与模型轮都是同一个 Azure TTS 声音；构造不出"念题一个声、回答一个声"，数字人永远只有一条音频源、一条 viseme 流。反方向（开场模型音色、中途改 Azure）未测，按错误信息推测同样被拒。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e76db743
