---
title: Computer Use 与 Browser Use 系列 10：从轮询到流式
created: 2026-12-16
tags:
  - computer-use
  - skydive
  - streaming
  - realtime
  - vla
  - agent-harness
  - turn-taking
description: 以 ChatGPT Skydive 为样本，看 computer use 从"截图、思考、动作、再截图"的轮询式变成视频流加音频流进、动作流出的流式架构后，harness 的哪些部分变了、哪些没变，以及流式视频理解、GUI agent、机器人 VLA 三个社区各自已经做到哪一步
---

# Computer Use 与 Browser Use 系列 10：从轮询到流式

> 本篇接在系列九的三条执行路径之后。前九篇讨论的 computer use 都是同一种循环：截一张图、模型想一步、执行一个动作、再截一张图。2026 年 12 月 14 日 OpenAI 在 ChatGPT 桌面版里发布 Skydive，把这个循环换成了连续的视频流和音频流。这篇记我对它的研究：公开资料能确认什么、我推测什么、架构哪里变了、开源和论文做到了哪里。Skydive 本身闭源，推测的地方都标明。

## 一、Skydive 是什么

Skydive 是 ChatGPT macOS 桌面应用里的一个新界面，不是新模型。它用 GPT-6.1 Terra 驱动，用户说话或打字，它看着整个桌面，直接动鼠标键盘、切窗口、在屏幕上画批注。首发只给欧洲经济区、英国、瑞士以外的 Pro 用户和全球 Business Premium 用户，Windows 版在路上。

OpenAI 公布的数字要看清口径：

| 指标 | 数值 | 口径 |
|------|------|------|
| 反应速度 | Default 档快 17 倍，Fastest 档快 26 倍 | 从屏幕出现新信息到点击的时间；基线是同一个 Terra 模型跑旧的截图式 computer use |
| OSWorld 2.1 | 约 2 分钟 / 任务，旧方式约 11 分钟，人类中位 1.6 小时 | 准确率"相似"，没有公布具体分数 |
| 额度 | Pro 100 每周约 5 小时，Pro 500 约 25 小时，Fastest 档约 2.7 小时 | 与 ChatGPT、Codex 共享，按动作和监听时间计 |
| 模型 | 只能用 GPT-6.1 Terra | 官方明确不开放换模型 |

准确率没变而反应速度翻了十几倍，这一条最值得记：模型的推理能力没有变强，变的是模型和计算机之间的循环。官方称两边是"同一个模型"，但它和 API 里的 Terra 是否完全一样、有没有为流式做过专门的后训练，官方没说，第四节会展开。

## 二、为什么快：把轮次状态机拆掉

旧的 computer use 是回合制。模型发一个"截图"请求，拿到图，想一步，发一个"点击"，再发"截图"看结果。每一步都付一次往返，而且在等待期间模型是盲的，看不见动画播完、看不见进度条走到哪。

Skydive 的做法，用 OpenAI 自己的话说，是把整个桌面以连续视频流送进模型，模型在执行动作的同时持续看着屏幕；用户的语音以音频 token 直接进模型，不经过转写。负责前沿界面的 Ari Weinstein 在发布时的描述更具体：接收视频、思考、接收麦克风音频、执行动作，"在同一个模型里同时、交错地发生"。于是模型有了"时间在流逝"的感知，能在用户话没说完时就开始做第一步，也能在动画播完的那一刻接着动。

我在 Voice Live 那条线上记过一条判断：半双工语音卡在模型和对话层的轮次状态机，端到端架构把轮次判断内化成模型能力（见 [Turn-Taking](../../../wiki/concepts/turn-taking.md)）。Skydive 是同一件事换了个域。截图、思考、动作、再截图就是 computer use 的半双工，harness 是时钟，每一轮由它决定何时看一眼；流式之后世界是时钟，帧按帧率来，模型自己决定何时出手。速度来自取消轮次等待，不来自模型变快。

![轮询式与流式对比：上半是截图、思考、动作、等渲染的串行循环与盲区，下半是视频帧、语音、思考、动作四条并行轨道|900](../../../asset/computer-use-polling-vs-streaming-2026-12-16.svg)

OpenAI 工程师在发布直播里说的另一句也要记：模型、网络、客户端三层任何一层慢，整个系统就慢。他们重建了推理栈和连接计算机的客户端软件。这说明流式不只是模型侧的事，是一个端到端的系统工程。

## 三、架构哪里变了，哪里没变

把前九篇建立的那套分层拿出来对一遍。

![流式之后 harness 的五处变化与三处不变|900](../../../asset/streaming-harness-changes-2026-12-16.svg)

**变了的五处**：

1. **模型与 harness 的接口**。从请求应答式工具调用变成双向流会话，模型的输出是一条混着文本、批注、动作的 token 流，输入是连续的视频和音频。这就是 Chat Completions 到 Realtime API 的那一步，只是流里多了视频输入和动作输出。Voice Live 里的双通道传输、事件协议、打断处理，会原样出现在这里（见 [实时协议选型](../../../wiki/concepts/realtime-protocol-selection.md)）。
2. **谁是时钟**。上面说过，harness 不再是时钟。
3. **harness 的角色收缩**。不再编排"想、做、看"的循环，退成三样东西：屏幕采集和输入注入的驱动、低延迟传输、必须跟上流速的同步安全门。系列四写的"模型提议、策略放行、执行器落地"三权分立还在，但放行那一权从按轮检查变成了在线探针。
4. **观察策略消失**。系列九说过 token 由观察策略决定，选截图还是 DOM 还是 Accessibility Tree，选何时看。现在观察固定为整桌面视频，成本按时间流走，这就是额度为什么按小时算。
5. **模型不可插拔**。需要原生吃视频流、吐动作 token 的模型。截图式 harness 换哪家模型都能跑，这一套换不了，因为这种能力是训练出来的，不是在服务层能加上的（第四节拆了模型侧要变的几处）。[Model-Harness Codesign](../../../wiki/concepts/model-harness-codesign.md) 页上"第一方绑定的优势在训练时对齐"又推进了一格。

**没变的三处**：

- 执行器仍在本地，仍要屏幕录制和辅助功能两项系统权限。系列六的"执行位置决定能力归属"照样成立。
- "动作成功不等于效果达成"仍然成立，只是验证从显式再截图变成了连续观察。
- 上限仍在被操作的应用。OpenAI 自己写了，Skydive 仍要等页面加载、等应用渲染，有些应用会限制操作频率。

## 四、没公开、但几乎必然存在的部分

以下是我的推测，Skydive 没有论文，系统卡附录也不讲实现。

- **会话级持续的 KV cache**。连续视频流不可能每帧重新 prefill，必须有滚动的上下文管理：保留什么、丢什么、怎么压。流式视频理解的论文里这是第一道题，下一节会提。
- **视频帧的稀疏化或差分编码**。整桌面视频按原样喂 token 撑不住，大概率只在变化区域、或按事件触发送高分辨率帧。
- **动作 token 与感知 token 交错输出**。模型在同一条序列里一边收帧一边吐点击坐标和按键，这和机器人 VLA 的做法一致。
- **低延迟传输**。从"模型、网络、客户端三层"的说法看，客户端到推理服务之间走的应该是 WebRTC 一类的低延迟通道，而不是普通 HTTP。
- **用户输入优先**。官方说用户一动鼠标就接管，这意味着客户端有一条独立于模型的仲裁逻辑，和语音里的 barge-in 同构。

这几条落到模型上，先看官方怎么说。产品文两次称它和旧 computer use 用的是"同一个模型"（GPT-6.1 Terra），把速度和准确率归功于"GPT-6 系列在 computer use 速度、准确率和对齐上的进展"，工程上只提到优化推理栈、把实时音频和图像尽快流给模型；系统卡附录也只写"Skydive 使用 GPT-6.1 Terra"，没有提到为 Skydive 单独微调的版本或额外的后训练。但"同一个模型"的参照物是 ChatGPT 里原有 computer use 用的 Terra，两边都是 ChatGPT 内部的部署，这句话只能说明 Skydive 和旧 computer use 之间没换模型，说明不了它和 API 开放的 Terra 完全一样。另一条事实让这个区别更要紧：原生的音频、视频理解是 12 月 11 日的 GPT-6.3 Astra 才在 API 里开放的（见 [GPT-6.3 Astra 升级背后的后训练逻辑](../post-training/GPT-6.3-Astra升级背后的后训练逻辑.md)），而三天后发布的 Skydive 用的是 10 月的 Terra，并且让语音以音频 token 直接进模型。

我的读法是两种情况都说得通。一种是能力早就在模型里，只是 API 一直没开放：Skydive 要的是逐帧图像加音频 token，不是把一段视频当整体来理解，图像输入 Terra 本来就有，音频 token 直接进模型 ChatGPT 的语音模式早就在做，API 晚开放是 OpenAI 先做第一方产品、再开 API 的老规律。另一种是 ChatGPT 内部部署的 Terra 带了针对流式的后训练，只是没有单独起名。现有资料分不出是哪一种，所以"有没有 Skydive 专用的版本"这个问题，目前的回答是没有证据，但也排除不了。至于为什么不用更新、已经原生支持视频的 Astra，官方没说，可能是 Terra 偏快、更适合反应时间优先的场景，也可能流式能力和安全评测都是按 Terra 做的（系统卡附录就挂在 Terra 下面），换模型要重来一遍。

不管是哪一种，流式之后模型这一侧至少有四处是训练时就要考虑的，以下是我的推测。

**Prefill 从一次性变成持续追加**。回合制每轮把截图和历史一次性 prefill，再 decode 出动作；流式下新帧的 token 不断追加到同一个 KV cache 后面，增量 prefill 和 decode 在同一个会话里交替。只看计算，这不需要改架构，decoder-only 的因果注意力本来就支持往后追加。要变的一是推理栈：一个会话长期占着 KV cache，不再是请求进来、算完、释放，直播里说的"重建推理栈"应该就是这件事；二是模型行为：输入永远不结束，模型得自己判断现在出手还是继续看，这只能靠训练。VideoLLM-online 让模型在每一帧之后预测"说"还是"沉默"，就是这类训练目标。

**时序不一定进 encoder**。官方说流给模型的是"图像"而不是"视频"，这和视觉 encoder 仍然逐帧编码的猜测一致。时间靠位置编码的时间轴（例如 Qwen2-VL 的 M-RoPE 把位置拆成时间、高、宽三维）或序列里的时间戳 token 进入模型。如果按事件送帧（上面第二条），帧间隔不固定，时间戳几乎是必需的，否则模型分不清两帧之间隔了 50 毫秒还是 3 秒。这是输入格式和训练数据的变化，不一定要换 encoder。

**注意力的公式不变，能看到哪些 token 变了**。无限长的流必须淘汰旧 token，StreamingVLM 那种保留 attention sink 加长短窗口的做法就是一例，ThinkStream 用推理轨迹替换过期视觉 token 是另一条路。不管哪种，推理时裁掉上下文、训练时却看着完整上下文，两边对不上模型就会退化，所以淘汰策略要在训练时就对齐。

**动作要按执行时刻的屏幕来生成**。回合制下截图到动作之间世界是静止的；流式下模型看到第 t 帧决定点击，点击落地时屏幕已经到了 t+Δ，按钮可能移了，菜单可能收了。机器人那边 VLASH 让模型条件化在执行时刻的未来状态上，GUI 上需要同样的能力，也只能训练出来。

合起来看：Transformer 主干和注意力公式未必大改，位置和时间的表示很可能变了，cache 策略、训练数据与目标、推理服务一定变了。这和官方口径不矛盾：同一个 ChatGPT 里的 Terra 在旧的截图式 computer use 里，只是没有机会用上流式能力；不开放换模型，是因为别家模型没训练过这种工作方式，服务层再怎么改也接不进来；准确率相近、反应快 17 倍，说明推理能力还是那个推理能力，变的是它被调用的方式。这些都是推测，下一节的论文只能说明做流式通常要改哪里、有哪些做法，证明不了 Skydive 实际怎么做。


## 五、安全系统为什么要重做
连续流没有自然停顿点，原来每一轮检查一次的做法用不了。系统卡附录写的方案是两级同步监控：第一级是为每类风险新建的探针，跑得快；探针标记的内容送第二级推理系统复核，取代原来的推理模型监控步骤。两级都同步运行在 Skydive 的速度上，能在动作发生前拦下。涉及发消息、永久删文件这类动作时会暂停几秒要用户确认。

系统卡 Table 15 给了召回率对比，新系统在网络安全、misalignment、auto-review 上持平或更高，只有第一级生物风险探针略低于旧系统（90.3% 对 94.6%）。隐私上屏幕图像、视频、音频一律不存，安全检查触发时可能保留文字转录、屏幕文本摘要和动作记录。

## 六、开源和论文：三个社区各做了一块

我一开始的疑问是，这么大的架构变化为什么开源社区和论文没有说明。查完发现前提不对：不是没说，而是分散在三个互不往来的社区，没有人把它们拼成"桌面 GUI 上的流式感知加动作"这一件事。

**流式视频理解**解的是"边看边说"。[VideoLLM-online](https://arxiv.org/abs/2406.11816)（2024）开了头，把离线视频对话改造成流式对话。[StreamingVLM](https://arxiv.org/abs/2510.09608)（ICLR 2026，MIT 韩松组）解决无限长视频流的 KV cache：保留 attention sink、短窗口的视觉 token、长窗口的文本 token，在 H100 上做到 8 FPS 实时。[ThinkStream](https://arxiv.org/abs/2603.12938)（2026 年 3 月）提出"看、想、说"交错范式，模型每步做一次短推理并决定是开口还是继续观察，用推理轨迹替换过期的视觉 token 来压缩记忆，还用了带可验证奖励的流式 RL。[StreamingClaw](https://arxiv.org/abs/2603.22120)（2026 年 3 月，理想汽车）把它做成 agent 框架，用触发 token 实现主动介入，面向车舱和机器人。[Event-VStream](https://arxiv.org/abs/2601.15655) 按事件边界触发解码。基准侧 [StreamArena](https://arxiv.org/abs/2608.05703)（2026 年 8 月）指出现有流式评测用短片段和选择题，只看最后四帧的基线就能打平复杂模型。一篇 2026 年的综述[《Towards Online Interactors》](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf)的结论直接写着：流式模型要从旁观叙述者变成在流式约束下直接输出动作 token 的 VLA。

**GUI agent** 解的是"看懂界面、定位元素"。[ShowUI](https://arxiv.org/abs/2411.17465)（CVPR 2025）的名字里就有"Interleaved Vision-Language-Action Streaming"，但它的交错是训练序列里截图和动作交错，推理时仍是一帧一动作的回合制。这个社区的主流基准（OSWorld 一类）全是回合制的"给状态、出动作"，论文自然也是回合制的。

**机器人 VLA** 解的是"边做边想"，这是真正把感知和执行重叠做透的地方。问题很具体：模型推理比控制周期慢，同步推理每个动作块之间都要停一下，异步推理不停但新块是基于过期观察算的。Physical Intelligence 的 [Real-Time Chunking](https://arxiv.org/abs/2506.07339)（NeurIPS 2025）在执行当前块的同时生成下一块，冻结必然执行的动作、补全其余部分。MIT 韩松组的 [VLASH](https://arxiv.org/abs/2512.01031) 把问题转到输入侧：用上一块动作把机器人状态推演到执行时刻，让模型条件化在未来状态上。[FASTER](https://arxiv.org/abs/2603.19199) 重新定义了"反应时间"，指出它由首个动作出来的时间和执行步长共同决定。[StreamingVLA](https://arxiv.org/abs/2603.28565) 干脆放弃动作分块，用动作流匹配让生成和执行重叠，再用动作显著性自适应地决定何时观察。[FlashVLA](https://arxiv.org/abs/2608.27384)（2026 年 8 月）维护一个不同噪声水平的动作块队列联合去噪，单卡做到 30 Hz。[事件触发式异步推理](https://arxiv.org/abs/2609.22587)（2026 年 9 月）让推理间隔随场景变化自适应，场景不变就拉长间隔保持平滑，一变就立刻重推理。

把三块放在一起看，Skydive 做的就是机器人社区的"边做边想"加上流式视频社区的"边看边说"，合到一个前沿大模型里，放在桌面上跑。

![三个社区各做了一块：流式视频理解解边看边说、GUI agent 解看懂界面、机器人 VLA 解边做边想，Skydive 合进一个模型|900](../../../asset/streaming-three-communities-2026-12-16.svg)

**为什么没人在 Skydive 之前把它拼起来**，我认为有四个原因：

1. **基准定方向**。GUI agent 的基准是回合制的，研究者优化的就是回合制。基准不流式，论文就不流式。
2. **难点在系统不在算法**。连续视频的 KV cache、整桌面视频的 token 预算、低延迟传输、客户端注入，这些是基础设施工程，发不了论文，学术实验室也付不起算力。额度按小时算就是成本的影子。
3. **没有可用的开源模型**。桌面分辨率、连续视频输入、动作输出、还要有像样的推理能力，开源里没有同时满足的。机器人 VLA 普遍在 2B 到 7B，因为要跑在 Jetson 上。
4. **时间**。Skydive 12 月 14 日发布，OpenAI 自己只有产品文和系统卡附录。

## 七、会不会改变 VLA 的方向

我的判断是"印证并加速"，不是"改变"。

机器人 VLA 在 Skydive 之前就在往这个方向走，上一节那串论文都是 2025 到 2026 年的。Skydive 的意义是第一次在前沿大模型的规模上证明这条路可行，而且用的是通用推理模型，不是几 B 的专用策略网络。大模型做机器人大脑的两个弱点是慢和贵，Skydive 说明"慢"正在被解决。

真正会变的是 GUI agent 这个领域。桌面是"没有物理、传感器完美、动作确定"的理想具身环境，没有仿真到真机的差距。Skydive 把它从回合制推到流式，之后基准、训练方式、harness 形态都会跟着改。

机器人那边有一条 Skydive 绕不开的约束：Skydive 的推理在云端，GUI 能容忍百毫秒级的网络延迟，50 Hz 的机械臂不能。所以同样的"连续流进、动作流出"模式，机器人上会落成边缘小模型加云端大模型的快慢分工，也就是 [System One Model](../../../wiki/concepts/system-one-model.md) 那页讲的结构，以及 [VLA 页](../../../wiki/concepts/vision-language-action-model.md)上"分层是能力结构，不必然是部署结构"那条。Skydive 更像是把"慢系统"也拉到了流式速度，而不是取消快慢分层。

对多模型 harness 路线的影响可能比对 VLA 更大。这个形态下模型不可插拔，开源 harness 要等有开源的流式模型才能跟上。我估计是一年上下的时间差，这一条是推测。

## 八、对我自己的工作意味着什么

- **系列三的"自己实现"会多一个流式分支**。协议层从 `computer` 工具的 action loop 变成流式事件协议，执行层多出屏幕视频采集、低延迟传输、用户输入仲裁三件事。这三件事的大部分知识我已经有了，就在 Voice Live 那条线里。今天做不了的是模型端，没有公开模型能吃视频流出动作流，Realtime API 也只有音频。近期能做的是把客户端和传输层按流式准备好，模型那一格等 API 放出来再接。
- **评测要跟着改**。我正在建自己的 benchmark 测试集，computer use 这一组如果还是"给截图、出动作"的回合制，就测不出流式架构的差别。至少要加反应时间、动画和进度条这类时间相关任务、以及中途打断改指令的恢复能力。
- **同一个模型为什么还没有流式 API**，我的推测有四点。一是 API 卖的是服务形态：现有 API 是请求进来、算完、释放，流式要一个会话长期占着 GPU 和 KV cache 持续收帧，调度、容量和计费都要另做，Skydive 额度按小时算就是这份成本。二是安全栈和客户端绑在一起：两级同步监控、发消息和删文件前的确认、用户一动鼠标就接管，都靠 OpenAI 自己的客户端兜底，换成调用方自己写的客户端就落不了地，整桌面视频进、键鼠动作出的接口被拿去批量控制机器的风险也比截图式大得多。三是协议没定：视频怎么上行、动作怎么下行、打断和接管怎么通知模型，Realtime API 的事件协议只覆盖音频，内部协议能随时改，一旦公开就要长期兼容。四是 OpenAI 一贯先做第一方产品再开 API：Operator 2025 年 1 月上线，computer use 模型两个月后才进 API；高级语音模式 2024 年 9 月上线，Realtime API 10 月才出来。Astra 刚在 API 里开放音频、视频理解，那还是按请求理解，离流式会话还差这几步。
- **速度的上限不在模型**。应用响应、限速、以及按小时计的 token 成本，都是流式架构解决不了的。"AI 能做更多事"这句话成立的前提，是任务本身能被便宜的连续观察驱动，而不是每一步都要等外部系统。

## 相关

- [Computer Use 与 Browser Use 系列 11：自己做一个 Skydive](Computer-Use与Browser-Use系列11：自己做一个Skydive.md)：用 gpt-live-1.2 和 Codex App Server 自己做，实测看准与说出动作各要多久
- [Computer Use 与 Browser Use 系列 03：自己实现](Computer-Use与Browser-Use系列03：自己实现.md)：回合制 action loop 的协议层与执行层实现
- [Computer Use 与 Browser Use 系列 04：产品化](Computer-Use与Browser-Use系列04：产品化.md)：模型提议、策略放行、执行器落地的三权分立
- [Computer Use 与 Browser Use 系列 09：三条执行路径对比](Computer-Use与Browser-Use系列09：三条执行路径对比.md)：观察策略决定 token 成本
- [GPT-6.3 Astra 升级背后的后训练逻辑](../post-training/GPT-6.3-Astra升级背后的后训练逻辑.md)：另一种"循环内化"，把生成、校验、修改压进权重
- [Agent = Model + Harness](../../tool/Agent=Model+Harness.md)：第一方绑定与多模型路线之争
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（0）](../../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（0）.md)、[上](../../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（1）.md)、[中](../../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（2）.md)、[下](../../../paper/2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（3）.md)：第四节"注意力公式不变、能看到的 token 变了"的公开案例，权重与运行时各管什么
- [论文阅读：Thinking in Streaming Video（1）](../../../paper/2026-12-20-Thinking-in-Streaming-Video（1）.md)、[中](../../../paper/2026-12-20-Thinking-in-Streaming-Video（2）.md)、[下](../../../paper/2026-12-20-Thinking-in-Streaming-Video（3）.md)：Watch–Think–Speak 与推理压缩记忆，奖励设计与 Skydive 式开放交互的边界
- Wiki：[Computer Use](../../../wiki/concepts/computer-use.md)、[Turn-Taking](../../../wiki/concepts/turn-taking.md)、[实时协议选型](../../../wiki/concepts/realtime-protocol-selection.md)、[Voice Live Agent](../../../wiki/concepts/voice-live-agent.md)、[Model-Harness Codesign](../../../wiki/concepts/model-harness-codesign.md)、[System One Model](../../../wiki/concepts/system-one-model.md)、[VLA 模型](../../../wiki/concepts/vision-language-action-model.md)

## 参考

**Skydive 一手资料**

- [Meet Skydive](https://openai.com/index/meet-skydive)（OpenAI，2026-12-14）
- [GPT-6.1 Terra 系统卡 Skydive 附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)（OpenAI Deployment Safety Hub）
- [Introducing GPT-6.1 Terra](https://openai.com/index/introducing-gpt-6-1-terra)（OpenAI，2026-10-26）

**流式视频理解**

- [VideoLLM-online: Online Video Large Language Model for Streaming Video](https://arxiv.org/abs/2406.11816)（2406.11816，2024）
- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/abs/2510.09608)（2510.09608，ICLR 2026）
- [Thinking in Streaming Video](https://arxiv.org/abs/2603.12938)（2603.12938，ThinkStream，2026-03）
- [StreamingClaw Technical Report](https://arxiv.org/abs/2603.22120)（2603.22120，2026-03）
- [Event-VStream: Event-Driven Real-Time Understanding for Long Video Streams](https://arxiv.org/abs/2601.15655)（2601.15655，2026-01）
- [StreamArena: Toward Continuous, Interactive, and Long-Horizon Agentic Streaming Video Understanding](https://arxiv.org/abs/2608.05703)（2608.05703，2026-08，基准）
- [Towards Online Interactors: A Comprehensive Survey on Streaming Video Understanding](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf)（综述，2026）；配套论文列表 [Awesome-Streaming-Video-Understanding](https://github.com/sotayang/Awesome-Streaming-Video-Understanding)、[awesome-streaming-agents](https://github.com/lg-li/awesome-streaming-agents)

**GUI agent**

- [ShowUI: One Vision-Language-Action Model for GUI Visual Agent](https://arxiv.org/abs/2411.17465)（2411.17465，CVPR 2025）

**机器人 VLA 的实时推理**

- [Real-Time Execution of Action Chunking Flow Policies](https://arxiv.org/abs/2506.07339)（2506.07339，RTC，NeurIPS 2025）
- [VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference](https://arxiv.org/abs/2512.01031)（2512.01031，2025-12）
- [FASTER: Rethinking Real-Time Flow VLAs](https://arxiv.org/abs/2603.19199)（2603.19199，2026-03）
- [StreamingVLA: Streaming Vision-Language-Action Model with Action Flow Matching and Adaptive Early Observation](https://arxiv.org/abs/2603.28565)（2603.28565，2026-03）
- [FlashVLA: Streaming Action Decoding for Fast and Asynchronous VLA Inference](https://arxiv.org/abs/2608.27384)（2608.27384，2026-08）
- [React When You Need To: Event-Triggered Asynchronous Inference for VLA Policies](https://arxiv.org/abs/2609.22587)（2609.22587，2026-09）
