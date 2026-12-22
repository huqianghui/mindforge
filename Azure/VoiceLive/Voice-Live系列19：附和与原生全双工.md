---
title: Voice Live 系列 19：附和与原生全双工
created: 2026-12-22
tags:
  - azure
  - voice-live-api
  - gpt-live
  - full-duplex
  - semantic-vad
  - turn-taking
description: 用一个"嗯"去找 GPT-Live 和 Azure Voice Live 传统轮次架构真正不同的地方，这个判断前后推翻了三次。AI 说话时用户出声该不该停，Azure Semantic VAD v2 已经能处理，同一个 GPT Realtime 2.1 换上 v2 后 Full-Duplex-Bench v1.5 总分从 46.3% 到 72.2%；"嗯"要分是谁说的，用户附和 AI 是理解反馈，AI 附和用户是生成反馈；而 Voice Live 停顿后的自动应答也能让 AI 说"嗯"，所以最后的标准落在这一声之前要不要先判定用户说完、算不算一次新的回答轮次，重叠不是必要条件。原生全双工有两个方向，听的时候可以说，说的时候仍能听；"原生"指的是去掉了音频路径上的独立判停器，只看两条音轨交叠判断不了底层架构。只为解决误停和背景人声，留在 Semantic VAD 就够了。
---

# Voice Live 系列 19：附和与原生全双工

写完[系列 18](Voice-Live系列18：走向全双工与视频流输入.md)，我想把 GPT-Live 相对 Voice Live 传统架构到底强在哪说具体一点，就拿面试里最常见的一个声音来试："嗯"。候选人说"我认为有三个原因"，停下来换口气，面试官轻轻"嗯"了一声。旁听的人只听到一个字，做系统的人要查三件事：刚才谁在说话，系统把谁的话判为说完了，接下来谁还能接着说。

这个判断我前后改了三次，每一次都是被一个更准的反例推翻的。

![同一个"嗯"在四种机制里的位置：停顿后的自动应答要先判停、开一个新轮次；等待时的过渡语已经判停、属于这一轮回答；附和不用判停、不开新轮次；说的时候仍能听，不停下、不重开，后半句跟着改|900](../../asset/voicelive-backchannel-timeline-2026-12-22.svg)

## 一、一开始以为区别在打断处理

我最初拿来区分两种架构的，是一组"AI 说着话，用户出声"的情况：

- 用户说"嗯……""对，对，对……"，只是在表示听着，AI 应该接着说；
- 用户说"等一下！""不是，我的意思是……"，AI 应该停下来听；
- 用户咳嗽一声，或者旁边有人开始说话，AI 不该理会；
- 用户说"你说慢一点"，AI 不该停，应该放慢接着讲。

当时的想法是：靠音量判断的 VAD 分不清这些，要对声音、语义、上下文和说话对象一起理解，这正是 GPT-Live 这种边说边听的模型的价值。

这个想法错在比较对象。Voice Live 的轮次控制早就不只是看音量了。

## 二、Semantic VAD v2 已经把这一类做掉了

微软 11 月的 [Voice agents in Microsoft Foundry Agent Service now generally available](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/voice-agents-in-microsoft-foundry-agent-service-now-generally-available/4573013) 里有一句话，几乎就是对着上面那张清单写的：azure_semantic_vad v2 "helps distinguish genuine interruptions from brief acknowledgments and speech directed at others"——区分真正的打断、简短的附和和对旁人说的话。

文中的评测用 Full-Duplex-Bench v1.5，测四类：真正的打断、听者附和、对旁人说话、背景人声。关键在图注：**两组用的都是 GPT Realtime 2.1**，一组配 `azure_semantic_vad`，一组配 v2，总分从 46.3% 升到 72.2%，提升最大的是对旁人说话和背景人声两类。模型没换，只换了判停那一层，交互表现就提高了 25.9 个百分点。

这组数字有几条边界：是微软内部评测；没有和 GPT-Live 直接对比；没有中文的分项；而且截至 12 月 22 日，[Voice Live API 参考](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15#turn-detection)里只有 `azure_semantic_vad`（只支持英语）和 `azure_semantic_vad_multilingual`（含中文）两个类型，没有单独的 v2 枚举，怎么显式选 v2、多语言版是不是已经是 v2，文档都没说。

即便如此，结论已经够清楚了：**"AI 说话时用户出声该不该停"这一类问题，模块化架构能做得很好，拿它来区分两种架构没有说服力。** 清单里最后那条"说慢一点"也一样，检测到插话后由应用理解指令、调语速再接着讲，两种架构都做得到，差别只能看实测时有没有多余的停顿、重复或者丢上下文。

如果需求只是减少误停、过滤附和、背景人声和对旁人说的话，我会继续用 Semantic VAD 配 EOU（[系列 08](Voice-Live系列08：应答门控.md#二说完了没end-of-turn-判断的三代方法)），没有必要为此迁到 GPT-Live。

## 三、同一个"嗯"，两个方向

那 GPT-Live 的附和到底是什么？回头看我举的例子，问题出在把两个方向相反的"嗯"混在了一起：AI 在说话、**用户**说"嗯"；用户在说话、**AI** 说"嗯"。

| | 用户附和 AI | AI 附和用户 |
|---|---|---|
| 谁在持续说话 | AI | 用户 |
| 谁发出"嗯" | 用户 | AI |
| 话语权在谁手里 | AI | 用户 |
| AI 要做的事 | 判断要不要停下 | 判断要不要出声、什么时候、用哪个字 |
| 任务性质 | 理解对方的反馈 | 生成自己的反馈 |
| Semantic VAD 能不能做 | 能，这正是 v2 改进的方向 | 能帮着判断时机，但它自己不发声 |

第一个方向属于话轮交替（turn-taking），第二个方向是听者反馈生成，后者让 AI 在不接管话轮的情况下参与对话。第二节那组评测里的"听者附和"指的是第一个方向。

OpenAI 的 [Prompting GPT-Live](https://developers.openai.com/api/docs/guides/live-prompting#backchannels) 专门写了第二个方向：附和是 "brief sounds like 'mm-hmm' that show the assistant is listening while the caller speaks"，用指令里的 Backchannel policy 规定用哪些声音、多频繁。文档里有一段[鼓励式教练的试听](https://developers.openai.com/audio/live-prompting/backchannel-stone-encouraging-coach-806a5b76beae.flac)，提示词写的是 "Give lots of frequent, varied, audible little listening cues DURING the caller's turn"，以及 "Brief overlap is welcome"。同一节还提醒了一个容易踩的坑：**一条禁止所有重叠说话的规则，也可能把附和压掉。** 想要附和，指令里就不能笼统地写"不要和用户同时说话"。

当然，模块化架构在 Semantic VAD 之外再加一个预测附和时机和内容的模型，配上 TTS，也能让 AI 附和用户。差别在于这要多一个组件，而 GPT-Live 把它放进了前台模型本身的行为里。

## 四、停顿后的"嗯"，也是 AI 说的

到这里我以为找到了区分点：AI 主动附和用户。但 Voice Live 自己就有自动回复。

`create_response` 默认是 `true`，`silence_duration_ms` 默认 500 毫秒，用户一停顿被判为说完，服务就自动开一轮回答（[系列 06](Voice-Live系列06：轮次控制的五道关卡.md#22-五道关卡)）。提示词要求它"候选人还在讲述时只回一句简短的倾听反馈"，效果就是：候选人说一段，停一下，AI 说"嗯"；再说一段，再停，AI 说"嗯，我明白"。从听感上，这已经很像一个在认真听的人了。[系列 07](Voice-Live系列07：重复致谢排查.md) 里连说三次的 "Thank you"，换成"嗯"，就是这个样子。

还有第二种自动回复：`interim_response`。工具调用进行中，或者生成回答超过阈值（默认 2000 毫秒），服务自动插一句"好的，我查一下"。它用静态短语或者轻量模型生成，[官方说明](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-interim-response)写明 Model 模式下只在级联（文本模型配 Azure TTS）时可用，realtime 音频模型不支持。注意这里两个数字是两种计时：500 毫秒等的是用户停止说话，2000 毫秒等的是 AI 生成回答，都不是端到端延迟。

所以"AI 说了嗯"本身也不够区分。三种"嗯"放在一起，能区分它们的是这几件事：

| | 停顿后的自动应答 | 等待时的过渡语 | GPT-Live 附和 |
|---|---|---|---|
| 为什么出声 | 用户被判为说完 | 后台在调工具或生成慢 | 表示自己在听 |
| 出声前要不要先判停 | 要 | 已经判过 | 不要 |
| 是不是一次新的回答轮次 | 是，一个完整的 response | 不是，属于已有这一轮 | 不是，用户的话轮还没结束 |
| 怎么控制 | VAD、EOU、`create_response`、提示词 | `triggers`、`latency_threshold_ms` | 指令里的 Backchannel policy |

最后落下来的标准是：**这一声之前要不要先判定用户说完，它算不算一次新的回答轮次，说完以后话语权在谁手里。** 声音重叠不是必要条件。真人的附和很多恰好落在对方换气的间隙，GPT-Live 也可以选在停顿处附和；图里第三栏画出重叠，只是为了说明它多了这种能力。

GPT-Live 也有一个管停顿的参数。[Managing GPT-Live sessions](https://developers.openai.com/api/docs/guides/live-conversations#choose-when-to-start-a-reply) 里的 `session.speech_eagerness` 控制"停顿时多快开始回答"，`low` 给用户更多时间（文档举的例子是用户报订单号时一组数字之间的停顿），`medium` 是默认，`high` 适合是非题这类短交流。正式回答的时机、要不要附和、要不要让步，在 GPT-Live 里是分开控制的：前一个是会话参数，后两个是指令里的策略。所以"很有耐心、不急着回答"和"经常附和"可以同时成立，两者不矛盾。

## 五、原生全双工多了什么

我原来把 GPT-Live-1.2 的变化归纳成三点：重叠式的附和更接近真人；把 VAD、自动应答这些能力融进了一个模型，而不是多个组件的组合；天然支持视频流输入。推完上面几步再看，这三点大方向对，有两处要改。

一是**版本归属**。前两点是 GPT-Live 这一代相对 GPT Realtime 的变化，GPT-Live-1 就有；只有视频是 1.2 新增的（[系列 18 第三节](Voice-Live系列18：走向全双工与视频流输入.md#三gpt-live-1-到-12一条已经在用的双工路线)）。

二是**"融进模型"要收窄**。OpenAI 讲工程实现的 [How we built a realtime system for responsive voice AI in six months](https://openai.com/index/continuous-voice-interaction-with-gpt-live/) 原话是 GPT-Live "removes the turn detector from the audio path"。能说的是：音频路径上不再有一个独立的判停器挡在模型前面，语音模型边听边说、自己决定时机。降噪、回声消除还在不在外面，文章没提；而且根据部分转写和时序推断谁在说话、把对话切成一条条消息的，是应用服务器。

第一点也要补全。附和只是全双工里最容易被听出来的那一种，全双工有两个方向。

**听的时候可以说。** 附和是一种，主动插话是另一种：AI 判断有必要介入，要接过话语权。Prompting GPT-Live 里给了一段辩论练习的提示词，"Interrupt only when it materially improves the exchange"，以及 "Once the user's claim is identifiable, begin a short substantive objection while they are still elaborating"——对方观点一明确，不等停顿就开始反驳。口语教练当场纠正时态、技术教练在"我准备直接删掉生产库"这句话还没说完时喊停，都是这个方向。这类插话要事先约定好，否则就是抢话。

**说的时候仍能听。** 这个方向我觉得更能看出模型本身的价值，因为模型一边在生成自己的语音，一边要理解外面的输入：

- 用户附和，AI 接着说——这一种 Semantic VAD v2 也能处理，区分力有限；
- 用户补一个约束，比如 AI 刚说到"可以先在 East US 创建……"，用户插一句"数据必须留在欧洲"，AI 不停下、不重开，后半句直接转到欧洲区域和数据驻留；
- 用户只想改表达方式："说慢一点""我知道 Transformer，直接讲 KV Cache"。Azure 的[模型说明](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/gpt-live#supported-models)对 1.2 的描述正是这一点：口头要求改语速、只说下一步时，跟得更稳。

这些例子是示意，没有实测。OpenAI 的说明也写了边界：它在用户打断时可能会停下、等用户停顿再接着说，指令能影响它多快停，但它仍可能和用户重叠说上一小会儿。

同声传译也常被拿来举例：用户一直说中文，AI 同时出英文，输入和输出完全并行。Azure 的概念页确实把语音翻译列为 GPT-Live 的能力。但它只适合当类比，流式识别加机器翻译加 TTS 的级联管线也能做同传。

把这几件事放在一起看，上面每一种行为，模块化架构都能拼出来：

| 交互行为 | 模块化架构的做法 | GPT-Live |
|---|---|---|
| 用户打断 AI | VAD 加取消回答 | 前台模型自己判断 |
| 用户附和 AI | Semantic VAD v2 | 前台模型自己判断 |
| AI 附和用户 | 附和时机预测模型加 TTS | 前台模型生成 |
| AI 主动插话 | 流式识别加意图判断加 TTS | 指令约定，前台模型判断 |
| 说着话吸收新约束 | 更新上下文，取消后重新生成 | 边听边说，接着往下改 |
| 改语速、改详略 | 意图识别加 TTS 参数 | 听到口头要求后调整 |

所以我把"全双工"和"原生全双工"分成两个概念。**全双工描述的是表现**：双方能同时发出和接收有意义的语音。**原生描述的是实现**：模型在持续接收输入的同时生成输出，交互时机由它自己决定，而不是由前面一个判停器放行。由此有一个推论：**只看两条音轨交叠，判断不了底层是哪种架构。** 要看的是出声前有没有判停、有没有开新轮次、被插话后是取消重来还是接着改。

## 六、落到面试里怎么分工

回到最开始的面试场景。一个自然的面试官，候选人第一次停顿时可以只点头或者不出声，说完一个要点可以轻轻"嗯"一声，讲第三个要点时可以附和，完整答完才说"好的，谢谢你的回答"，确认流程结束才进入下一题。

在传统 Voice Live 上，这些都能做到，代价是由应用补回对话管理：Semantic VAD 和 EOU 判停，应用的应答门控决定保持沉默、简短附和、请求补充还是正式致谢，再发 `response.create`（[系列 08](Voice-Live系列08：应答门控.md)）。每一声附和都是一个 response，次数、内容、和业务状态的关系都在应用手里，可控性很强。

换成 GPT-Live，可以把持续倾听、附和、节奏和让步交给前台，**"这道题答完了没、要不要追问、怎么评分、能不能进下一题"仍然留在应用**。原因有两个：GPT-Live 的转写片段跟着音频节奏走，[官方说明](https://developers.openai.com/api/docs/guides/live-conversations)写得很清楚，转写增量没有标记"一个话轮结束"的事件，片段不能直接当成候选人答完的依据；结构化面试要保持中立，附和的频率和用词会被候选人读成信号，这件事不能完全交给模型的感觉。

现阶段还有一个现实约束：Azure 上 GPT-Live 刚进 Voice Live，托管的只有 `gpt-live-1`，路径只有 WebSocket，数字人还没有接法（[系列 18 第八节](Voice-Live系列18：走向全双工与视频流输入.md#八azure-上走到哪一步)）。数字人面试官要用上 GPT-Live 的附和，还得等这两条线接上。

## 七、中文怎么测

上面所有关于"嗯"的判断，都是从英文文档和英文基准推出来的。中文要实测，我打算这样对照：

1. **同一段内容，三种说法**：同一段"我认为有三个原因……"，分别连续讲完、换气后接着讲、说完整句后长停顿。
2. **交换说话人，三种插话**：AI 在讲时，用户分别插"嗯""嗯，等一下""慢一点，继续说"。
3. **记录五件事**：谁先说、谁继续；有没有误停或抢答；纠正有没有被后面的话吸收；有没有误推进到下一题；双向音轨上附和落在重叠处还是换气处。
4. **计数口径分开**：传统 Voice Live 可以数 `response.created`，每一声"嗯"都是一个；GPT-Live 没有轮次事件，要用双向音轨和转写时间范围去对，转写片段不能直接当成完整话轮。

测完再回填到这里和[系列 18 第十节](Voice-Live系列18：走向全双工与视频流输入.md#十待验)。
