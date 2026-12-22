---
title: 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）
created: 2026-12-19
tags:
  - paper
  - streaming-vlm
  - video-understanding
  - kv-cache
  - rope
  - vllm
  - vllm-omni
  - streaming-inference
description: 流式视频要分成四个层次看——持续输入、增量推理、主动感知、长期运行与记忆，支持第一层不等于具备后三层。把四个层次落到服务与会话、多模态编码、推理引擎、KV cache、响应与记忆五层系统上，真正的难点集中在长期请求的状态管理、按模态淘汰 KV、淘汰后位置编码的正确性三处。vLLM 核心已能在一个请求里持续追加多模态输入，但活跃会话里淘汰 KV 和位置修正还在 PR 阶段；vLLM-Omni 按模型架构和交互方式各写插件，同样叫 Realtime 或 Duplex，Qwen3-Omni 每轮是新请求，MiniCPM-o 4.5 是一个长请求加 KV 滑窗和原地 Re-RoPE，JoyAI 每轮新请求加三层视觉记忆。一般用户用 vLLM-Omni 选对模型就够做验证，有明确瓶颈再考虑移植 StreamingVLM。
status: 已读全文
---

# 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）

> 本系列共四篇，按我读 [StreamingVLM](https://arxiv.org/html/2510.09608v2) 时依次冒出来的疑问展开。[总览](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)讲论文本身和总的结论；[上篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)讲问题一，这个训练推理一体框架和 vLLM、SGLang 是什么关系；中篇（本篇）讲问题二、三，流式视频的四个层次各落在哪些模块，vLLM 和 vLLM-Omni 还差什么；[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)讲问题四至六，表 3 的分数从哪来、微调凭什么能优化、微调后的模型怎样在 vLLM 和 SGLang 里同等生效。

上篇的结论是 StreamingVLM 不替代推理引擎，而是要成为引擎里的一种推理模式。查引擎现状时，有一条线索让我停下来：**vLLM 本身已经具备 streaming input 的基础能力，vLLM-Omni 也有面向 Qwen3-Omni 的 streaming video input API。** 如果这些都已经有了，那和 StreamingVLM 相比，最新的 vLLM、vLLM-Omni 还差哪些？社区在推进哪些？作为一般用户，是不是用 vLLM-Omni 就够了？

以下状态截至 2026-12-19，按 vLLM 与 vLLM-Omni 当时的正式版源码和社区 PR 查阅，没有实际部署运行。

## 一、先把流式视频分成四个层次

现在说 Streaming Video Understanding，常常把四个不同的问题混在一起：

| 层次 | 核心问题 | 举例 |
|---|---|---|
| **持续输入**（Streaming Input） | 能不能持续接收新的输入？ | 摄像头每秒传入两张图片 |
| **增量推理**（Streaming Inference） | 能不能复用之前的计算？ | 新增一帧时不重新处理全部历史画面 |
| **主动感知**（Proactive Perception） | 模型能不能自己决定何时响应？ | 发现咖啡已经煮好，主动提醒用户 |
| **长期运行与记忆**（Long-running Memory） | 能否长时间运行，同时留住有用的历史？ | 连续观察几个小时，仍然理解前后事件 |

这是我读这篇论文时觉得最有用的一个划分，后面所有判断都按它来。**一个产品支持持续输入，并不意味着它自动具有后面三种能力。** StreamingVLM 最有价值的地方，在于它同时研究了增量推理、有限缓存，以及模型怎样适应这种推理方式；vLLM-Omni 则在从几个不同方向分别解决这些问题。

## 二、几种现成方案各做到哪一层

| 能力 | vLLM 核心 | Omni + Qwen3-Omni 视频接口 | Omni + MiniCPM-o 4.5 | Omni + JoyAI-VL | StreamingVLM 原论文 |
|---|---|---|---|---|---|
| 持续追加输入 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 持续接收摄像头画面 | 需应用层适配 | ✅ | ✅ | ✅ | ✅ |
| 实时视觉问答 | 需自建服务 | ✅ | ✅ | ✅ | 有 VQA 能力 |
| 不需要每次重新提问 | 取决于实现 | 需客户端触发 | ✅ | ✅ | ✅ |
| 自主判断说话或沉默 | 取决于模型 | 该接口由提问触发 | ✅ | ✅ | ✅ |
| 复用历史 KV | ✅ | 前缀缓存预热 | ✅ | 前缀缓存等机制 | ✅ |
| 活跃会话中淘汰旧 KV | 通用方案在推进 | 主要管理输入帧窗口 | ✅ | 主要管理上下文和摘要 | ✅ |
| 淘汰后调整 RoPE | 通用方案在推进 | 未见论文式实现 | ✅ | 未见论文式实现 | ✅ |
| 视觉和文字区别保留 | 取决于模型 | 有限支持 | ✅ | ✅ | ✅ |
| 多层历史摘要 | 需额外实现 | 该接口未提供 | 非主要机制 | ✅ | 无专门机制 |
| 实时语音对话 | 取决于模型 | 支持语音输出 | ✅ | 有语音组件 | 以文字解说为主 |
| 专门的流式训练 | 取决于模型 | 取决于模型 | 原生双工能力 | 专门训练 | 专门训练 |

两个方向最值得看：**从 KV cache 和注意力的底层机制看，MiniCPM-o 4.5 最接近 StreamingVLM；从主动观察、长期记忆和实际应用看，JoyAI-VL-Interaction 最值得研究。**

## 三、vLLM 本身走到了哪一步

### 已经能持续输入

传统的推理服务是"提交完整 prompt → prefill → decode → 返回结果 → 结束请求"。vLLM 在 2026 年 1 月的 [Streaming Requests & Realtime API in vLLM](https://vllm.ai/blog/2026-01-31-streaming-realtime) 里介绍了 Streaming Input：一个请求长期存在，运行中不断接收新的输入块，每块都复用之前的 KV，最后关闭请求时才释放资源。引擎里的 `StreamingInput` 数据结构配合异步生成器，就能把输入一块一块送进同一个请求。这为长期存在的多模态会话提供了基础设施。

### 还差的是：请求活几个小时之后怎么办

假设每秒两帧、每帧 200 个视觉 token（只为说明趋势，实际取决于模型、分辨率和视觉压缩），1 分钟就是 24,000 个视觉 token，1 小时 144 万，24 小时 3,456 万。模型支持 128K 上下文也很快碰顶。vLLM 已经能在新输入超出 `max_model_len` 时拒绝这一轮、让会话继续活着，但主动释放历史上下文还要另外解决。RFC 里说得很直白：**Sessions exist; memory management for sessions does not.**

### 社区在推进的工作

| PR | 要解决的问题 | 2026-12-19 状态 |
|---|---|---|
| [AsyncLLM.truncate_session](https://github.com/vllm-project/vllm/pull/43372) | 按会话截断 KV cache | 未合入 |
| [Experimental session KV eviction with attention sinks](https://github.com/vllm-project/vllm/pull/43374) | 保留开头的 sink token，淘汰中间一段 KV | 未合入，当天仍在更新 |
| [RTSP live-stream captioning via DeepStream](https://github.com/vllm-project/vllm/pull/50570) | 直接接收 RTSP/RTMP 实时视频，用 DeepStream 解码 | 未合入 |
| [Block-range eviction for live requests](https://github.com/vllm-project/vllm/pull/53871) | 请求运行期间回收指定区间的 KV block | 未合入 |
| [Bounded-memory streaming sessions](https://github.com/vllm-project/vllm/pull/53876) | 有界缓存、淘汰、位置管理与上下文整合 | 草稿 |
| [Streaming session API for infinite video](https://github.com/vllm-project/vllm/pull/53879) | 端到端的持续视频会话 API | 未合入 |

保留 sink、淘汰中间那一个 PR 很有意思，它和 StreamingVLM 的思路已经非常接近。PR 作者自己指出：淘汰区间之后，后面的 token 位置左移，但缓存里的 K 还带着旧的 RoPE 旋转，在每一个 RoPE 模型上都会算错，所以引擎只提供机制和扩展接口，位置修正要由适配的模型执行器完成。也就是说，**vLLM 核心社区正在把 StreamingVLM 这类模型需要的能力，一点点抽象成通用的引擎功能**，而最难的那一步——位置修正——还在模型侧。

## 四、vLLM-Omni + Qwen3-Omni 已经能做什么

[Streaming Video Input API](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/serving/video_stream_api.md) 通过 WebSocket `/v1/video/chat/stream` 持续接收视频帧和音频：先发 `session.config` 建会话，然后不断推 `video.frame` 和 `audio.chunk`，想问的时候发 `video.query`，服务端流式回 `response.text.delta`，问完继续推帧。持续观察桌面，然后问"我刚才打开了什么应用""这个设备屏幕上显示了什么错误"，这类场景它已经很适合做验证。

### 增量 prefill：提问前就把画面算好

2026 年 10 月合入的 [Support incremental prefill for realtime video streaming](https://github.com/vllm-project/vllm-omni/pull/5894) 让服务端在用户提问之前，就把收到的画面预处理进前缀缓存，提问时直接复用预热好的视觉前缀。PR 给的实测（Qwen3-Omni-30B-A3B，两张 H20，每会话 8 张 640×480 合成图片，6 轮问答，纯文字输出）：

| 并发会话 | 未开启时首 token 延迟 P50 | 开启后 | 降幅 |
|---|---:|---:|---:|
| 1 | 162.0 ms | 34.7 ms | 78.6% |
| 4 | 158.7 ms | 34.0 ms | 78.6% |
| 8 | 158.1 ms | 32.7 ms | 79.3% |

提问后的等待时间确实大幅缩短。但 1 路和 4 路时，因为每张新帧都在提问前预热，开启后实际计算的 token 反而更多；到 8 路时缓存命中率升到 0.75，计算量才少于未开启。所以它证明的是交互延迟能优化，长时间运行的总计算成本和最大实时并发路数要另外测。

### 和 StreamingVLM 比还差三处

**一是仍然要客户端发起查询。** Qwen3-Omni 对应的处理器里，[`should_trigger_turn` 直接返回 False](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/vllm_omni/entrypoints/openai/serving_video_stream.py#L50-L55)，即便不断推帧，模型也不会自己开始一轮解说，必须发 `video.query`。可以由应用定时提问或检测到画面变化再提问，但这和模型通过训练学会在连续观察中自主决定何时开口，是两回事。

**二是它管理的是一个有限的帧缓冲区，不是 KV。**

| 参数 | 默认值 | 作用 |
|---|---:|---|
| `max_frames` | 50 | 最多保留的缓冲帧数，可配置到 256 |
| `num_frames` | 4 | 普通路径每次查询采样的帧数 |
| `enable_frame_filter` | true | 过滤高度相似的画面 |
| `frame_filter_threshold` | 0.95 | 相似帧过滤阈值 |

增量 prefill 模式下，缓冲区满了会一次性丢掉最旧的一半再继续追加。按 2 FPS、没有画面被过滤算，50 帧最多约 25 秒视频，淘汰一次后只剩约 12.5 秒。它的目标是让用户对最近的画面做交互式问答；StreamingVLM 则是在 Transformer 推理过程里直接控制视觉 KV、文字 KV、sink 和连续位置。

**三是输出语音时走的是另一条路。** 增量 prefill 要求第一阶段开启前缀缓存，并且输出模式是纯文字 `["text"]`；而这个接口的默认输出是文字加语音，一旦要求语音输出，就回到每次查询重建 prompt 的普通路径。做实时视频分析，先用纯文字输出测，再按需加语音。Qwen3-Omni 另有一套 `/v1/realtime?duplex=1` 实时会话接口，有自己的历史管理策略，两个接口不能混为一谈。

## 五、机制上最接近 StreamingVLM 的是 MiniCPM-o 4.5

MiniCPM-o 4.5 通过 `/v1/realtime?duplex=1` 持续接收视觉和音频，模型原生双工，可以一边接收一边决定继续看还是开口；10 月合入的 [video-only units](https://github.com/vllm-project/vllm-omni/pull/8971) 让它在用户不说话、只有画面时也能决定是否回应。

9 月合入的 [Zero-copy block-aligned KV sliding window with in-place Re-RoPE](https://github.com/vllm-project/vllm-omni/pull/7821) 做的正是上篇说的那几件事：在分页 KV cache 里管理滑动窗口，保留开头的上下文，删掉旧的 KV block，调整 block table 避免不必要的显存搬运，再对留下的 Key 原地调整 RoPE。它用的是 MiniCPM 的模型结构和位置编码，和 Qwen2.5-VL 的三维 RoPE 不同，但解的是同一类问题，说明论文的关键思想已经能和 vLLM 的分页缓存架构结合。

正式版有三种[窗口策略](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/serving/realtime_duplex_api.md#L648-L659)：

| 模式 | 行为 |
|---|---|
| `off` | 保留完整历史，受模型容量限制 |
| `basic`（默认） | 超过 8,000 token 后淘汰旧内容，缩到 6,000，保留固定前缀 |
| `context` | 保留最近 24 个多模态单元，加最多 500 个更早的模型输出文字 token |

`context` 模式和 StreamingVLM 的设计已经很像：旧画面优先离开直接上下文，尽量留一些更早的文字。

更进一步，12 月 17 日合入的 [Retain up to two earlier media spans](https://github.com/vllm-project/vllm-omni/pull/11868) 想解决 StreamingVLM 同样存在的问题：第 1 分钟有人拿走了红杯子，第 10 分钟用户问是谁拿的，普通滑窗里那段画面早没了，如果模型当时也没说出来，只留文字也没用。新的 `basic_dual_span` 按画面变化程度和音频能量打分，在合计 800 token 的预算里额外留住最多两段更早的多模态内容。PR 作者在 MemInStream 的单并发回放里，正确回答数从 18/72 升到 26/72（25.0% → 36.1%）。样本有限，也没验证主动对话的效果，功能默认关闭，只能在 basic 模式下开启。**这个方向已经超出单纯的滑动窗口，进到"在有限资源下选择什么值得记住"这个问题上了。**

## 六、另一个值得看的模型：JoyAI-VL-Interaction

如果从企业应用角度出发，我会优先试这个模型。它来自京东，基于 Qwen3-VL 架构、为流式互动重新训练的 8B 模型（[模型](https://huggingface.co/jdopensource/JoyAI-VL-Interaction-Preview)、[vLLM-Omni 部署说明](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/recipes/JD/JoyAI-VL-Interaction.md)），目标是让模型在观察视频的过程中持续执行用户交代过的任务。比如只说一次"帮我盯着这台咖啡机，煮好了通知我"，之后客户端持续推画面，模型每一轮在三种决策里选一个：**Silence**（沉默）、**Response**（主动回应）、**Delegate**（把复杂问题转给其他模型或服务）。咖啡还在流就一直 Silence，咖啡机停了才 Response。这已经很接近一个持续观察环境的视觉 Agent。

它还有[三层视觉记忆](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/serving/realtime_duplex_api.md#L341-L405)：近期原始帧 → 连续帧生成的片段摘要（每段最多 100 帧）→ 每 5 个片段摘要再汇总成长期摘要块，最多留最近 15 块；上下文或媒体预算不够时提前做摘要。摘要会丢信息，质量要按实际任务验证，但这是原版 StreamingVLM 没有专门设计的、更明确的长期记忆机制。

工程成熟度上，社区加了[十二分钟、720 帧、1 FPS 的会话生命周期测试](https://github.com/vllm-project/vllm-omni/pull/10386)，覆盖中途取消、断线重连、会话恢复和资源回收；12 月 14 日合入了[连续会话下的 OVO-Bench 和 Video-MME 评测](https://github.com/vllm-project/vllm-omni/pull/10397)。其中一组用 16 个 Video-MME 问题、10～14 分钟视频、最高 8 路并发：vLLM-Omni + JoyAI 答对 7 题，官方 JoyAI 控制器 + 普通 vLLM 也答对 7 题；关掉摘要、保留完整视觉历史能答对 8 题，但用时从约 28 分钟涨到 55 分钟。另一组 9 题的配对测试，vLLM-Omni 答对 5 题、官方实现 6 题，PR 作者明确说这只证明回放和资源回收对齐，不证明准确率等价。

这组小规模测试提醒我一件事：**服务能稳定跑完视频推理，和模型能正确理解所有视频事件，是两个要分别验证的目标。**

## 七、社区在往哪个方向走

| 技术方向 | 目标 | 已有进展 |
|---|---|---|
| 持续输入 | 让模型持续接收环境输入 | vLLM 核心已支持 |
| 增量 prefill | 把视觉处理提前到提问之前 | Qwen3-Omni 已支持 |
| 有界 KV cache | 长期运行时限制 GPU 缓存开销 | MiniCPM-o 已实现，vLLM 通用机制在推进 |
| 主动交互 | 模型自己判断何时回应 | MiniCPM-o、JoyAI 已支持 |
| 长期记忆 | 选择性保留和总结历史事件 | JoyAI 有三级摘要，MiniCPM-o 在推进重要片段保留 |

我的判断是这几条线会逐渐汇合：通用推理引擎负责高效执行、调度和缓存管理，专门训练过的多模态模型负责持续感知和自主响应，记忆机制负责历史信息的选择、压缩和检索。

## 八、四个层次落到服务器、编码、推理和 KV 上，到底要改什么

到这里我有了第三个问题。前面四个层次讲的是实时视频 AI **该有哪些能力**；我原来的理解是按服务器层面、推理框架层面、编码阶段、推理阶段、KV cache 管理这几处去分——这和四个层次是一回事吗？能不能一一对上，让我看清楚到底要改什么？

答案是方向对，但这是两个维度：一个是能力，一个是系统模块。把两个维度交叉起来，才看得清把普通 VLM 改成流式 VLM 要动哪些地方。

![五层系统架构：服务与会话、多模态编码、推理引擎、KV cache、响应与记忆，每层标出主要负责的能力；右侧是横跨各层的模型架构与训练|900](../asset/streamingvlm-five-layer-architecture-2026-12-19.svg)

下面这张表是这一节的核心（● 主要涉及，○ 需要配合，— 通常不需要专门修改）。它表达的是功能责任，承担重要责任不等于每次实现都要改它的源码，比如现成的视觉编码器完全可以直接复用。

| 系统模块                   | ① 持续输入 | ② 增量推理 | ③ 主动感知 | ④ 长期运行与记忆 |
| ---------------------- | :----: | :----: | :----: | :-------: |
| API Server / WebSocket |   ●    |   ○    |   ○    |     ○     |
| 会话管理                   |   ●    |   ●    |   ●    |     ●     |
| 视频解码和抽帧                |   ●    |   ○    |   ○    |     ○     |
| 多模态 Processor          |   ●    |   ●    |   ○    |     ○     |
| 视觉编码器                  |   ○    |   ●    |   ○    |     ○     |
| Projector / Merger     |   ○    |   ○    |   —    |     —     |
| 调度器                    |   ●    |   ●    |   ○    |     ●     |
| LLM Prefill            |   ○    |   ●    |   ○    |     ●     |
| LLM Decode             |   —    |   ○    |   ●    |     ○     |
| KV Cache Manager       |   ○    |   ●    |   ○    |     ●     |
| Attention / RoPE       |   —    |   ○    |   —    |     ●     |
| 模型训练 / SFT             |   —    |   ○    |   ●    |     ○     |
| 外部记忆 / 摘要 / 检索         |   —    |   —    |   ○    |     ●     |

### ① 持续输入：服务器层和引擎层是两回事

服务器层要做的是 WebSocket 这类持续通信、会话 ID 和生命周期、多模态输入缓冲、帧与音频的时间戳、输入比处理快时的排队丢帧和限流、中断取消和断线重连。只想做一个持续推画面、随时提问的应用，这一层就能承担很多。

引擎层的持续输入是另一件事：一个已经进了引擎的请求，后续还能继续追加输入。vLLM 的 `StreamingInput` 走的就是这条路，同一个内部请求 ID、标记为可续接。

| | 服务器层持续输入 | 引擎层持续输入 |
|---|---|---|
| 持续存在的对象 | 客户端连接和会话 | 引擎内部的推理请求 |
| 保存的状态 | 视频帧、音频、消息历史 | 已计算的 token、KV、请求状态 |
| 收到新画面 | 放进缓冲区 | 可以直接追加到现有推理序列 |
| 是否必须重建 prompt | 取决于实现 | 可以直接追加符合格式的输入 |
| 是否自动实现无限上下文 | 否 | 否 |
| 典型实现 | Qwen3-Omni 视频 WebSocket | vLLM 的 StreamingInput |

**一个系统可以有长期存在的 WebSocket 会话，内部却每一轮都新建推理请求。** 这是理解 vLLM-Omni 各模型差异的关键。顺带一提，调 OpenAI API 时设的 `stream=True` 控制的是结果怎样逐步返回，也就是流式输出，它不会让客户端往同一个请求里持续追加视频。

### ② 增量推理：编码、prefill、decode 各有一份

VLM 里有三个容易混在一起的计算：视觉编码、LLM prefill（建立上下文 KV）、LLM decode（逐个生成 token）。三处都能做增量。

**视觉编码。** 保留最近 16 帧、第 17 帧进来时，传统滑窗会把第 2～17 帧整个重新编码一遍，其中 15 帧是重复的。如果模型能按单帧或独立的视频块编码，就只编码第 17 帧、淘汰第 1 帧的特征。能不能这样做，看模型怎么编码视频：

| 视觉编码器类型 | 增量处理难度 |
|---|---|
| 每张图片独立编码 | 比较容易 |
| 每两帧或几帧组成一个时间块 | 按完整时间块追加 |
| 对一段视频做联合时空建模 | 要考虑跨帧依赖 |
| 新画面会改变已有画面的特征 | 可能要重新设计编码或部分重算 |

Qwen2.5-VL 的视频处理涉及时间维度分块、视觉网格和三维位置编码，所以把 16 帧作为一个 video 输入，和连续发 16 个独立 image，结果未必相同。**StreamingVLM 主要强调的是解码器历史 KV 的复用，并没有要求视觉编码器也变成流式 Transformer。**

**Prefill。** 每帧 200 个视觉 token，16 帧就是 3,200 个。第 17 帧来时，重建整个窗口又没有缓存命中，要 prefill 3,200 个；复用已有 KV、只处理新增一帧，只要 200 个。新 token 算注意力时仍要读留下的历史 KV，省掉的是对历史输入重复做完整前向。这部分涉及调度器、Model Runner、prefill 执行路径、KV Cache Manager 和多模态位置状态，是 vLLM 核心能发挥作用的地方。

**Decode。** 普通 VLM 是"提问 → 生成完整回答 → 结束本轮"；持续感知是"收到第 1 秒 → 生成几个 token 或沉默 → 收到第 2 秒 → 继续……"。推理系统要回答：每轮最多生成多少 token，什么时候结束这一轮，新画面来了要不要打断之前的输出，能不能一边生成一边收新画面，输出的文字是否进入下一轮上下文。这涉及控制 token、采样、调度和会话管理，vLLM 的 StreamingInput 只提供其中一部分机制，交互规则要由具体模型和服务定义。

### ③ 主动感知：不只是改推理引擎

"盯着咖啡机，煮好了告诉我"，然后不再提问——实现它有三种办法：

- **A. 应用程序主动调用**：每秒拿到画面，应用自己问"咖啡好了吗"，普通 VLM 推理，应用判断要不要通知。普通 vLLM 加现有 VLM 就能做，不改引擎、不改注意力，也不一定要微调，改的是应用层。
- **B. 模型做主动响应判断**：客户端定期提交画面，模型按持续性指令选 Silence / Response / Delegate，例如 JoyAI。需要专门训练过的模型、持续任务指令管理、决策结果解析、会话和记忆管理，仍然可以每次一个新请求。
- **C. 模型原生的连续双工推理**：例如 MiniCPM-o 4.5，在连续输入和模型状态里原生地听、看、说。要同时考虑训练时的多模态交互格式、模型内部持续存在的状态、请求续接、输入输出并行、打断与恢复、KV 的长期管理，架构改动最深。

StreamingVLM 训练时把画面和文字按秒交替、没解说的秒放 `...` 占位，让模型学会什么时候说、什么时候不说，它具备连续解说的训练机制。但像咖啡机这种开放式持续任务、复杂的主动提醒和工具调用，还要进一步的训练或应用逻辑，原论文的体育解说实验没有覆盖。

### ④ 长期运行与记忆：KV cache 管理到底要改什么

先把系统里可能同时存在的四种缓存和记忆分开，它们各解决各的问题：

| 缓存或记忆 | 保存内容 | 通常在哪 | 主要作用 |
|---|---|---|---|
| 帧缓冲 | 原始视频帧、压缩图片 | CPU / 系统内存 | 允许回看近期画面 |
| 编码缓存 | 视觉编码后的特征 | CPU / GPU | 减少重复视觉编码 |
| 解码器 KV cache | 每层 Transformer 的 Key、Value | 主要在 GPU | 减少历史上下文的重复计算 |
| 语义记忆 | 事件、文字摘要、结构化信息 | 内存 / 数据库 / 向量库 | 提供更长期的事件记忆 |

vLLM 的 PagedAttention 解决的是 GPU 上 KV 怎样高效分配：逻辑 block 映射到不必连续的物理 block，分配、释放、复用和多请求调度都更高效。但**物理显存怎么管理，和模型该忘掉哪些历史，是两个不同的决策。** StreamingVLM 规定的是后者：引擎要知道每段 KV 对应什么模态、什么时间、什么输入区间，按"开头 512 文字 + 最近 512 文字 + 最近 16 秒画面"去留，还要处理要保留和要删除的数据落在同一个物理 block 里的情况。

只改 KV Cache Manager 还不够，因为还有位置编码：T1 原来在位置 3，淘汰 V1、V2 后变成位置 1，而已经应用过 RoPE 的 Key 里旋转的是位置 3。所以释放旧 KV 的显存之外，还要让留下的 Key 和新的逻辑位置对上，涉及 KV Cache Manager、block table、调度器、GPU Model Runner、注意力执行路径和 RoPE / M-RoPE 计算。目前有四条路线：

| 方案 | 做法 | 代表实现 |
|---|---|---|
| 缓存未旋转的 Key | 读出历史后按新位置旋转 | MIT StreamingVLM 的 shrink 模式 |
| 对已有 Key 重新旋转 | KV 淘汰后原地调整留下的 Key | vLLM-Omni 的 MiniCPM-o 4.5 |
| 保留旧位置编号 | 允许中间有空缺，快到位置上限时重建上下文 | vLLM 的 bounded-memory RFC |
| 重新计算窗口 | 删掉历史输入后重新 prefill | 常规滑动窗口 |

要在 vLLM 里完整实现 StreamingVLM，最值得投入研究的就是这一块。

## 九、vLLM 核心的持续输入，包括多模态内容吗

包括。这一点可以从源码三层验证：

- **数据结构**：`StreamingInput` 接收的是 `PromptType` 或 `EngineInput`，多模态数据类型里有 image、video、audio 和 vision chunk，输入协议本身就能带多模态内容。
- **调度器**：[`_update_request_as_session()`](https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/v1/core/sched/scheduler.py#L1964-L2022) 里，追加更新带有多模态特征时，先取当前会话已有的 token 长度，把新多模态特征的位置偏移加上这个长度，再追加到已有请求的特征列表里。已有"系统提示 0～99、第一张图 100～299、文字回复 300～320"，追加第二张图就落在 321～520。
- **GPU Model Runner** 也会按更新后的序列重新登记多模态特征和请求状态，沿用已有的计算进度和 KV block。

但这里仍有几项差距：

| 问题 | vLLM 核心的 StreamingInput |
|---|---|
| 能否追加文字输入 | 支持 |
| 能否追加多模态特征 | 支持 |
| 能否保留已有推理状态 | 支持符合条件的可续接请求 |
| 能否直接传任意 prompt_embeds | 流式路径有限制 |
| 新画面能否立刻改变正在进行的 decode | 通用路径先排队，等当前轮结束 |
| 超过上下文长度能否自动淘汰历史 | 这条通用路径没有自动做 |
| 有没有通用的实时摄像头 WebSocket 服务 | 相关视觉端点还在推进 |
| 任意 VLM 是否都验证过连续追加视觉输入 | 没有到这个程度 |
| 能否自动获得模型原生的主动感知 | 取决于模型和适配逻辑 |

尤其要注意追加机制仍有**轮次边界**：新输入到达后排队，当前轮结束再续接。"连续接收输入"和"模型在生成某个 token 时立刻融合新画面"，是两种程度的能力。官方已有音频实时转写的完整实现，通用多模态的调度器和 Runner 也有测试，但我没找到正式版里覆盖任意视觉模型持续摄像头输入的端到端验证；[通用实时视频输入](https://github.com/vllm-project/vllm/pull/39642)和前面那个持续视频会话 API 都还没合入。

## 十、vLLM-Omni 是不是每个模型都要单独适配

是，但更准确地说，它**按模型架构、模型之间的数据传递方式和交互机制**来适配，不需要为同一模型的 3B、7B、14B 或每一份微调权重重写一套。

vLLM-Omni 大量复用 vLLM：模型注册表把 vLLM 的模型和 Omni 自己的模型合在一起，`AsyncOmni` 直接引用 vLLM 的 `StreamingInput`，流式请求的首个输入块创建可续接请求，后续输入块继续更新同一个请求。不同模型仍要各自适配，是因为内部流程差得很远：

- **Qwen3-Omni**：图像 / 视频 / 音频 / 文字 → Thinker → 文字与隐藏状态 → Talker → codec token → Code2Wav → 音频；
- **MiniCPM-o 4.5**：持续的音频 / 视觉输入 → 原生多模态处理单元 → 持续的模型内部状态 → 听 / 说决策 → 文字或语音；
- **JoyAI-VL-Interaction**：持续任务指令 + 新画面 + 历史摘要 → Qwen3-VL 架构的模型 → Silence / Response / Delegate → 可选 TTS。

输入格式、编码方式、控制 token、中间隐藏状态、是否持续保留内部状态、是否由模型决定响应时机、语音生成方式、对 KV 的操作，处处不同。vLLM-Omni 的[模型适配指南](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/contributing/model/adding_omni_model.md#L329-L355)要求用 `PipelineConfig` 注册阶段结构，原生双工模型还有专门的 DuplexModelPlugin 负责追加输入、采样、状态管理和输出决策。

最能说明问题的，是各插件在正式版里声明的能力字段：

![vLLM-Omni 的分层：服务与会话层下面，Qwen3-Omni、MiniCPM-o 4.5、JoyAI-VL 三个插件声明的能力字段各不相同，底下共用 vLLM 核心|900](../asset/streamingvlm-vllm-omni-layers-2026-12-19.svg)

Qwen3-Omni 的[插件](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/vllm_omni/model_executor/models/qwen3_omni/duplex/plugin.py)开头直接写着：

> Qwen3-Omni is a turn model: this plugin does not advertise native streaming KV or model-driven turn decisions. Each committed utterance is a fresh request.

每提交一轮，底层就是一个新请求，已有缓存只能靠相同前缀复用。而 [MiniCPM-o 4.5](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/vllm_omni/model_executor/models/minicpmo_4_5/duplex/capabilities.py) 声明的是模型原生决定发言时机、持续的模型内部状态、可续接的核心请求。两个模型用的是同一个 `/v1/realtime?duplex=1` 对外接口，背后是完全不同的推理状态管理（图里的 ✗ 只表示该插件没声明这种能力，不代表模型不能用别的方式流式处理）。**所以不能只凭产品介绍里的 Streaming、Realtime、Duplex 这几个词，判断它实现到了哪一层。**

## 十一、要把 StreamingVLM 接进 vLLM，改哪些模块

假设已经有 vLLM 推理平台、Qwen2.5-VL 支持、MIT 发布的 StreamingVLM 权重和实时视频输入，想逐步拿到论文的完整能力：

| 模块 | 要做什么 | 是否要改引擎底层 |
|---|---|---|
| API Server | 接收连续视频帧，创建和关闭会话 | 通常不需要 |
| 视频预处理 | 解码、抽帧、按秒切分、维护时间戳 | 通常不需要 |
| 多模态 Processor | 构建论文要求的画面—文字交替格式 | 需要适配 |
| 视觉编码器 | 验证新增视频块能独立编码，与论文实现一致 | 视模型而定 |
| Qwen2.5-VL 权重 | 加载已完成 SFT 的模型 | 现有架构可作基础 |
| 调度器 | 保持长期请求，控制每轮生成和输入追加 | 可能要扩展 |
| Prefill | 新增视频块增量计算、复用历史 KV | 复用现有机制并适配 |
| Decode | 控制按秒生成、沉默占位和轮次结束 | 需要适配 |
| KV Cache Manager | 按时间和模态淘汰历史 KV，保留 sink | **关键扩展** |
| Block Table | 活跃请求中间区间的删除与重排 | **关键扩展** |
| Attention / M-RoPE | 调整留下的视觉和文字位置，让缓存里的 Key 与位置匹配 | **关键扩展** |
| 模型 SFT | 直接用作者权重时，原任务已有训练基础 | 不用从头训练 |
| 长期语义记忆 | 要检索几小时前的事件，加摘要或外部检索 | 属于额外的应用能力 |

只想持续接收画面、做实时问答，现有框架加应用层就能完成。要完整复现 StreamingVLM 那种持续、稳定、低重复计算的长视频推理，难度集中在三处：**长期推理请求的状态管理、KV cache 的选择性保留与淘汰、淘汰之后注意力和位置编码的正确性。** 还想让模型自主决定什么时候看、什么时候说，就要再加上模型自身的训练和决策机制。

## 十二、我的归纳：四个层次展开成六项

把我原来说的服务器、推理框架、编码、推理、KV cache 几处，和四个层次合起来，我会展开成六项，因为把视觉编码和 KV 管理单独拿出来，做工程设计、分工和性能分析时更好用：

| 想获得的能力 | 首要解决的问题 | 主要技术责任方 |
|---|---|---|
| 持续输入 | 怎样把新的外部信息持续送进来 | API Server、会话、调度器 |
| 流式编码 | 怎样避免对历史画面重复编码 | Processor、视觉编码器、编码缓存 |
| 增量推理 | 怎样在已有推理状态上增量计算 | 调度器、Model Runner、prefill、decode |
| 流式 KV 管理 | 怎样在有限显存里持续运行 | KV Manager、PagedAttention、RoPE |
| 主动感知 | 怎样让模型自己决定何时响应 | 模型训练、控制 token、响应策略 |
| 长期记忆 | 怎样留住将来可能有用的历史 | KV 保留策略、摘要、检索、外部存储 |

站在不同角色看，结论也不同：**使用者**用 vLLM-Omni 已经能复用其中相当大的一部分基础设施；**模型开发者**仍要针对模型的编码方式、状态管理和交互机制做专门适配；**推理引擎开发者**最值得推进的，是把不同模型里反复出现的流式 KV 管理、位置调整和请求续接，逐步抽象成通用的引擎能力。这也是 StreamingVLM 和 vLLM、vLLM-Omni 之间最重要的技术联系。

## 十三、一般用户，用 vLLM-Omni 够不够

**大部分应用验证已经够用，关键是选对模型和服务模式。**

| 实际需求 | 首选方案 | 要不要自己研究 StreamingVLM |
|---|---|---|
| 上传完整视频文件再问答 | 普通 vLLM + Qwen3-VL 等模型 | 不需要 |
| 持续接摄像头，用户随时提问 | vLLM-Omni + Qwen3-Omni | 不需要 |
| 实时屏幕共享，AI 帮用户操作软件 | Qwen3-Omni 或 MiniCPM-o 4.5 | 通常不需要 |
| 实时视频和语音双工助手 | MiniCPM-o 4.5 | 通常不需要 |
| 交代一次任务，AI 持续观察并主动提醒 | JoyAI-VL-Interaction | 先试现有方案 |
| 自动连续生成体育直播解说 | StreamingVLM 或专门的实时解说模型 | 值得研究 |
| 连续观察几小时，回答跨小时的历史问题 | vLLM-Omni + 外部事件记忆与视频检索 | 需要额外架构设计 |
| 单卡承载大量工业摄像头，追求极低单位成本 | 专门的视频分析与推理优化方案 | 值得深入研究和压测 |

搭一个企业实时视频 AI 的验证环境，我会分三步：

1. **直接验证现有模型**：用 vLLM-Omni 正式版分别试 Qwen3-Omni 的交互式实时问答、MiniCPM-o 4.5 的持续感知和原生双工、JoyAI 的主动任务和历史记忆，按实际效果选。
2. **验证长时间运行**：用真实业务视频测连续跑 2 小时和 8 小时后显存是否稳定、有没有推理积压、事件出现到正确回应的延迟、主动提醒的漏报和误报、一张 GPU 能稳定承载几路，以及过去 5 分钟、30 分钟、2 小时的事件召回。关键事件要保留原始视频或事件索引，需要时让模型回去检索证据。
3. **有明确瓶颈再改引擎**：发现主要问题是重复 prefill、KV 成本过高或长时间推理明显退化，再考虑引入 StreamingVLM 的具体算法，或参与 vLLM 社区相关功能的开发。

如果只挑两个项目深入，我会选 [MiniCPM-o 4.5 的 KV 滑动窗口实现](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_kv.py)（看 StreamingVLM 这类算法怎样进到工业级推理引擎里）和 [JoyAI-VL-Interaction](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/recipes/JD/JoyAI-VL-Interaction.md)（看持续的视频感知怎样发展成有主动性和历史记忆的视觉 Agent）。前者代表底层推理优化，后者代表上层应用能力；对企业 AI 应用，我更看好后者。

所以我对这篇论文的定位也更清楚了：它是一篇很值得研究的底层算法论文，帮我理解实时视频 AI 为什么需要不同于单次问答的推理方式，以及模型训练为什么要和这种推理方式配合；工程选型上，vLLM-Omni 已经提供了相当丰富的实现。

剩下的问题回到模型本身：论文说"没做任何 VQA 微调也提升了 VQA"，这份提升是推理框架带来的，还是权重带来的？微调凭什么能"优化"？这是[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)的内容。

## 相关

- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（总览）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（上）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（下）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)
- [Computer Use 与 Browser Use 系列 10：从轮询到流式](../Notes/AI/computer-use/Computer-Use与Browser-Use系列10：从轮询到流式.md)

## 参考

- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（arXiv 2510.09608v2）
- [Streaming Requests & Realtime API in vLLM](https://vllm.ai/blog/2026-01-31-streaming-realtime)（vLLM 博客）
- [Bounded-memory video sessions — KV retention for long-running streaming-input requests](https://github.com/vllm-project/vllm/issues/51948)（vLLM RFC）
- [vLLM-Omni Streaming Video Input API](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/serving/video_stream_api.md)
- [vLLM-Omni Realtime Duplex API](https://github.com/vllm-project/vllm-omni/blob/v0.34.0/docs/serving/realtime_duplex_api.md)
- [Zero-copy block-aligned KV sliding window with in-place Re-RoPE](https://github.com/vllm-project/vllm-omni/pull/7821)（MiniCPM-o 4.5）
- [Retain up to two earlier media spans in MiniCPM-o 4.5 duplex KV](https://github.com/vllm-project/vllm-omni/pull/11868)
- [Add continuous-session OVO and Video-MME evaluation](https://github.com/vllm-project/vllm-omni/pull/10397)（JoyAI 连续会话评测）
- [JoyAI-VL-Interaction-Preview](https://huggingface.co/jdopensource/JoyAI-VL-Interaction-Preview)
