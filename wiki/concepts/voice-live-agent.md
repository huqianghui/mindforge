---
title: "Voice Live Agent"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - voice
  - agent
  - realtime
  - azure
aliases:
  - "Voice Live Agent"
  - "语音实时 Agent"
  - "Realtime Voice Agent"
related:
  - "[[voice-agent-build-approach]]"
  - "[[foundry-agent-type-selection]]"
  - "[[intelligent-dictation]]"
  - "[[viseme]]"
  - "[[end-of-turn-detection]]"
---

# Voice Live Agent

## 摘要

Voice Live Agent 是结合语音 I/O 与 LLM 推理能力的实时对话系统。当前存在两种主流架构：Cascaded Pipeline（STT + LLM + TTS 独立流式组件）和 End-to-End Native（单一多模态模型）。企业场景仍常用级联或混合式；端到端（Realtime S2S）已可用于生产但控制力较弱（2026-11-07 复核修订，原写"唯一生产可行架构仍是级联"）。低延迟的关键不是让单个组件更快，而是让它们重叠执行（streaming + pipelining）。

## Claims

### Claim: 两种主流架构——级联管线与端到端
- **ID**：voice-live-agent-c01
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：级联 端到端 两种架构；系列04 扩为四路线属细化

> Cascaded Pipeline（STT + LLM + TTS）vs End-to-End Native（单一多模态模型 audio-in to audio-out）。

### Claim: 低延迟关键在于组件重叠执行
- **ID**：voice-live-agent-c02
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：组件重叠 streaming pipelining；755ms 为来源文章引用数字

> 不是让单个组件更快，而是 streaming + pipelining。sentence buffer 是 LLM token 输出到 TTS 句子输入的关键管线节点。Salesforce 级联管线实现 ~755ms first-audio latency。

### Claim: 语音不是"界面层"那么简单
- **ID**：voice-live-agent-c03
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：语音 流水线 <1 秒

> 实现 < 1 秒端到端延迟需要 STT、LLM、TTS 的精密流水线协调。

### Claim: 端到端已可用于企业生产但控制力较弱——级联与混合式在多语言、自定义声音、interim response 上仍占优
- **ID**：voice-live-agent-c04
- **来源**：[[2026-04-06-企业级实时语音Agent]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.55
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 与数据隐私页 https://learn.microsoft.com/en-us/azure/ai-foundry/responsible-ai/speech-service/voice-live/data-privacy-security 把 GPT-Realtime 列为 Voice Live 受支持生产模型；Azure/VoiceLive/Voice-Live系列04：GPT

> **现行结论（2026-11-07 降级）**：“唯一生产可行是级联”已过时，应改为“企业场景仍常用级联或混合式，Realtime S2S 已可用于生产但控制力较弱”
>
> 以下为原记录：
> 2026 年企业级唯一生产可行架构仍是 STT → LLM → TTS 级联管线。Level 1 Fully E2E（如 Moshi）有研究价值无工程价值，Level 2 Hybrid Omni 本质仍是管线。

### Claim: Voice Agent 的真正难点在 Agent 而非语音
- **ID**：voice-live-agent-c05
- **来源**：[[2026-04-06-企业级实时语音Agent]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Voice Agent LLM Agent 难点

> Voice Agent = LLM Agent + Voice I/O。推理、工具调用、状态管理才是核心难点，"能听会说"只是界面。

### Claim: Azure Voice Live 是托管语音层——可挂 Realtime S2S、级联、混合式、BYOM 或 Agent
- **ID**：voice-live-agent-c06
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to 与 data-privacy 页：Voice Live 同时支持原生模型、BYOM、Foundry Agent；Azure/VoiceLive/Voice-Live系列14：模型接入的三条路径.md三条接入路径；Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 混合式

> **现行结论（2026-11-07 修订）**：“走全托管端到端路线”过窄，改为“托管语音层，可挂 Realtime（S2S）、级联、混合式、BYOM 或 Agent”
>
> 以下为原记录：
> STT、GPT Realtime、TTS、VAD、降噪、回声消除全部云端处理，原生 Avatar 集成。牺牲自托管控制换取更低集成复杂度。

### Claim: Voice Live API 采用 WebSocket + WebRTC 双通道架构
- **ID**：voice-live-agent-c07
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[Voice Live WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)、[Voice Live API reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)（11-22 loop-revalidate 取证，用户裁决写回）

> WebSocket 是控制面（会话配置、事件、文本、工具调用），WebRTC 是媒体面（低延迟音视频），两条通道职责解耦。信令有两种：SDP 可以经 WebSocket 控制通道交换，也可以走 HTTP 端点交换——HTTP 信令在 SDP 交换后即关闭、没有常驻 WebSocket，数字人场景暂不支持这种 side-band 方式。数字人场景里 WebRTC 只承载 avatar 下行，麦克风上行与 VAD 仍走 WebSocket，且 `output_protocol` 可以改成 websocket 让数字人也经 WebSocket 下发；要让音频也全部走 WebRTC，用的是 `voice-live/realtime/calls` 这一路。所以"WebSocket 建控制面 → 经 WebSocket 交换 SDP → 建 PeerConnection"只是其中一种建连时序。

### Claim: 要获得数字人最佳体验才需要 WebRTC——WebSocket-only 并非必然被淘汰
- **ID**：voice-live-agent-c08
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 降级——依据：依据：Azure/VoiceLive/Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析.md 第 276 行起：数字人可改走 WebSocket 下发作为企业安全客户端下的降级；说明 WS 并非不可用，只是体验较差

> **现行结论（2026-11-07 降级）**：“WS 触顶必然升级”收窄为“要获得 avatar 的最佳体验才需要 WebRTC”
>
> 以下为原记录：
> WebSocket 传音频的缺陷：TCP 队头阻塞导致延迟抖动、丢包重传带来延迟尖峰、无法利用浏览器 AEC/NS、无 AV sync、无法支持 Avatar 视频。当场景从 demo 进入 production + avatar + low-latency 时，WebSocket 作为音频传输通道的技术天花板被触碰。

### Claim: Voice Live 独立成服务，Agent 是可选挂载的大脑之一
- **ID**：voice-live-agent-c09
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md 第 28 行更新（2026-09-19）：Agent 选不到 gpt-realtime 是 bug 且已修复，非解耦设计

> **现行结论（2026-11-07 修订）**：“模型归属反转”的因果删掉；保留“Voice Live 独立成服务、Agent 为可选挂载、三种合作模式”，并注明 Agent 可搭 gpt-realtime
>
> 以下为原记录：
> Voice Live API 从 Agent Service 解耦为独立服务后，Realtime 模型归 Voice Live 持有，Agent 变成可选挂载项。三种合作模式：模式一（传统 Agent，语音自理）、模式二（Voice Live 独立会话，不挂 Agent）、模式三（Voice Live 挂 Agent，语音层与推理层分工）。

### Claim: Voice Live 挂 Agent 是会话级绑定 + 服务端编排，不是 function call
- **ID**：voice-live-agent-c10
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to ：Agent 模式用 agent_id + project_id 查询参数；自定义 agent 时 instructions 不支持；interim_response 的 latency/tool 触发器见 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/…

> 绑定通过 WebSocket 连接 URL 的 query 参数（`agent_id` + `project_id`）在会话建立时完成，而非运行时把 Agent 当工具调用。证据：挂 Agent 后 session 的 `instructions` 字段被禁用（推理归 Agent），且服务端会推送 `interim_response`（TOOL/LATENCY 类型）填补 Agent 推理延迟——这是服务端编排器行为，function call 模式不会有。

### Claim: 选型是一条光谱，延迟瓶颈在模型和工具而非 Voice Live 这层壳
- **ID**：voice-live-agent-c11
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列14：模型接入的三条路径.md 已把光谱扩为原生/BYOM/Agent 三条路径；Azure/VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md 第 28 行称选型光谱仍成立

> **现行结论（2026-11-07 修订）**：在光谱上补 BYOM 与混合式两个位置；三笔账结论保留
>
> 以下为原记录：
> 直连 Realtime API ↔ 模式二（Voice Live 独立会话）↔ 模式三（挂 Agent）构成控制力递减、托管度递增的光谱。三笔账：延迟账（瓶颈排序为模型推理 > 网络 RTT > 语音层处理）、控制账（instructions/工具在谁手里）、运维账（VAD/降噪/回声消除是否自理）。企业级复杂场景最优解是模式三 + 分层用模型（简单问答留 Realtime、复杂推理走 Agent）。

### Claim: 数字人 avatar=云端神经视频合成 + viseme 时间轴 + WebRTC 推流——浏览器退化为显示器
- **ID**：voice-live-agent-c12
- **来源**：[[浏览器动态内容的计算光谱]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-25
- **置信度**：0.85
- **状态**：active

> Foundry Voice Live 页面 Inspector 实探：数字人形象不在本地渲染——云端 GPU 做神经视频合成（口型由 TTS 输出的 viseme 时间轴驱动），WebRTC 把视频流推给浏览器，`<video>` 元素只是显示器。三条技术路线对照：① 云端视频合成（效果最真、延迟与 GPU 成本最高，Voice Live avatar 属此路）；② 客户端 3D blendshape（Three.js 本地渲染，viseme 驱动表情骨骼，成本低可离线）；③ Live2D 纸片人（2D 变形，最轻量）。选型判据是"计算发生在哪里"：内容复杂度 × 实时性来源决定画面在文档内/本地 JS/本地 GPU/云端 GPU 哪一层生成。音波球一类可视化则是本地 Canvas 四环节驱动链（Web Audio AnalyserNode → 几何映射 → 涂像素 → rAF 帧循环）——同为"语音驱动画面"，两者的计算位置相距整个光谱。
>
> 2026-09-25 精确化（Voice Live 系列05）："口型由 viseme 时间轴驱动"**仅对 video 头像成立**——photo 头像由 VASA-1 直接消费音频波形逐帧生成整头，中间无显式 viseme 表示；见下方两类头像 Claim 与 [[viseme]] 页。

### Claim: 四种语音要求各有专属控制面——提示词表达表演意图、语音接口生成声音、声音自带的时间数据驱动嘴型
- **ID**：voice-live-agent-c13
- **来源**：[[Blender系列04：人物面试动画实战]]
- **首次出现**：2026-09-07
- **最近更新**：2026-09-12
- **置信度**：0.8（OpenAI/Azure Speech 官方文档核对，方案未实跑接入）
- **状态**：stale

> 语音驱动动画时四种容易混淆的要求各有专属控制面：**发音正确**（人名/多音字）靠发音词典、phoneme/say-as/sub；**声调正确**靠音素/拼音声调标记（Azure SAPI 记法如 `lin 2 yue 4`）；**韵律自然**靠声音选择、自然语言 instructions 或 SSML prosody/style/break；**口型对应**靠与最终音频对应的 viseme/面部系数或强制对齐——**"请让嘴型同步"这句提示词本身不会产生毫秒级时间表**，提高整句 pitch 也不会纠正读错的声调。两条 API 路线的分界：OpenAI Speech（`gpt-4o-mini-tts`）用自然语言 instructions 控制口音情绪语速，但只返回音频、无 phoneme/viseme 时间轴字段；Azure Speech `zh-CN` 支持 Viseme ID + **55 项面部系数按 60 FPS 输出**（进 24 fps 渲染端要做时间换算），事件时间用 100 纳秒 tick，**不能用网络回调到达时间当动画时间**（事件在音频数据可用时触发，可能远早于播放）。配套六条同步工程规则：一次合成是一个完整版本（台词/参数/WAV/事件/音频 SHA-256 一起存档）、锁定声音之后再定嘴型、音频剪辑与事件用同一时间映射、区分片段起点和发声起点、统一视频时间基准、最终合成后再查偏移。这是"数字人=viseme 时间轴"Claim 的直接工程续证——viseme 不只驱动云端视频合成，同样可驱动本地渲染载体（Blender 形态键、three.js blendshape），前提是渲染端有对应控制面（"把 55 项数值塞进 3 个形态键不叫精细同步"）。

### Claim: 延迟工程的治本/治体感二分——技术等待与感知等待分离；对话面端到端每轮 ≈5.6s、外部网关占 70%
- **ID**：voice-live-agent-c14
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-14
- **最近更新**：2026-09-16
- **置信度**：0.8（真实生产环境多轮实测：出场 n=11、对话轮 5 session×3 轮 + 直连对照、brain RTT n=20）
- **状态**：stale

> 数字人出场链路的三层优化各治一段，构成"技术等待 vs 感知等待"的分离范式：**ICE 门控消灭确定性等待**（治本，8s→0.38s）、**说明页预热把连接藏进阅读时间**（重叠——预热时机 = 能拿到会话的最早时刻，阅读 ≥7s 即零等待）、**上次会话截帧占位让人物形象秒出**（治体感，体感 ≈0）——"用户感知的等待可以远小于技术上的等待"。出场合计：16s→11.25s（本地最坏情况）→9.99s（同区域生产单测）→中位 8.61s（生产 n=9）。对话面合成端到端：说完话→数字人开口说下一题 ≈ 0.86s（VAD 判停）+ 0.19s（转写尾）+ **3.90s（外部面试网关 RTT，n=20 中位，2.87~5.04s）**+ 0.63s（读题→首块音频）≈ **5.6s——网关一段占 70% 且波动最大**，与出场链路最大头（面试创建中位 4.7s）是同一项成本，是对话面唯一的结构性优化点：**同域部署/网关提速治本，思考过渡语遮蔽治体感**。反面印证：同区域后端 proxy 中转几乎免费（`response.create`→首 token 生产与直连都 ~0.5s），瓶颈在浏览器到区域的公网 RTT 与外部依赖，不在语音层这层壳——与既有"延迟瓶颈在模型和工具而非 Voice Live 这层壳"Claim 互证。

### Claim: S2S 与混合式的真开关是 voice 配置字段而非模型选择——"架构决策降级为配置项"在输出侧再次上演
- **ID**：voice-live-agent-c15
- **来源**：[[Voice-Live系列04：GPT-Live-1对数字人方案的影响]]
- **首次出现**：2026-09-19
- **最近更新**：2026-10-05
- **置信度**：0.75
- **状态**：active

> 四条路线（级联/混合/S2S/全双工）中，gpt-realtime 配 azure-custom voice 即滑入混合式（Speech-LLM + Azure TTS），解锁 viseme/avatar；纯 openai 原生音色锁死纯语音——数字人的 viseme 闸门由 voice 配置决定。GPT-Live-1（全双工）把判停/打断/附和原生化，吃掉平台"轮次机器"。产品组问答五点：① GPT-Live-1×avatar 是结构性难题（viseme 控制面缺失，"换嘴"退路对全双工不成立）；② gpt-live-1 尚未上线 Voice Live（当前 gpt-realtime 2.1/1.5）；③ "prompt agent + gpt-live-1"走 Voice Live 可行；④ 中文轮次判断产品组自己打问号需实测；⑤ **更正记录："Agent 选不到 gpt-realtime"确认是 bug 且已于 2026-09 修复，非解耦设计**——此前系列02 曾按"解耦设计结果"解读，已原地更正；本页解耦/三模式/会话绑定三条 Claim 不以"bug=设计"为核心论断、不受影响；Agent+gpt-realtime 组合当前可用，为选型光谱左端新增可用组合点。落地量化：$0.05/分钟按秒计、按并发会话数限流、只支持音频+文本无图像。


> 2026-10-05 补充（Voice Live 系列15 §5.1）：`session.voice` 是**会话级**开关，还决定逐字念题这一帧交给谁念。两条路线配置逐字段比对只差 EoU 检测器，`voice` 等其余字段相同，发送的 `pre_generated_assistant_message` 帧也相同，分叉全在服务端：voice 为 Azure 音色时两条路线都走 Azure TTS 出声；voice **缺失**时级联被 Azure 自动补 `azure-standard` 照样念、毫无症状，realtime 则音频归模型、没有 TTS 可用，把这帧渲染成 `response.text.delta`，无 audio 事件、不切说话态、**error 帧为 0**——一个只在 realtime 上暴露的静默失效点，症状来自 voice 却容易被归因到模型。修法不在发送侧而在检测侧：校验 Azure 回显 `session.updated` 里 voice 生效成了什么。两种规制互斥，而且是**协议层硬限制**：同一会话中途 `session.update` 把音色从 Azure 家族改成 OpenAI 家族被拒（`invalid_request_error`，`param=voice`，"Cannot update voice from AzureVoice to OpenAIVoice"），被拒后会话保持原音色、后续念题与模型轮都是同一个 Azure TTS 声音；构造不出"念题一个声、回答一个声"，数字人永远只有一条音频源、一条 viseme 流。反方向（开场模型音色、中途改 Azure）未测，按错误信息推测同样被拒。

### Claim: 两类数字人头像=两条合成路线——video 素材回放 + viseme 神经渲染嘴部，photo 单图 + VASA-1 逐帧生成整头；session 构造必须按头像类型分支
- **ID**：voice-live-agent-c16
- **来源**：[[Voice-Live系列05：两类数字人头像]]
- **首次出现**：2026-09-23
- **最近更新**：2026-09-25
- **置信度**：0.85
- **状态**：active

> `type: photo-avatar` 是后端路由开关、`model: vasa-1` 是版本化声明；`style` 本义是"另一段实拍素材"故 photo 头像无 style、连续参数 `scene` 取代之；session 构造器与 agent metadata 必须按头像类型分支——`avatar_verification_failed` 校验失败案例实证。素材边界与 RAI 身份闸门：photo 用真人照片需 consent 视频+人脸比对核验 / AI 生成虚拟人免 consent / 卡通非人类比例明确不支持（VASA-1 潜空间在真实人脸上训练）；自定义 video 头像只能真人 ≥10min 实拍。成本结构：自定义 video=重资产（训练 $600–1,440/个 + endpoint hosting ≈$432/月/个），自定义 photo=一次性 creation 费无 hosting、换形象边际成本≈0；会话计费两类同表（$0.50/$0.60 每分钟）。推荐逻辑按呈现窗口分：头像框/小窗→photo（脸更生动且 512×512 短板不暴露）；半身/大屏/品牌服装/竖屏立牌→video；photo 仍 public preview 需核 region/SLA。传输层两类完全相同（同一 ICE/SDP/WebRTC/H.264）。


### Claim: session 字段三层归属与开轮/生成两关分离——Agent 模式下 create_response 从调节器退化为总闸
- **ID**：voice-live-agent-c17
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-23
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> session 字段按控制权归属分三层：检测器参数（`threshold`/`silence_duration_ms`/`end_of_utterance_detection`）归 Speech 层；行为策略开关（`create_response`/`interrupt_response`/`auto_truncate`）归编排层；生成约束归 LLM 层——`turn_detection` 是跨层混合对象（与 [[speech-technology-stack]] 的功能流水线三层是不同切分轴，互为补充）。**开轮与生成是两个独立关卡**：`create_response` 只管要不要开轮、`instructions` 只管轮里说什么；关掉自动开轮后提示词"无处施力"而非"失效"，反向手动发不带约束的 `response.create` 模型照样自由发挥。"谁开轮 × 怎么约束"叉乘出七种使用形态（全自动/应用节拍/受约束轮次〔模型模式独有〕/脚本朗读/旁路生成 `conversation: "none"`/分阶段混合/push-to-talk），判断顺序：谁决定何时答 → 每轮任务是否一样 → 要不要托管知识库工具 → 音频质量与判停精度（正交）。应用节拍副产品=彻底消除 `conversation_already_has_active_response` 撞车；`interim_response` 是 Agent 推理耗时时编排器推的填充语，应用节拍下不出现；`create_response=false` 不影响数据采集（VAD 仍 commit/生成 user item/转写照跑）。Agent 模式拿走 session 级与 per-turn `instructions`（实测报错 "Overriding instructions in response.create is not supported"），保留 item 注入与 interim_response——模型模式"开轮但只说一句确认"的中间档在 Agent 模式不存在；`conversation.item.create` 是两种模式下唯一的内容级操控手段（官方 Agent quickstart 开场白=先塞 system item 再发空 `response.create`；官方原话 response 属性 "later overridable using the response.create event"）；VAD/EOU 参数可预置于 Agent metadata `microsoft.voice-live.configuration`（512 字符分块）。级联（文本）模型下 `modalities: audio` 是假的——音频由 Azure TTS 合成，"让模型小声慢点说"的提示词不可能生效，韵律要调 `voice.rate`/`voice.temperature` Speech 层参数〔文章自标推断，0.7〕；转写主链路（文本模型下 azure-speech 自动开启）/旁路（gpt-realtime 下仅留记录）随模型翻转。


### Claim: Agent 的价值=交给它的内容决定权；重复回应=开轮关卡放行次数，与提示词无关——转写指纹排查法与 response.created 验证标准
- **ID**：voice-live-agent-c18
- **来源**：[[Voice-Live系列07：重复致谢排查]]、[[Voice-Live系列08：应答门控]]、[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-24
- **最近更新**：2026-10-02
- **置信度**：0.85
- **状态**：active

> "谁开轮 × 谁给内容"2×2 控制权矩阵：external API 与 bank linear 两种 persona 同在"应用开轮 + 现成文本逐字读"行——Agent 价值为零且 Agent 模式是负资产（丢 per-turn `instructions`/多一圈 Foundry runtime/无 `interim_response`），应走 `?model=` + 最小模型（生产 external-brain persona 用 gpt-4.1-mini 即此用法）；**传声筒也绕不开模型**——Voice Live 没有"说这句话"事件，文本进 TTS 的唯一入口是 response、response 的唯一入口是模型（`?model=`/`?agent_id=` 必选其一）；response 档是串行两段不是并列选项：门控链 VAD→EOU→LLM judge→两段式提交归应用侧、与 model/agent 无关，开轮后"说什么"才轮到二选一。VL07 生产实证：**重复回应=开轮关卡放行次数**——三个开轮来源要分别关（VAD 判停走 `create_response`；前端"我答完了"补发的裸 `response.create` 不走 VAD 也不受 `create_response` 管；无噪音也能三次：中途停顿/说完停下/按钮补发，噪音与回声只是放大器）。转写指纹排查法：每个 `response.created` 向前配对最近 user item 的转写——空=噪音 / 半句=停顿 / 复述自己的话=回声；级联模型下先开轮再等转写（`response.create` 在 `speech_stopped` 时即发），读日志按此顺序。十三步完整流程三段归属：门控段全在应用侧与挂不挂 Agent 无关 / 开轮生成段仅推理是 persona 定义生效处 / 播出段；两个易漏点：judge 异步竞态复查（放行瞬间用户又开口则丢弃）、`acked` 只翻一次。验证标准：`response.created` 次数严格等于门控放行次数（面试场景=读题次数），多出的每一个都能用指纹表分类。
>
> 2026-10-02 修正（Voice Live 系列09）："传声筒也绕不开模型"只对了前半句——response 确实是文本进 TTS 的唯一入口，但 `response.create` 可带 `pre_generated_assistant_message`，服务端对给定文本直接合成音频、跳过模型推理（`input_tokens: 0`），所以 response 不一定调模型。本条"Agent 价值为零 / 应走 `?model=` + 最小模型"的结论不受影响且被坐实：模型在嘴型会话里只当会话宿主与保险丝，详见下方脚本朗读机制化 Claim。

### Claim: 脚本朗读的机制化——`pre_generated_assistant_message` 让 response 不调模型，读题从 prompt 约束变机制约束；模型是会话宿主与保险丝而非脑子；字与声是两层，旋钮不等于生效
- **ID**：voice-live-agent-c19
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **置信度**：0.85（photo avatar + gpt-5-mini 实测 `input_tokens: 0`、首字 0.26~0.35 s；2026-10-01 `voice.type` 允许清单由 Azure 报错原文给出）
- **状态**：active

> 读题三代路径：第一代 `conversation.item.create(role=assistant)` + 裸 `response.create`（隐式 prompt 约束，模型把 assistant item 当"我已说过"回 Understood 或自己编题）→ 第二代 per-turn `instructions` 带 "say ONLY this, verbatim"（显式 prompt 约束，gpt-4o 可靠、换 gpt-5-mini 后中后段按对话历史惯性"出下一题"）→ 第三代 `response.create { response: { pre_generated_assistant_message } }`（**机制约束**，文本根本不进模型、不可能改写；API 参考原文 "bypassing model inference for text generation"，三个 API 版本都有，`role` 必须 assistant、单个 text 部分）。实测要点：事件流与普通 response 一样（`response.created → audio_transcript.delta/done → response.done`，avatar 模式下音频走 WebRTC），现有按 response id 的送达确认一行没改；`response.done.usage.input_tokens: 0`、只计 TTS 输出音频 token，读题环节模型输入成本归零；文本仍进对话历史，后续真正的模型回合知道数字人说过这句——这也正是第二代读法漂掉的原因，切回自由轮次要显式带 per-turn `instructions`（模型模式）或先塞 system item 声明阶段切换，不要指望模型从历史里读懂。**堵口子要用协议级开关而非 prompt**：候选人停顿后自动回复 `create_response: false`；前端"我答完了"后的裸 `response.create` 在线性模式不发；嘴型会话（external / linear / judged）**不挂 Agent** 走模型模式——Agent 模式拒绝 per-turn `instructions`（"Overriding instructions in response.create is not supported"）且 agent 自己的指令会赢过任何 assistant item，实测一次读题被 agent 变成一句 "Thank you."，是系列06"第三行下 Agent 模式是负资产"的现场版；读题用 `pre_generated`。**送达确认要看内容**：运行时把 `audio_transcript.done` 转写与题目归一化比对（TTS 读法下永不该触发、触发即回归），测试时抓 WS 帧断言 `pre_generated_assistant_message.content[0].text` 等于卡片题目——系列07 管次数、本条管内容。**模型是会话宿主不是脑子**：建连 URL 必须带 `model=<区域原生模型>` 或 `agent_name`，没有"纯 TTS 会话"类型，VAD / STT / TTS / avatar 都挂在模型会话上；嘴型会话里它一句不生成，只当宿主、当保险丝（reader prompt 作 system item 注入，万一误发裸 `response.create` 也只读稿不发挥）、真正用到它的只剩编辑器 Playground；彻底不配模型要换成 Speech 服务的实时 TTS avatar 并自建 VAD / STT，即退回自建级联流水线，对"题库驱动 + 要听 + 偶尔 judge 出声"不划算。**代码与 prompt 的分工原则**：能用机制绝不用 prompt，prompt 只管模型生成的字——题目一字不差（`pre_generated`）/ 不插话（`create_response=false`）/ 不追问（judge verdict 集合由代码给，`follow_up` 直接不认）/ nudge 不变相提问（疑问句守卫）/ 不泄露评分（judge prompt 不放 rubric）/ 何时说（状态机 + 计时器）归机制；用词、耐心、是否致谢归 prompt。三种"嘴"：linear / judged / external 都走 `pre_generated` TTS，只有 Playground 让 Voice Live 内模型"想"；judged 模式的 LLM 在**后端**出结构化 verdict。**字与声是两层**：prompt 碰不到语音层——语速、表现力 / 情绪、发音走 `session.voice`（`name` / `temperature` 0~1 表现力 / `rate` "0.5"~"1.5" / `style` / `prosody` / `custom_lexicon_url` / `custom_text_normalization_url`），是**会话级参数不是逐句 SSML**（`pre_generated` 文本是纯文本、不支持内联 `<speak>`，"这题读慢一点"要在两次读题之间 `session.update` 改 voice；情绪不能像 `express-as` 逐句指定）。两个陷阱：管理端的语音温度 / 语速旋钮只被旧构建器用到、实际会话构建器只传 `name` 与 `type`——调了没效果，修法接进去并用 live spec 断言 `session.updated` 回显；接上之后原本"无害"的输入范围要重审（超范围会让 `session.update` 被拒、整条语音通道 "Voice unavailable"，须 API 边界 + 编辑器范围 + 构建器 clamp 三处同做）。**`voice.type` 与模型是硬约束**（2026-10-01 原生 WebRTC 入口实测）：`azure-realtime` 只配 `azure-realtime-native`；`gpt-realtime` 配 `openai` / `azure-standard` / `azure-platform` / `azure-custom` / `custom` / `azure-personal` / `avatar-voice-sync` 七种但不含 native；配错报 `invalid_voice_type`，而失败形态是 `rtc.call.error` 回来但 SDP answer / PeerConnection / 出向音频全正常只是永远无回复——排查判据必须是业务信号（转写出现、`response.created`、下行 RTP 字节增长），不是 `connectionState === "connected"`。一句话：**Voice Live 里的模型是会话的宿主，脑子在后端，嘴用 TTS，说什么字由 prompt 管、怎么发声由 `session.voice` 管，而每一条"以为在控制"的路径都要抓 WS 帧证明它真的接上了。**

### Claim: 数字人弱网表现的事实清单与两条 Azure 硬约束——Azure 已做码率自适应、静态杠杆只能建会话时定（bitrate，另有 resolution / crop / scene）、1080p 一帧解不出仍吃带宽、胖视频饿死同车音频、关画面保声音、上行自伤、UDP 封锁无画无声；`session.avatar.connect` 每会话一次与 avatar 创建速率限制决定"关画面立即、开画面冷却"
- **ID**：voice-live-agent-c20
- **来源**：[[Voice-Live系列12：数字人弱网表现]]、[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-04
- **置信度**：0.85（2026-09-30 真机四档 UDP 限速 + 落地回填 + 六轮端到端验证；2026-10-03 速率限制与可调字段两处更正）
- **状态**：active

> 七条已确认事实：① Azure 发送端协商 REMB 并随接收端估计自动降码率（1080p 2382→718 kbps），应用不重复做；② 客户端 `b=AS` 被忽略、会话中 `session.update` 改 `avatar.video.bitrate` 被静默忽略，码率只能建会话时定；③ 1% 丢包 + RTT 约 600 ms 下 1080p 一帧解不出却仍吃约 1 Mbps（抖动缓冲 369 ms < RTT，NACK 迟到，GOP 报废），`freezeCount` 为 0 是假象，同档位 512×512 照片数字人照播；④ 画面与声音共用一条 RTP 传输，3% 丢包下 1080p 死前原始补偿率 31%、关视频轨后 2.5%、RTT 少 340 ms，两轮复现；⑤ 关画面留声音可行（保留 `m=video` 但 `a=inactive`，去掉 `m=video` 被拒）但只能建连时定；⑥ 麦克风上行 PCM16 24 kHz 加封装 540~680 kbps 在 300 kbps 上行下挤死自己的 SDP（自伤），降 16 kHz 消除且 A/B 词错误率均 0.0%；⑦ Azure 只下发 UDP 3478 TURN 无 TCP 候选，UDP 被封既无画面也无声音（avatar 模式下 WS 上不发 `response.audio.delta`），兜底是重建不带 avatar 的会话让 PCM 走 WS。**照片数字人的码率优势只约 2.4 倍**（645 vs 1548 kbps）而非一个数量级——修正系列05 / 11 口径，真正差异是每帧 1~2 包 vs 5 包以上带来的可解码性；原「说话 / 静音码率倒挂（静音期 2.5~3.5 Mbps 最贵）」结论**已于 2026-10-03 作废且不再复测**：两次复现均持平（约 1.6~1.8 Mbps），差别在读题期 12.5 fps / 每帧 17 KB 对静音期 25 fps / 每帧 8 KB，乘积持平，下游不再按静音期突发取值。「唯一杠杆是 bitrate」也已更正：SDK 生成模型里 `VideoParams` 还有 `resolution` / `crop`，`AvatarConfig.scene` 的 `zoom` 已实测有效（0.78 得头肩像）。**前提是 RTT 约 300 ms 起**（亚洲到 Sweden Central），用户在区域附近则同样丢包率不触发——这就是同区域 Azure Virtual Desktop 跑浏览器演示效果更好的机制，选离用户最近的数字人区域比任何码率调优更有效。**两条硬约束**（落地才撞到）：`session.avatar.connect` 每会话只接受一次、中途不可重协商（再发 offer 回 "WebRTC connection is in connected state"），开关画面都要重建整条会话约 5 秒；avatar 会话创建有速率限制（精测每滚动 60 秒最多新建 3 个、关闭不退还；早先「约 20 秒」是错误反推，2026-10-03 更正），被拒会耗尽重连预算把会话打成"语音不可用"——与系列02 备忘的配额不是同一限制（单会话最长 60 分钟、数字人说话态 30 分钟 / 空闲 5 分钟、每资源 30 新连接/分钟；移动端 iOS Safari autoplay 与蓝牙回声不在已验证范围）。由此降级必须不对称：关画面立即、开画面冷却 60 秒且失败门槛 45→90→180 翻倍。实施形态（P0~P4 全自动、A~E 五级网络基线、免阈值主触发、六轮真机实践）归方法页 [[weak-network-adaptive-degradation]]；ICE 候选与直连 / 中继拓扑归 [[realtime-protocol-selection]]。五条明确不做：不给用户选网络档位、不自己实现码率自适应、不用 `b=AS`、不用冻结次数当健康指标、上行不改走 WebRTC（官方 WebRTC 模式不支持 avatar）。

### Claim: Voice Live 的一组不一致是三条产品线的拼接缝——输入默认 24 kHz 是 Realtime 协议继承而非语音工程选择，WS 不收 Opus、WebRTC 模式不带 avatar 同一根源；对照 OpenAI Realtime 浏览器走 WebRTC Opus 弱网天然好，本方案更吃网络正因为数字人
- **ID**：voice-live-agent-c21
- **来源**：[[Voice-Live系列01：Agent实现架构]]（2026-09-30 新增 4.5.1 / 4.5.2）
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **置信度**：0.75（基于文档与观察行为的推断，文章自标微软未公开说明；16 kHz 降采样已 A/B 实测）
- **状态**：active

> 三条不一致——"Speech SDK 收 Opus 而 Voice Live 不收""输入默认 24 kHz 而识别器原生 16 kHz""浏览器 WebRTC 模式能压缩却带不了数字人"——不是技术上的奇怪，是产品拼接的缝。Voice Live 由四块不同出身粘成：会话与事件协议来自 **OpenAI Realtime API**（为后端与电话集成设计：WebSocket、JSON、base64、pcm16 / G.711、24 kHz 默认）；识别 / VAD / 降噪 / TTS 来自 **Azure Speech 服务**（自有 SDK 面向客户端、收压缩输入、识别管线原生 16 kHz）；数字人来自 **Speech 的 TTS Avatar**（独立 WebRTC 媒体管线：avatar 媒体服务器 + ACS 中继，信令借道会话 WS，只出不进）；**Voice Live WebRTC 模式**（2026 新加，音频双向走 RTP、事件走 data channel）是另一条独立管线。读法：不收 Opus 是事件协议要与 Realtime 客户端兼容、音频枚举跟着 Realtime 走；24 kHz 默认同一根源（`pcm16` 在 Realtime 协议里定义上就是 24 kHz，.NET SDK 原话 "default sampling rate (24kHz)"，输入输出同一枚举、单改输入破坏对称）；WebRTC 模式不支持 avatar 是数字人自己有一条 WebRTC 管线、新模式是另一条、两条还没合并（官方 "Avatar configurations are currently unsupported with side-band control" 的 currently 表明微软自己也当待办）；浏览器直连数字人就得用为后端设计的 WS 上传 PCM 麦克风。对原生多模态模型（`gpt-realtime` / `gpt-live`）24 kHz 是对的（音频直接作 token 进出、模型在 24 kHz 上训练、合成自然度靠 12 kHz 以内高频）；级联配置（如 `gpt-5-mini`）输入先过 Azure 语音转文字、原生 16 kHz，多传的那段 Azure 自己丢掉——`input_audio_sampling_rate` 只接受 16000 / 24000 本身就说明 Azure 清楚级联用户不需要 24 kHz。对照 OpenAI 自己的 Realtime：WebSocket 给后端与电话（pcm16 / G.711 base64），WebRTC 给浏览器与移动端（Opus 几十 kbps、无视频），弱网表现天然好；本方案比 OpenAI 默认形态更吃网络正是因为数字人——上行被迫 WS 传 PCM、下行多一条 1080p 视频轨。时间线上是过渡态：先用 Realtime 协议把 Speech 能力与数字人挂上，再补面向浏览器的 WebRTC 模式，最后一步才是把数字人接进新模式。若将来换成原生音频模型，输入降 16 kHz 的结论要重新评估。

### Claim: 数字人走 Speech 的 avatar 配额而非 Voice Live 那张表，受两条独立限制——同时活跃 5（容量语言，关闭即释放）+ 每滚动 60 秒新建 3（限流语言，关闭不退还、窗口锚定创建时刻）；配额体系里没有可申请的 avatar 对象，Azure 侧观测不到被拒
- **ID**：voice-live-agent-c22
- **来源**：[[Voice-Live系列13：数字人配额与限流]]、[Quotas and limits for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)（官方配额页 avatar 一节）
- **首次出现**：2026-10-03
- **最近更新**：2026-10-04
- **置信度**：0.8（实验 A/B/C + 作用域对照 + 纯语音压测，官方文档确认归属；并发作用域与 5 分钟空闲断开未验）
- **状态**：active

> 官方配额页明说 Voice Live 中的 avatar 遵循 *Real-time text-to-speech avatar* 一节（S0：新建 2 次/分钟、说话 30 分钟、空闲 5 分钟），所以同一资源上两套配额、数字人走更严那套，系列02 记的「30 新连接/分钟」是纯语音的。实测把它展开成**两条独立限制**：① 并发上限 5——第 6 个返回 `avatar_service_resource_exhausted`（"maximum processing capacity"，容量陈述），关掉 1 个立刻腾位；② 创建速率每滚动 60 秒 3 次（文档写 2）——第 4 个返回 `rate_limit_exceeded`（`invalid_request_error`，纯限流词汇），`Retry after` 的值是最老一次创建滚出 60 秒窗口的剩余时间（50 + 23 = 73 ≈ 12 + 60），三个全关后立刻再建仍被拒，**关闭不退还**。两条叠加得出操作规则：**5 并发能到但不能一下子到**，同一秒发起 5 个只有 3 个进得去，到 5 并发要分两批约 2 分钟，批量进场必须错开或排队。速率限制**按资源计已实测**（A 耗尽后同机同 IP 同凭据同订阅下 B 仍有完整额度），横向加资源有效；并发作用域未验。纯语音完全不碰这条限制，直连后端压到约 120 次/分钟、60 并发零失败未触顶——关掉数字人并发能力差 12 倍以上。**框架**：avatar 不是服务而是 Speech 的附属能力，因此 Foundry Quota 页无此行、Request quota 按钮无用、账户 usage API 为空、`Microsoft.Quota` 返回 BadRequest、区域 usages 287 项无一是 avatar，拒绝以带内 `error` 事件从 WS 回来而非 HTTP 4xx，Azure Monitor `ClientErrors` 为 0——**唯一观测点是自己的应用**。要提并发只能开支持票请求提高「并发数字人渲染会话数（当前 5）」这个服务端限制，规划时按固定约束对待。Foundry Quota 页上 `OpenAI.Standard.tts-hd` 的 3 RPM 是 Azure OpenAI 的 TTS 部署容量分配，与 avatar 的 3 次/60 秒毫无关系，也是「`voice.type` 别切 `openai`」的具体理由。实现层三类常见错：本地账本窗口与 Azure 不一致（一次观测推不出窗口长度）、账本只在内存跨不过刷新且配额是资源级、把限流当永久失败而不解析 `Retry after` 重试。

### Claim: 给会话挂「大脑」有且只有三条路径——原生 `model=` 只认按 region 预部署的清单、BYOM 用 `profile` 选上游协议并随之定死直通或级联、Agent 三件套无 profile 且架构上是级联；"not supported in this region" 与 "Bring Your Own Model" 是两扇门而非矛盾
- **ID**：voice-live-agent-c23
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]
- **首次出现**：2026-10-05
- **最近更新**：2026-10-08
- **置信度**：0.8（同资源原生 / BYOM 建连探测 + 官方 BYOM 专页与博客原话对照）
- **状态**：active

> 三条路径是三组互斥的连接参数：① 原生 `model=<name>`，Azure 预部署全托管，清单是全局"支持"清单、开通按 region，文档领先 rollout（两次探测相隔 12 天就有模型从拒到收），能不能用要对目标资源实测；② BYOM `model=<你的 deployment>` + `profile`，模型在自己的 Foundry 资源里（普通 Speech 资源不支持，跨资源加 `foundry-resource-override`，chat / anthropic 模式需 managed identity 有 deployment 权限），**不查** region 清单；③ Agent 三件套（`agent_name` / `agent_version` / `project_name`），大脑与编排配在 Foundry 侧。**profile 不是配置档案而是集成模式**：它只作用在"想"这一步，选 Voice Live 用哪套上游协议调你的 deployment——`byom-azure-openai-realtime` 音频直通、`byom-azure-openai-chat-completion` 与 `byom-foundry-anthropic-messages` 级联（Voice Live 保留 STT / TTS / avatar，只把"想"以文本交出去）；协议定了音频路径就定了，"原生 Realtime vs 级联"的取舍在 BYOM 里变成一个 profile 开关。不能从部署名推断（名字是任意字符串、直通还是级联是主动架构选择、跨厂商协议是硬差异），一个 Responses API 也统一不掉三条（realtime 被**传输物理**隔开——要双向流式音频 WebSocket 而非 request/response；anthropic 被**厂商边界**隔开），所以 profile 短期不会消失。决定性证据：原生路径被拒的三个模型恰是文档点名"支持但未预部署、请走 BYOM"的三个；同名同资源原生拒、BYOM 通；BYOM 建连不校验部署名，但校验 profile 与协议匹配。方法学：`invalid_model` 区分不了"region 没开"与"名字不存在"，结论只写到证据能支持的那一步。

### Claim: 一个「模型」字段承载两种互不兼容的语义是 region 报错的根因——judge、打分、agent 底层模型都吃自有 deployment，唯独 Voice Live 原生 `model=` 不吃；修法是拆成「推理模型」与「语音会话模型」，而 realtime 能产文本却只走自己的 WS 协议，给拆分补上实测依据
- **ID**：voice-live-agent-c24
- **来源**：[[Voice-Live系列14：模型接入的三条路径]]（第七节）、[[Voice-Live系列15：realtime模型与数字人]]（第七节）
- **首次出现**：2026-10-05
- **最近更新**：2026-10-08
- **置信度**：0.75（单产品配置链梳理 + 文本面逐个探测）
- **状态**：active

> 用到模型的四处里，三处（judge、评估打分、Foundry agent 底层模型）走 Foundry 的 deployment 寻址，自有 deployment 名是唯一正确填法；第四处 Voice Live 原生 `model=` 只认本 region 预部署清单。一个字段同时喂这四处，填自有 deployment 则 chat 侧全对、语音侧立刻 `invalid_model`——毛病不在"自有 deployment 不该用"，而在一个字段两种语义。修法：推理模型（judge / 打分 / agent 同步）与语音会话模型（独立模型名 + native / byom 开关 + profile）分开；原生下拉只列**对本资源实测 ACCEPTED** 的模型（文档清单会混进 region 没开的），保存前再实测复校。**嘴型会话不必为口径一致拖进 BYOM**：语音腿不推理（连不存在的部署名都能建连），换 BYOM 只换宿主与计费口径，却要付 Foundry 资源、权限、级联延迟的代价。系列15 补实测：realtime 部署经自己的 WS 协议 `modalities: ["text"]` 能返回精确 JSON，但 chat completions / Responses（HTTP 与 WS 模式）全部 unsupported——推理侧是一批并发 HTTP 调用，所以语音会话模型可以是 realtime（混合式）、推理模型不可以，"不是能力不够，是协议对不上"。顺带：部署 `capabilities` 里没有 realtime 正向标记（只是 `chat_completion` 为 false），BYOM realtime 下拉若复用 chat 清单会一个可选值都没有。

### Claim: 数字人 WebRTC 建连失败的降级与 ICE 断开后的恢复都必须新建会话——`session.avatar.connect` 在 ICE 从未连通时再发同样被拒，"WebRTC connection is in connected state" 的意思是"本会话已 connect 过"而不是"ICE 连上了"；降级目标是新会话改 `output_protocol: websocket`
- **ID**：voice-live-agent-c25
- **来源**：[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]、[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-14
- **最近更新**：2026-11-16
- **置信度**：0.8（企业安全客户端设备实测：原会话重发 3 次全部被拒；WS 下发实测可用）
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[Global-Secure-Access：微软SSE的设计与实时媒体问题]]（2026-10-21 修订），修订后原文仍含本条的数字与结论

> 现象签名：数字人无画无声，但候选人说话能被转写、模型文字回复正常——因为两条通道里坏的只有 avatar WebRTC（画面与声音两条 RTP 轨；avatar 模式下 Azure 不在 WS 上发 `response.audio.delta`），TCP 上的 WS（上行、转写、文字、SDP 信令）正常；服务端 T+23~40 秒收到 `webrtc_connection_invalid`（`avatar_rate_limited=False`，不是限流），随后 `close_reason=azure_stream_ended` 循环重连。对 10-02「每会话 connect 一次」硬约束的补充：**ICE 从未连通时也只接受一次**，在原会话上重建 PeerConnection、重发 offer 的恢复逻辑会被全部拒绝；每次新建会话又消耗 avatar 新建限流（每滚动 60 秒 3 次），恢复被进一步推迟。前端两条改进：① 先走 WebRTC，ICE 若干秒内未进 `connected` 或候选对持续 `respRecv=0` → **新建会话**并把 avatar 改为 `output_protocol: websocket`（多数用户仍享 WebRTC，企业安全客户端下用户也能看到数字人）；② 检测到 ICE 停在 `checking` 且 `respRecv=0` 或拿不到 relay 候选时直接提示"网络安全客户端可能阻止了音视频连接"并走降级，不静默等 40 秒。复现不必依赖业务账号：用 Entra token 直连 Voice Live 开带 avatar 的会话，Python 走 WS 信令、Playwright 起的 Chrome 跑 WebRTC，`client_sdp` / `server_sdp` 都是 base64 编码的 `{type, sdp}` JSON。归属补充：Voice Live 下发的 TURN（`relay.communication.microsoft.com`）借用的是 Azure Communication Services 的中继，与 Teams/Skype 共用一套中继基础设施——企业网络策略对 Teams 媒体的处理会波及数字人。

### Claim: 客户端防限流最容易犯三类错——本地账本窗口比服务端窄、账本只活在内存里跨不过刷新、把限流当成永久失败；限流应解析 Retry after 等满再试一次
- **ID**：voice-live-agent-c26
- **来源**：[[Voice-Live系列13：数字人配额与限流]]
- **首次出现**：2026-10-03
- **最近更新**：2026-11-24
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> ① 客户端自己记"每窗口最多 N 次"的账本思路对，但窗口长度若凭一次观测反推，就会比服务端的 60 秒窄：2 次/20 秒等于 6 次/分钟，账本会放行一个必然被拒的请求。会话关闭后过二三十秒再连，本地窗口已过、服务端窗口未过，正是现场那句 "Retry after 7.0s" 的来路；花同一份额度的路径有三条——自愈重新握手、主动切换媒体模式、全新会话，服务端看来完全一样。② 账本若是组件内状态，每次挂载都是空的；而配额是资源级的，跨页面、跨标签页、跨用户，"重新开始"、刷新、同一资源上第二个用户同时开始、管理员后台试听都会绕过保护；本地持久化也只护得住同一标签页，多人同时开始只能靠提并发或排队。③ 建连前的错误分支把"无效模型""不支持的区域"标成永久失败、不再重连是对的，但限流相反，服务端明确告诉你等多久就能成功；和永久错误归为一类，结果是等 7 秒就能看到数字人却被直接降级。另外要补一条限流专用日志，因为服务端侧观测不到被拒事件。

### Claim: 数字人配额是按生产形态定的，不是按开发形态——正常一次会话只花 1 次新建额度，开发时反复重开一分钟就能凑满；生产上真正的上限是同时在场 5 人，批量进场要排队
- **ID**：voice-live-agent-c27
- **来源**：[[Voice-Live系列13：数字人配额与限流]]
- **首次出现**：2026-10-03
- **最近更新**：2026-11-24
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> 数一次"开始 → 语音作答"里 `session.avatar.connect` 只发了 1 次，正常路径不重复建连。各动作的花费：看后台形象缩略图 0（静态 CDN）；语音试听 1；开始会话 1；重新开始、刷新或新标签页各再 1；切换媒体模式再 1（不支持会话中途重协商，切换等于重建）；关闭会话不退还。真实用户开一次、保持最多 30 分钟，3 次/分钟很宽裕；开发时"开一次看一眼、重新开始、再看、同时后台试听对比"一分钟就凑满。生产含义：同时在场上限 5（第 6 个直接被拒），每分钟能开始 3 个（约 20 秒一个），一批 30 人不能同时开始，要排队，超过 5 并发只能提限制或横向加资源（按资源计已实测有效）。测试期的可持续节奏：只看画面就复用当前会话；需要重开时间隔约 30 秒；会话开着时别在后台试听；密集测试关掉数字人（纯语音压到 120 次/分钟仍零失败）；更密集就再开一个资源。另一个和长会话相关的硬时限：说话状态单次连接最长 30 分钟、空闲 5 分钟断开（文档原文，空闲断开后重连是否立刻撞上新建额度尚未实测）。

### Claim: 服务端看不到的限制只能自己量，但测量工具本身也要校准——用"等待结束的时刻"反推窗口会把 60 秒报成 69 秒，一个会报错数字的工具比没有工具更糟
- **ID**：voice-live-agent-c28
- **来源**：[[Voice-Live系列13：数字人配额与限流]]
- **首次出现**：2026-10-03
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验

> 脚本两种模式：并发模式按固定间隔（守住速率）一个一个加直到被拒；速率模式连开直到被拒，由 `Retry after` 反推窗口长度。第一版用等待结束的时刻反推，把等待稳定的时间（最多 12 秒）也算进窗口，报出 69 秒；改用错误帧到达的时刻后报 58 秒，与精测的 60 秒只差约 2 秒（残差来自起点取的是 offer 发出时刻，窗口大概从服务端接受连接时起算）。前提是配置必须带数字人，纯语音不建 avatar 连接，脚本应检测到并直接退出，而不是给出一个空结果。该在提限制之后、换资源之后、重要演示之前、怀疑限制变了时各跑一次。

## 冲突与演进

- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）："双通道架构"一条修订——补 HTTP 信令与 `realtime/calls` 全 WebRTC 两种形态，数字人场景 WebRTC 只承载 avatar 下行。

- 2026-11-24：/extract-knowledge 厚度补抽 Voice Live 系列 13：新增实现层三类错、配额按生产形态定、自测工具要校准三条（第一到七节已在原 Claim）。
- 2026-08-30：注入数字人渲染三路线 Claim（动态SVG下篇 Inspector 实探），页面 active 证据回填。
- 2026-09-12：注入四种语音要求分层 + viseme 工程细节 Claim（Blender 系列04，官方文档核对）——"viseme 时间轴"Claim 获得跨域（DCC 渲染端）工程续证；计算位置判据归口新页 [[compute-locus-spectrum]]。
- 2026-09-16：注入 Voice Live 系列03 延迟工程 Claim（治本/治体感二分 + 端到端 5.6s/网关 70%）——"选型光谱与延迟瓶颈"Claim 获生产实测互证；对话轮次分解归口 [[turn-taking]]、首帧成本量化归口 [[compute-locus-spectrum]]、ICE 协议工程归口 [[realtime-protocol-selection]]。
- 2026-10-02：注入 Voice Live 系列09（脚本朗读机制化 / 模型是会话宿主 / 字与声两层）、系列12（弱网七条事实 + 两条 Azure 硬约束）、系列01 4.5 增补（三条产品线拼接缝）三条 Claim；09-24 Claim 的"传声筒绕不开模型"加修正注（response 不一定调模型）。ICE 协议层压成一条 Claim 归 [[realtime-protocol-selection]]（extract 曾自主建 ice-nat-traversal 页，用户裁决暂不建、撤回），弱网降级阶梯归口方法页 [[weak-network-adaptive-degradation]]，采样率与编解码技术细节归 [[speech-technology-stack]]。系列00 导读为主题地图不含新内容，不注入。
- 2026-10-04：注入 Voice Live 系列13（数字人配额与限流：两条独立限制 / 无可申请配额对象 / 按资源计）Claim；按系列12 2026-10-03 修订**更正 09-30 弱网 Claim 三处**——「约 20 秒速率限制」改为 60 秒窗口 3 次、「唯一杠杆 bitrate」改为另有 resolution / crop / scene.zoom、「静音期码率倒挂」作废。两个候选（`concurrency-vs-rate-limit` / `quota-object-vs-service-throttle`）单篇来源不建页，登记 HOLD。
- 2026-10-08：注入 Voice Live 系列14（三条模型接入路径 / profile=集成模式定直通或级联 / 推理模型与语音会话模型拆分）两条 Claim，第二条并入系列15 第七节 realtime 文本面实测；系列15 的 EoU 两种实现归口 [[end-of-turn-detection]]、realtime 可达性与路线结论归口 [[cascaded-vs-e2e-voice]]（10-05 已先注入 §5.1 voice 会话级补充）。
- 2026-10-16：注入 Voice Live 系列17 一条 Claim（降级与恢复都必须新建会话、`connected state` 提示的真实语义、降级到 `output_protocol: websocket`）。10-02 弱网 Claim 末尾的"UDP 封锁无画无声"仍成立（对 WebRTC 下发而言），但兜底不再只有"放弃 avatar"——数字人可改 WS 下发（[[realtime-protocol-selection]]）；端口钉死机制归口 [[ice-nat-traversal]]。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1、确认 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 2 条

## 关联概念

- [[voice-agent-build-approach]] — `part-of` 语音 agent 怎么搭的决策页
- [[viseme]] — `uses` 数字人 video 头像的口型驱动信号与时间轴事件协议
- [[end-of-turn-detection]] — `uses` turn_detection 内可选的 EOU 子对象，判停精度的第二代/三代方法

- [[intelligent-dictation]] — `extends` Voice Agent 输出可从"记录说了什么"升级为"写出想表达什么"
- [[foundry-agent-type-selection]] — `grounds` Voice Live 组合方向为 Foundry Agent 类型选型提供依据

## 来源日记

- [[Voice-Live系列01：Agent实现架构]] — 架构全景
- [[2026-04-06-企业级实时语音Agent]] — 企业级实践
- [[WebSocket与WebRTC深度对比]] — WebRTC 双通道架构
- [[Voice-Live系列02：解耦Agent-Service后的架构演进]] — 解耦后三种合作模式与选型光谱
- [[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] — 降级与恢复必须新建会话、WS 下发数字人实测
- [[2026-10-14-周三]] — 诊断企业安全客户端下数字人无画无声
- [[Blender系列04：人物面试动画实战]] — 四种语音要求分层、两条 API 路线与 viseme 同步工程规则
- [[Voice-Live系列03：数字人出场延迟优化]] — 出场延迟分解与三层优化、对话轮次与外部网关实测
- [[Voice-Live系列09：脚本朗读的机制化]] — 脚本朗读机制化：`pre_generated` 三代路径、宿主模型、代码 / prompt / voice 三层分工、`voice.type` 硬约束
- [[Voice-Live系列12：数字人弱网表现]] — 数字人弱网实测：码率自适应、1080p 失效、胖视频饿死音频、关画面保声音、两条硬约束、客户网络基线
- [[Voice-Live系列01：Agent实现架构]] — 4.5.1 输入采样率 24 kHz 的来历、4.5.2 三条产品线拼接缝（2026-09-30 增补）
- [[Voice-Live系列02：解耦Agent-Service后的架构演进]] — 开放问题 12（会话时长上限备忘）/ 13（终端边界）
- [[Voice-Live系列00：导读]] — 系列导读：七张主题地图与已定决策速查（不含新内容，作系列入口）
- [[2026-09-30-周三]] — 系列09~12 与 00 成文、弱网落地与实测回填的当日记录
- [[Voice-Live系列13：数字人配额与限流]] — 数字人配额与限流：文档值 vs 实测值、并发 5 与新建 3 次/60 秒、为何没有可申请的 quota
- [[Voice-Live系列12：数字人弱网表现]] — 2026-10-03 修订：码率倒挂作废定稿、服务端可调字段清单更正（resolution / crop / scene.zoom）
- [[2026-10-03-周六]] — 系列13 成文与回链的当日记录
- [[Voice-Live系列14：模型接入的三条路径]] — 模型接入三条路径：原生清单按 region、BYOM profile 定直通或级联、推理模型与语音会话模型拆开
- [[Voice-Live系列15：realtime模型与数字人]] — realtime 与数字人：EoU 两种实现、文本驱动已验证、音频驱动证据边界、realtime 文本面只走 WS
- [[2026-10-05-周一]] — 系列14/15 成文的当日记录
