---
title: "话轮转换（Turn-Taking）"
created: "2026-04-17"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - speech
  - voice-agent
  - realtime
  - conversation
aliases:
  - "话轮转换"
  - "Turn-Taking"
  - "话轮管理"
related:
  - "[[grapheme-to-phoneme]]"
  - "[[speech-technology-stack]]"
  - "[[voice-live-agent]]"
  - "[[end-of-turn-detection]]"
  - "[[computer-use]]"
---

# 话轮转换（Turn-Taking）

## 摘要

Turn-Taking（话轮转换）是语音 Agent 中"最被低估也最关键"的技术，决定了对话是否"自然"——什么时候该听、什么时候该说、什么时候该打断。它不等于端点检测（"用户停了我就说"），而是一个包含预测、决策和执行的复合机制。

在级联流水线架构中，Turn-Taking 是独立模块（可配置）；在端到端架构（如 GPT-4o Realtime）中，Turn-Taking 融合在模型内部，成为不可替换的内部能力。

## Claims

### Claim: Turn-Taking 不等于端点检测
- **ID**：turn-taking-c01
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-11
- **最近更新**：2026-04-17
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Turn-Taking 端点检测 预测性 反应性

> 常见误解："用户停了 → 我说话"。正确理解：Turn-Taking 包含预测性机制（预判用户是否说完）和反应性机制（检测到停顿后决策），二者协同工作。

### Claim: 半双工范式下 Turn-Taking 是语音 Agent 的核心难题
- **ID**：turn-taking-c02
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 第 76 行：全双工 GPT-Live-1 使“轮次”概念消失

> **现行结论（2026-11-07 修订）**：半双工（VAD 判停）范式下是核心难题；全双工模型下该难题被模型吸收
>
> 以下为原记录：
> Turn-Taking 是语音 Agent 中"最被低估也最关键"的技术。它决定了对话是否自然——错误的话轮切换会导致打断用户或无法及时回应。

### Claim: 端到端架构将 Turn-Taking 内化为模型能力
- **ID**：turn-taking-c03
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-11
- **最近更新**：2026-04-17
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：端到端 turn-taking 内化；系列04 与之一致

> 级联系统中 Turn-Taking 是可替换模块；GPT-Realtime 中 Turn-Taking 融合在模型内部，无法单独替换。判断标准："它能不能被单独替换？能 → 模块，不能 → 模型内部能力。"

### Claim: 对话轮次延迟的首个生产实测分解——VAD 静音判定窗是每轮最大单项，话轮判停是决策参数而非技术延迟
- **ID**：turn-taking-c04
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-15
- **最近更新**：2026-11-29
- **置信度**：0.8（生产 5 session×3 语音轮 + 直连对照 3 session×3 轮，24 轮零失败；WS 协议层脚本以 100ms 块实时节奏推流模拟真实麦克风）
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-29 确认——依据：[[Voice-Live系列03：数字人出场延迟优化]] 10-01 补测逐轮三轮首音频 1071/1069/1067 ms 不退化，与本条"多轮稳定"一致、分段数字未被后续文章推翻；产品侧 [Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview) 仍提供 semantic VAD 与 end-of-utterance 判停配置，判停窗仍是可调参数

> Azure Voice Live 生产实测把"说完话→听到回复"切成分段中位：**semantic VAD 判停 ~0.86s + 转写终稿 ~0.2s + LLM 首 token ~0.2s + TTS 首块音频 ~0.2s ≈ 1.5s**（直连对照 1.39~1.59s）。最大单项是 VAD 的静音判定窗——它**不是技术延迟而是话轮决策参数**：可调收紧换响应速度，代价是把用户停顿误判为"说完"的风险上升。这正是"Turn-Taking≠端点检测"的生产实证：对话节奏的第一杠杆在话轮判停策略层，不在 STT/LLM/TTS 管线层——文本轮（跳过 VAD+STT）首文本 0.51s/首音频 0.63s 是管线净成本下界，语音轮与文本轮的差值几乎全部是话轮判停+转写成本。多轮稳定性：同 session 轮 1/2/3 各阶段中位几乎重合（上下文增长不影响首 token）、两组 24 个语音轮零失败方差极小——话轮管线本身相当稳定，与出场链路的长尾异常形成对照。

### Claim: 全双工/半双工的两层判定——半双工卡在模型/对话层的轮次状态机，而非传输层
- **ID**：turn-taking-c05
- **来源**：[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]
- **首次出现**：2026-09-19
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 传输层（WebSocket/WebRTC/RTP）本来就是全双工的；半双工的根源在模型/对话层的轮次状态机——系统只有"听"和"说"两个状态。GPT-Live-1 把判停、打断、附和原生化为模型能力（Full Duplex Bench 比 GPT-Realtime-2.1 高约 30 个百分点），是"端到端架构将 Turn-Taking 内化为模型能力"论断在全双工方向的最新证据层；对数字人场景 AEC 从可选变必选。


### Claim: "端点之后"还有三个应用层判断——"该不该 response"拆成四问；两段式提交把判断延迟藏进用户自己的停顿里
- **ID**：turn-taking-c06
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> "Turn-Taking≠端点检测"的最强续证：把一个布尔开关拆成四问——说完了没（EOU 模型/Speech 层/几十 ms）、答完了没（LLM judge/应用层/几百 ms~1s 且知道任务）、要不要致谢（跨轮状态规则/零时延）、说什么（分档内容源+代码校验）；混在一起就退回布尔开关。判停（VAD）→开轮（create_response）→生成（LLM）是三个独立决策点，Voice Live 把判停与开轮在协议上拆开。两段式提交状态机（LISTENING→PENDING→COMPLETE）：T1 试探性预生成不出声、T2 确认后播出、之间用户开口即丢弃，阈值按说话人 95 分位自适应——"把判断延迟藏进用户自己的停顿里"是延迟工程治体感的第三实例（与 VL03 思考过渡语、interim_response 同族）。度量与演进：误判完成率（COMPLETE 后 3s 内 speech_started 比例）/完成延迟/致谢重复率三指标，事件流回放到不同阈值组合画曲线选拐点（与 LiveKit eot-bench 同思路）；演进顺序：规则+两段式 → EOU+拉长 silence（1200~1500ms）→ LLM judge → 音频原生模型——"话轮判停是决策参数而非技术延迟"的度量方法补充。

### Claim: "轮"有三种要分开——生成轮次（response）、对话历史里的 assistant 轮、语音轮（`turn_detection` 的 turn）；脚本朗读的 `pre_generated` 算前两种不算第三种；历史完整恰是模型漂移的原因，切回自由轮次要显式声明阶段切换
- **ID**：turn-taking-c07
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **置信度**：0.8
- **状态**：active

> `pre_generated_assistant_message` 读题"算不算一个 turn"要按三种"轮"分开看：作**生成轮次（response）**算——仍是一次 `response.create`，事件流照常、同一时刻只能有一个活跃 response 的约束照常、"`response.created` 次数等于读题次数"的验证标准照常，只是模型推理空转、`input_tokens` 为 0；作**对话历史里的 assistant 轮**算——以一条 `role: assistant` 的 message item 落进 conversation，与模型自己生成的回答无区别；作**语音轮（`turn_detection` 里的 turn）**不算——那个 turn 指用户这一段话的起止。中途把整段内容交给模型时历史主线是完整的（system item、每次读出的题目与 nudge、候选人每段转写），不在历史里的有四类：per-turn `instructions`（只在那一个 response 内生效）、后端 judge 的判断过程（只有被说出的 nudge 进了历史）、被打断截掉的部分（`auto_truncate` 截到用户实际听到的位置，`pre_generated` 被打断同样如此）、重连之前的一切（新会话历史清零，要延续得用 `conversation.item.create` 回放）。一个实际风险：**历史完整正是 prompt 约束读法漂掉的原因**——到中后段这段历史看起来就是一场进行中的面试，模型一旦拿到自由轮次第一反应很可能是出下一题或致谢；切回自由轮次时要在 `response.create` 上带明确的 per-turn `instructions`（模型模式）或先塞一条 system item 说明"接下来是自由问答，不要再出题"（两种模式都可），不要指望它从历史里自己读懂阶段切换。这是本页"Turn-Taking ≠ 端点检测"的又一层：端点之外的"轮"本身就不是一个对象。

### Claim: 打断（barge-in）在「音频走 WebSocket PCM」下行上服务端无可截断对象——Azure 在不到 1 秒内灌完整段音频并立刻 `completed`，`interrupt_response` / `auto_truncate` 空转，截断只能由客户端播放队列决定
- **ID**：turn-taking-c08
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]（2026-10-03 实测更正）
- **首次出现**：2026-10-03
- **最近更新**：2026-10-04
- **置信度**：0.7（单项目实测，合成 WAV 精确落在读题中途；仅对 WS PCM 下行成立，数字人 WebRTC 音轨未测）
- **状态**：active

> 实测时序：`response.done status=completed` 后 10 ms 候选人开口触发 `speech_started`，随后连续说 5.1 秒 Azure 没有任何事件。根因是**投递与播放的时间尺度不同**——Azure 在 783 ms 内投递了 4275 ms 的音频，候选人开口时服务端眼里早已没有"正在进行的 response"，要截断的内容全在**客户端播放队列**里，服务端碰不到。所以「取消正在播的 response」这一判起动作在 WS PCM 路上不成立。限定范围：数字人在场时音频走 WebRTC 音轨、RTP 由 Azure 持续推送可随时停，机制不同，原结论在那条路上很可能成立但未测（有形象时不发 `response.audio.delta`，实验做不出来）。产品侧后果是「候选人插话要不要掐掉已排队音频」变成纯客户端决定，该项目选择不掐（重叠最多约 4 秒，听两个声音比漏半道题可接受）。

### Claim: 截图式 computer use 是半双工在 GUI 域的翻版——"截图、思考、动作、再截图"就是轮次状态机；流式之后轮次判断内化进模型，用户一动鼠标就接管则意味着客户端有一条独立于模型的仲裁逻辑，与语音 barge-in 同构
- **ID**：turn-taking-c09
- **来源**：[[Computer-Use与Browser-Use系列十：从轮询到流式]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 本页"半双工卡在模型与对话层的轮次状态机，而非传输层"与"端到端架构把 turn-taking 内化为模型能力"两条，在 Skydive 上换了个域重现：回合制里 harness 决定每轮何时看一眼，流式后模型自己决定何时出手，所以能在用户话没说完时就开始第一步、在动画播完那一刻接着动（Meet Skydive 原文）。Meet Skydive 原文写的是"always prioritize user inputs over agent inputs, so you can take control at any time by moving your mouse"（2026-12-18 核对）；仲裁放在独立于模型的客户端逻辑里是作者推断，官方未公开实现。Voice Live 里的双通道传输、事件协议与打断处理，会原样出现在流式 computer use 的客户端与传输层（见 [[realtime-protocol-selection]]）。

## 冲突与演进

- 2026-04-11：首次系统定义 Turn-Taking 的深层机制。
- 2026-09-16：注入 Voice Live 系列03 对话轮次实测 Claim——"Turn-Taking≠端点检测"获首个生产数据续证（VAD 判停窗 ~0.86s 是每轮延迟最大单项且属决策参数），页面脱离全 stale 状态。
- 2026-10-02：注入 Voice Live 系列09"三种轮"Claim——生成轮次 / 历史 assistant 轮 / 语音轮三个对象分开，脚本朗读与阶段切换的历史风险。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（对话轮次延迟分解，证据类型标实测经验）
- 2026-12-18：注入 GUI 域实例（Computer Use 系列十，Skydive）。

## 关联概念

- [[end-of-turn-detection]] — `part-of` 轮次协调的判停环节：EOU 洗干净判停信号，开轮/生成是另外两个独立决策点

- [[voice-live-agent]] — `uses` Voice Agent 的对话自然度依赖 Turn-Taking 质量
- [[speech-technology-stack]] — `part-of` Turn-Taking 是 Core Processing 层的关键组件
- [[grapheme-to-phoneme]] — `contrasts` Semantic VAD 决定"什么时候说"，G2P 决定"怎么说"——不同层级但存在间接耦合
- [[computer-use]] — `contrasts` 同一轮次状态机问题的 GUI 域版本：截图式 computer use 是半双工，流式 computer use 把轮次内化进模型

## 来源日记

- [[Speech技术全景]] — Section 四 Turn-Taking 深度解析
- [[2026-04-06-企业级实时语音Agent]] — Turn Detection 与 Azure VAD 对比
- [[Voice-Live系列03：数字人出场延迟优化]] — 对话轮次延迟分解与多轮稳定性生产实测（第六节）
- [[Voice-Live系列09：脚本朗读的机制化]] — 3.3 节"它算不算一个 turn"三分法与"中途交给模型时历史是否完整"
- [[Voice-Live系列06：轮次控制的五道关卡]] — 2026-10-03 实测更正：WS PCM 下行上 `interrupt_response` 空转，截断只能客户端做
- [[Computer-Use与Browser-Use系列十：从轮询到流式]] — 截图式 computer use 即半双工、用户接管的客户端仲裁与 barge-in 同构

