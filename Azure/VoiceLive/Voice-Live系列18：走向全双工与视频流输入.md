---
title: Voice Live 系列 18：走向全双工与视频流输入
created: 2026-12-20
tags:
  - azure
  - voice-live-api
  - gpt-live
  - full-duplex
  - streaming-video
  - skydive
description: 把 StreamingVLM、ThinkStream、GPT-Live-1.2 和 Skydive 放在一起看技术栈怎么走到今天。两篇论文分别解决持续地看和边看边想，GPT-Live 从 1 到 1.2 把全双工、前台与后台分工、会话摘要和视频输入做成了公开接口——前台边听边说、持续收到采样后的画面，推理和工具交给后台，后台每次委派最多拿到八张画面；Skydive 则让同一个前沿模型持续看桌面、边看边做。和开源社区里分散在 MiniCPM-o、JoyAI、Qwen3-Omni 上的双工方案相比，GPT-Live-1.1 和 1.2 是一条已经在用的双工路线；它的内部实现仍未公开，Azure 侧的视频接入目前只见于发布文；12 月 21 日起 Azure Speech Voice Live 也能经 WebSocket 接 GPT-Live 预览，走的是一条新路径和原生事件协议，数字人和视频还没有接上。
---

# Voice Live 系列 18：走向全双工与视频流输入

写[系列 04](Voice-Live系列04：GPT-Live-1对数字人方案的影响.md) 时，GPT-Live-1 刚发布，我的结论是全双工把 Voice Live 里那台"轮次机器"吃掉了：传输层一直是全双工的，真正卡住的是模型层听和说两态轮替的状态机。三个月后，这条路又往前走了两步。这几天为了回答[系列十](../../Notes/AI/computer-use/Computer-Use与Browser-Use系列十：从轮询到流式.md)里 Skydive 留下的问题，我读了 [StreamingVLM](../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md) 和 [Thinking in Streaming Video](../../paper/2026-12-20-Thinking-in-Streaming-Video（上）.md)；Skydive 发布四天后，OpenAI 在 12 月 18 日放出 [GPT-Live-1.2](https://openai.com/index/introducing-gpt-live-1-2/)，把实时视频输入开放到了 API。

在系列十里我写过一句："今天做不了的是模型端，没有公开模型能吃视频流出动作流，Realtime API 也只有音频。"这句话现在要部分改写。下面按技术栈记我看到的变化，事实以 2026 年 12 月 20 日的公开文档为准（第八节按 12 月 22 日的文档更新过）；拿它做实验、和数字人组合、改自己的项目，留到后面做了再回填。

## 一、把四者放在一起

| 研究维度 | StreamingVLM | ThinkStream | GPT-Live-1.2 | Skydive |
|---|---|---|---|---|
| 持续视频输入 | ✅ | ✅ | ✅ | ✅ |
| 原生实时语音交互 | 论文未覆盖 | 论文未覆盖 | ✅ | ✅，语音输入 |
| 增量理解 | ✅ | ✅ | ✅ | ✅ |
| 主动选择响应时机 | ✅ 逐秒解说或 `...` 沉默 | ✅ silent / response，奖励里有时机 | ✅ 每秒多次决定说、听、停、插话 | ✅ |
| 静默时处理新信息 | ✅ | ✅ | ✅ | ✅ |
| 专门的中间推理记忆 | 未采用该设计 | RCSM | 内部实现未公开 | 未公开 |
| 长会话压缩 | KV 窗口与连续 RoPE | 视觉淘汰与推理记忆 | 公开了会话摘要与换语音引擎 | 未公开 |
| 全双工音视频 | 未覆盖 | 未覆盖 | ✅ | 持续音视频感知与动作交错 |
| 后台任务执行 | 未覆盖 | 未覆盖 | 委派给后台 | Computer Use |
| 持续桌面操作 | 未覆盖 | 未覆盖 | 可经后台的 computer use 集成 | ✅ |
| 开放程度 | 论文与开源代码 | 论文与开源代码 | 公开 API | 未开放同等产品接口 |

![四者各往前走了哪一步，以及改动落在训练、推理运行时、模型接口、交互与执行架构的哪一层|900](../../asset/voicelive-duplex-video-evolution-2026-12-20.svg)

四者解决的问题是一层层往上叠的。StreamingVLM 让模型在有限显存里**持续地看下去**：视觉和文字分开留窗口，淘汰后连续重排位置，再用 SFT 让模型适应这种残缺的历史。ThinkStream 让模型**边看边想**：每一块先写一段推理，再决定沉默还是回答，推理文字留下来当记忆，画面被淘汰，奖励里专门有一项管"说得早了还是晚了"。GPT-Live-1.2 把**边听边说、直接看视频、前台与后台分工**做成了一个公开接口。Skydive 再往前一步，让模型**边看边做**，动作会改变它看到的下一帧。

两篇论文证明了这些行为可以在基本不动 Transformer 主干的情况下，靠训练、输入组织和推理运行时一起改出来。GPT-Live 和 Skydive 走得更远，但内部实现都没有公开，所以下面凡是拿论文去解释它们的地方，只是对照，不是推断它们用了同样的 KV 管理或训练方法。

## 二、全双工：从轮次状态机到连续决策

系列 04 里我把"双工"分两层判：传输层（WebSocket、WebRTC、RTP）一直是全双工的，麦克风上行和 TTS 下行同时流动；卡住的是模型层。gpt-realtime 是听、判停、提交、生成、播放的离散轮次，"打断"是平台机制。[GPT-Live 的发布文](https://openai.com/index/introducing-gpt-live/)说得很直接：它不再处理一串分开的消息，而是**在生成输出的同时持续处理输入**，每秒多次决定说、继续听、停下、插话还是调用工具。[GPT-Live-1.2 的模型页](https://developers.openai.com/api/docs/models/gpt-live-1.2)延续这条线：能一边说一边听，还能对用户镜头里的东西做出反应；停顿时什么时候接话，用 speech eagerness 调。

这和两篇论文的"什么时候开口"是同一个问题，只是粒度不同。StreamingVLM 和 ThinkStream 都按一秒一块来决策：StreamingVLM 用逐秒交错的画面和解说、没话时输出 `...` 来学沉默，ThinkStream 每块输出 `<silent>` 或 `<response>`，再用时间奖励惩罚说早说晚。GPT-Live 的决策不再等一块画面切完，而是在连续的音频流上每秒做很多次。Voice Live 那一侧，[系列 06](Voice-Live系列06：轮次控制的五道关卡.md) 的五道关卡、[系列 15](Voice-Live系列15：realtime模型与数字人.md) 的 EoU 判停，本质上是在半双工模型外面模拟自然对话；全双工模型把这件事收进了模型自己。

轮次消失之后，"一轮"这个概念也不再由服务给出。Azure 的 [GPT-Live 转写说明](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-live#read-transcripts)写得很清楚：输入和输出转写各带时间范围，片段边界跟着音频节奏走，不是语义上的轮次；两个人的片段可以交错；服务不会给一个权威的"这一轮结束了"的事件，需要轮次视图就由应用自己拼。[系列 08](Voice-Live系列08：应答门控.md) 里由应用补回的"这句话说完了没、这道题答完了没"，在全双工下仍然是应用的事，只是不再需要应用替模型决定何时开口。

"原生"这个词要说准。OpenAI 讲 GPT-Live 工程实现的 [How we built a realtime system for responsive voice AI in six months](https://openai.com/index/continuous-voice-interaction-with-gpt-live/) 原话是它 "removes the turn detector from the audio path"：语音模型自己边听边说，开始处理输入不必等一个独立的判停器放行。能据此说的只有这一层。降噪、回声消除还在不在模型外面，文章没有提，不能扩成"所有 VAD 都合进了权重"；同一篇文章还写到，把对话切成一条条消息、根据部分转写和时序推断此刻谁在说话的是应用服务器，不是语音模型。停顿时要不要接话也仍然是一个决定，只是交给了模型，开发者用 `speech_eagerness`（`low` / `medium` / `high`）调它的积极程度。

全双工也不等于声音重叠。它有两个方向：**听的时候可以说**，比如附和、按约定插话；**说的时候仍能听**，比如用户插一句"数据必须留在欧洲"，后面的回答跟着改。这里面哪些 Voice Live 的 Semantic VAD 也做得到，哪些才是 GPT-Live 真正不同的地方，我在[系列 19](Voice-Live系列19：附和与原生全双工.md) 里拿一个"嗯"单独推了一遍。

## 三、GPT-Live-1 到 1.2：一条已经在用的双工路线

读 StreamingVLM 时我花了一整篇去看[开源社区的流式和双工方案](../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)。放到 GPT-Live 旁边，会更清楚它们各自走到了哪里。先看 GPT-Live 这几个月的变化（以 OpenAI 的 [API 更新说明](https://developers.openai.com/api/docs/changelog)为准）：

- **9 月 10 日，GPT-Live-1**：全双工架构，推理和工具委派给后台（系列 04）。
- **10 月中旬**：从文字描述生成自定义音色，加了一批多语种音色。
- **11 月 2 日**：通过 SIP 外呼，接电话号码。
- **11 月 19 日，GPT-Live-1.1**：改进多语种对话里的发音、口音一致性和转写；可以用大白话描述什么时候委派给后台；WebRTC 会话支持 standby，没人说话时暂停推理，有人开口再恢复。
- **12 月 18 日，GPT-Live-1.2**：麦克风音频和视频走同一条 WebRTC 连接，通话中可以开关摄像头；新增十个音色，其中两个是普通话；指令遵循、多语种和语音自然度也有改进，Azure 的模型说明特别提到，用户口头要求放慢语速、只说下一步时，它跟得更稳。

要分清的是：全双工从 GPT-Live-1 起就有，1.2 新增的是视频。[系统卡](https://deploymentsafety.openai.com/gpt-live-1-2)的说法是，它是这个家族里第一个原生支持全双工视频的模型。输入是视频，输出仍是语音，不要读成它能生成视频。

微软的[发布文](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/gpt-live-1-2-in-microsoft-foundry-smarter-more-steerable-real-time-voice/4583700)提到 1.1 在它发布前一周进了 Foundry，1.2 同日发布。

再看开源社区。两天前查 vLLM-Omni 时，双工能力分散在几个模型上，各自做了一块：

| | MiniCPM-o 4.5 | Qwen3-Omni | JoyAI-VL-Interaction | GPT-Live-1.1 / 1.2 |
|---|---|---|---|---|
| 双工形态 | 模型原生决定何时开口，持续的内部状态，一个长请求持续追加 | 每提交一轮就是一个新请求，靠相同前缀复用缓存 | 每轮模型在沉默、回应、转交之间选一个 | 生成输出时持续处理输入，每秒多次决策 |
| 视觉输入 | 支持只有画面的输入单元 | 有流式视频接口，但要客户端发起提问 | 持续推画面 | 1.2 起经 WebRTC 直接看视频 |
| 长会话 | 分页 KV 滑窗加原地 Re-RoPE，可额外留两段旧片段（默认关闭） | 可替换的历史策略，含摘要 | 近期帧、片段摘要、长期摘要三级记忆 | 后台摘要，超九成换语音引擎 |
| 推理与工具 | 模型自身 | 模型自身 | 转交给其他模型或服务 | 前台委派，后台推理和工具 |
| 获取方式 | 开源权重 + vLLM-Omni | 开源权重 + vLLM-Omni | 开源权重 + vLLM-Omni | 公开 API，Azure Foundry |

开源这边，每个零件都有人在做，而且能一路查到代码：MiniCPM-o 在 KV 管理上最接近 StreamingVLM，JoyAI 在记忆和主动回应上走得最远，vLLM-Omni 的路线图里已经写了十分钟以上连续对话的记忆压缩和压缩准确性评测。GPT-Live 则是把全双工、委派、会话管理和视频装进了同一个接口，作为一条在生产里已经能用的双工路线。代价是看不到里面：它的视觉窗口、采样频率、KV 怎么管、是不是用了类似 RCSM 的训练，都没有公开。

## 四、前台与后台：两部分系统

GPT-Live 还有一个和双工本身无关、但同样关键的架构选择：**感知和推理分给两个模型**。双工说的是听和说能否同时进行，前后台分工说的是推理放在哪里，两者可以分开选；把两个模型当成"双工"的定义，就把这两件事混在一起了。[GPT-Live-1.2 系统卡](https://deploymentsafety.openai.com/gpt-live-1-2)写的是：和之前的版本一样，每个语音模型都是一个两部分系统的前台，前台负责听和说，需要更多推理或工具的请求委派给独立的后台模型；**前台不能直接调用工具，能做的只有委派或结束通话**。

[委派说明](https://developers.openai.com/api/docs/guides/live-delegation)给了两种后台：Responses 委派由 OpenAI 运行后台模型，工具可以是函数、MCP、搜索，也可以是 `computer_call`、shell、apply_patch；客户端委派由应用自己跑任何模型、Agent 或服务。不管哪种，**权限、确认、业务记录和任务状态都在应用手里**。[入门说明](https://developers.openai.com/api/docs/guides/live)还特别写了：用户打断助手时，后台工作可以继续，由应用决定完成还是取消——ThinkStream 下篇里讨论的"用户一打断，原来的目标就失效了"，在这里是 harness 的职责，不在模型里。

两个容易漏的细节。一是**不配 `delegation` 或设为 `null`，默认就是客户端委派**（Azure 的[委派说明](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-live-delegation)原文），服务不会因为选了 GPT-Live 就悄悄配一个推理后台。二是 OpenAI 原生接口的 Responses 委派可以开 `include_input_audio`，除了转写，再把用户最近一次发言末尾最多 15 秒的原始音频交给后台，文档建议配 GPT-6.3 Astra 这类能吃音频的模型；Azure 的委派说明里目前没有这个参数。

Skydive 走的是另一条路。[Meet Skydive](https://openai.com/index/meet-skydive/) 写的是把整个桌面的实时视频持续送给模型，动作执行时它也在看；语音以音频 token 直接进模型；推理栈为实时音视频重新优化，连接模型和电脑的软件也重写了。

| | GPT-Live-1.2 | Skydive |
|---|---|---|
| 实时交互的模型 | GPT-Live-1.2 前台 | GPT-6.1 Terra |
| 复杂推理 | 委派给独立的后台模型 | Terra 在接收音视频的同时推理和行动 |
| 视频 | 前台持续看采样画面；后台每次委派最多八张 | 整个桌面的实时视频持续送入 |
| 输出 | 音频、文字、委派 | 桌面动作、文字、批注 |
| Computer use | 经后台的 `computer_call` | 产品的核心能力 |
| 开放程度 | 公开 API | ChatGPT 产品功能 |

这让我修正了一个默认的假设：**全双工的实时 Agent 不一定要让持续感知和复杂推理都在同一个模型里完成。** GPT-Live 公开提供的是快慢两个模型分工的方案，前台像[System 1](../../wiki/concepts/system-one-model.md)，负责持续感知、说话和时机，后台负责深一点的推理和工具；Skydive 是让同一个前沿模型持续看、持续想、持续动。两条路都把[模型和执行框架](../../wiki/concepts/model-harness-codesign.md)绑得更紧了。

## 五、直接看视频

![GPT-Live-1.2 的前台与后台：同一条 WebRTC 送音频和视频，前台连续地看和说、不能直接调用工具，委派时后台每次最多拿到八张采样画面，应用用三种追加事件往会话里补上下文|900](../../asset/voicelive-gpt-live-frontend-backend-2026-12-20.svg)

[WebRTC 说明](https://developers.openai.com/api/docs/guides/voice-webrtc?api=live#share-a-screen-or-canvas)里，视频是和麦克风音频走同一条连接的另一条轨：可以是摄像头，也可以用 `getDisplayMedia` 让用户选一个屏幕或窗口，或者用 `canvas.captureStream` 只送一块画布；换视频源时把新轨道挂到同一个发送器上，不用重新协商。同一页也提醒了它的边界：**GPT-Live 会对收到的画面采样和缩放，即使送高分辨率视频，也可能漏掉短暂的动作、看错小字**；小字和数字要请对方放大，要据以办事的数值回到应用数据里核对。系统卡的说法一致：它理解视频，靠的是持续收到的采样画面。

前台和后台看到的东西不一样，这是读文档时最容易漏的一点。委派说明写得很明确：**两种委派方式都收不到实时视频轨**。Responses 委派时，前台每次可以自动带上最多八张采样画面给后台，后面的委派不会重放；客户端委派不自动给画面，需要的图像和状态由应用提供。另外，**用户不说话时，前台也可以按指令里列出的画面事件触发委派**——这正是 ThinkStream 在模型内部用 `<silent>` 和推理记忆想做到的"沉默地看，到了该说的时候再说"，GPT-Live 把触发条件交给了指令。

和论文放在一起看：StreamingVLM 的视觉窗口是 16 秒，ThinkStream 是 20 个视频块，都是公开的设计；GPT-Live 前台的视觉窗口和采样频率都没有公开。计费上，带视频的活跃会话是每分钟 0.07 美元，纯音频 0.05 美元，待机 0.02 美元，后台模型和工具另算。

## 六、记忆与长会话

[会话管理说明](https://developers.openai.com/api/docs/guides/live-conversations#manage-longer-conversations)公开了一部分长会话机制：默认上下文 128K token，后台给较早的历史做摘要；用量超过九成时，**在同一个会话里启动一个替换的语音引擎**，带过去原始指令和最多 8,192 个 token 的历史；摘要带的是文字，**不保留视频帧**，之前给用户看过的东西，事实要由应用自己留着。

| | StreamingVLM | ThinkStream | GPT-Live |
|---|---|---|---|
| 近期视觉信息 | 最近 16 秒的视觉 KV | 最近 20 个视频块 | 持续的采样画面，窗口未公开 |
| 更早的信息 | 开头 512 和最近 512 个文字 token | 从第 1 步起的推理与响应 | 文本摘要 |
| 怎么压缩 | 按规则分模态淘汰 | 用推理文字替代旧画面 | 后台摘要，超九成换语音引擎 |
| 长期运行 | 缓存有界、位置有界 | 视觉有界，推理持续累积 | 会话延续，实际跑推理的引擎可以换 |

三者在思路上是一回事：**不让一个 KV cache 无限变长，把旧的、密集的感知换成少量文字**。区别在于谁来决定留什么——StreamingVLM 靠规则，ThinkStream 靠模型自己写的推理，GPT-Live 靠后台摘要。GPT-Live 公布的是会话级的管理方法，不能据此说它内部用了 RCSM 或 StreamingVLM 的淘汰算法。

运行中的会话还能从外面补上下文，三个事件各管一件事：`session.instructions.append` 追加行为指令，`session.thinking.append` 静默补给模型事实，`session.commentary.append` 提供要说给用户听的结果。它不是开放思维链，也不是让人直接改 KV，而是一个运行时的上下文注入接口——ThinkStream 下篇里讨论的"记忆会过期、要能修正"，在这里有了一个可以落手的地方。要注意的是，追加的确认时间描述的是这段上下文送达的位置，不是播出；模型也可能在用上这条更新之前就开口。

## 七、同一个模型名，不同的接口

[GPT-6.1 Terra 的 API 模型页](https://developers.openai.com/api/docs/models/gpt-6.1-terra)里，文本进出、图片只进，**音频和视频都标为不支持**；而 Skydive 里，同一个名字的模型持续接收桌面视频和原生音频。这说明谈"模型能力"时至少要分几层：模型的结构和权重，模型接口开放了哪些模态，推理运行时怎样调度输入和状态，harness 怎样执行和接管，最后才是产品。最下面一层不变，上面几层的变化也足以带来完全不同的体验——读 StreamingVLM 时我得出的结论是[连续解说一半在权重里，一半在运行规则里](../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)，GPT-Live 和 Skydive 把这件事放大到了产品层面。

GPT-Live 这个名字本身也是这样一个分层的例子。Azure 的[概念页](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/gpt-live)第一句说它是 "a full-duplex voice API"，同一页往下又列出 `gpt-live-1`、`gpt-live-1.1`、`gpt-live-1.2` 三个模型，系统卡则把它们叫作前台模型。三种说法指的是三层：GPT-Live 是一个模型家族；`gpt-live-1.2` 是其中一个训练出来的模型，负责听、说和交互时机；GPT-Live API 是围绕它的服务接口，管连接、会话、事件、委派路由和计费。这和平时用 Responses API 调 GPT-6.3 Astra 是同一种关系，只是 API 和模型家族共用了一个名字。一次 `session.start` 里同时出现三样东西：调用的是 GPT-Live API，前台跑 `gpt-live-1.2`，委派的后台可以是 `gpt-6.3-astra`。

## 八、Azure 上走到哪一步

这一节按 12 月 22 日的文档更新。初稿写的"Voice Live 模型列表里还没有 GPT-Live"，第二天就过时了。

- **Azure Speech Voice Live**：12 月 21 日起，[Use GPT-Live with the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-gpt-live) 进入公开预览，有两种接法。
  - **平台托管**：免部署，前台只有 `gpt-live-1`（全球处理）和 `gpt-live-1-datazone`（数据区内处理），委派后台只能选 `gpt-6.1-sol` 或 `gpt-6-luna`；托管模式还限制了几项设置：委派工具只能是 `function`、不能用 `web_search`、不能用自定义音色。1.1、1.2 和 Astra 都不在托管列表里。
  - **自带部署**：URL 加 `profile=byom-azure-openai-live`，`session.model` 填同一资源里自己的 GPT-Live 部署名，`delegation.responses.model` 填同资源的 Responses 部署名，托管限制不再适用。
  - **协议换了**：路径是 `/voice-live/live/sessions?api-version=v1`，不是原来的 `/voice-live/realtime`；会话建立后，Voice Live 把 GPT-Live 原生事件原样透传（`session.start`、`session.input_audio.append`、`session.output_audio.delta`）。基于 Realtime 协议写的客户端，只换模型名是接不上的；反过来，已经按 GPT-Live 协议写好的应用，换端点和模型名就能接 Voice Live。
  - **只有 WebSocket，且要从服务端连**：凭据放在查询串里会被 401 拒绝，浏览器不能直连。文档没写 WebRTC，也就没有视频；数字人也没有提。
  - **12 月 22 日的建连实测**：我在 swedencentral 的一个 Foundry 资源上部署了 `gpt-live-1.2`（GlobalStandard，容量 1），每种接法发几秒静音后关闭，计费 2 到 3 秒。自带部署下，1.2 配同资源的 `gpt-6-sol`，以及不配后台，都能拿到 `session.started`，回显的委派和发送的一致，不配时回显的正是 `client`；托管路径用 `gpt-live-1` 配 `gpt-6.1-sol` 也能建连，填 `gpt-live-1.2` 则被拒，报 "Model 'gpt-live-1.2' is not a GPT Live model available in this region"，和托管列表一致。这个资源关闭了 key 认证，用 Entra token（scope 为 `https://ai.azure.com/.default`）可以连。另外两点：这条路径要求 Foundry（AIServices）资源，老的 Azure OpenAI 类型资源只有 `openai.azure.com` 域名，Voice Live 的地址解析不到；在一个 Azure OpenAI 资源上直连 `/openai/v1/live/sessions`，1.2 配 GPT-6.3 Astra 也能建连。这些都只验证到建连，委派还没有真正跑过一次任务。
- **Azure OpenAI GPT-Live**：微软发布文写明 1.2 通过 WebRTC 接收音频、文字和实时视频；但 Azure 自己的 [WebRTC 接入文档](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-live-webrtc)和[模型概念页](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/gpt-live)截至 12 月 22 日仍只写音频，概念页的输出一栏写的是 "Voice only"；发布文里的部署区域列表也还是待补的占位。
- **Foundry Agent Service 的 GPT-Live 预览集成**：[配置说明](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/gpt-live-integration#map-real-time-settings-to-gpt-live)要求 `model_type` 为 `self_deployed`，不支持服务托管模型；`turn_detection`、降噪、回声消除不可配，理由是 GPT-Live 自己决定何时回应；`interim_response` 不支持，因为委派期间 GPT-Live 可以接着说；`avatar` 不支持。这些限制只针对这一种接法。

所以在 Azure 上，GPT-Live 已经进了 Voice Live，但进的是一条和原来并列的新协议；数字人那条线和 GPT-Live 视频那条线目前还是分开的；[系列 04](Voice-Live系列04：GPT-Live-1对数字人方案的影响.md) 里提过的结构性难点——数字人靠 TTS 的 viseme 驱动，而 GPT-Live 输出自己的音频流——也还在。

## 九、回头改系列十的判断

12 月 18 日之后，通过公开 API 已经能做到：持续送入屏幕或窗口视频，原生音频交互，持续理解画面变化，用户不说话时按画面事件触发后台任务，后台推理和 computer use 工具调用，运行时静默补充事实，长会话自动压缩，用户打断和后台任务分开管理。

还没有以同等方式开放的，是 Skydive 那一种：**让一个前沿的 computer use 推理模型直接、持续地接收音视频流，在推理过程中更新动作，并以很低的延迟执行。** GPT-Live 的后台只拿到采样的几帧，持续的那一路视频只在前台。

把这几天读的串起来，是一条技术栈往上长的线：StreamingVLM 解释了持续推理的计算机制，ThinkStream 解释了持续思考、记忆和主动响应，GPT-Live-1.2 展示了商用全双工模型怎样把这些能力开放出来、又把推理拆到后台，Skydive 则是闭环行动。接下来我想用 GPT-Live-1.2 去试的几件事——按画面触发的"第二张黄牌提醒"、它自己的记忆和应用维护的结构化记忆能替代多少、和 Voice Live 数字人怎样组合、自己的语音项目怎样接——都放进后续实践，做了再回填到这里。

## 十、待验

- Azure 部署上的 WebRTC 视频协商是否和 OpenAI 示例一致（12 月 22 日已确认 swedencentral 能部署 1.2，GlobalStandard 容量 1 即可建连）。
- 中文场景的全双工表现：系列 04 里提过，GPT-Live 的轮次优势是英文基准上测出来的，中文的判停和打断要实测对比。
- 前台的视觉窗口和采样频率：一闪而过的变化、小字号数值能看准多少。
- 委派带画面的延迟和 token 成本，和客户端委派只给结构化状态相比差多少。
- 同一页面里同时有 Voice Live 数字人下行和 GPT-Live 视频上行时，两路 WebRTC 能否共存。
- Voice Live 的 GPT-Live 路径：建连已验证（见第八节）；委派实际跑一次任务的延迟与结果回传，这条路径上能否挂数字人，仍待验。
- 中文的"嗯"：同一段"我认为有三个原因"，分别试连续讲、换气后接着讲、说完整句后长停顿；再交换说话人，试"嗯""嗯，等一下""慢一点，继续说"。记录谁先说、谁继续、有没有误停或抢答、纠正有没有被吸收、有没有误推进到下一题。传统 Voice Live 可以数 `response.created`，GPT-Live 的转写片段不能直接当成完整话轮。做法见[系列 19](Voice-Live系列19：附和与原生全双工.md)。
