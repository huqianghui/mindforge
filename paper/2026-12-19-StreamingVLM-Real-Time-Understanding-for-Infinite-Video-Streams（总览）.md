---
title: 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（总览）
created: 2026-12-19
tags:
  - paper
  - streaming-vlm
  - video-understanding
  - kv-cache
  - rope
  - sft
  - training-inference-codesign
description: StreamingVLM 让现成的 Qwen2.5-VL-7B 对平均两小时以上的比赛逐秒解说，单张 H100 稳定实时。推理时只保留开头 512 个文字 token、最近 512 个文字 token 和最近 16 秒画面，淘汰后用连续 3D RoPE 重排位置；训练用 24 秒、重叠 12 秒的短片段和每秒交替的画面与解说，让模型提前习惯这种残缺的上下文。它对 GPT-4o mini 的解说胜率 66.18%，没做问答专项微调也在三项视频问答上提升。读数字时要注意，胜率是 GPT-5 两两投票，延迟只算生成阶段，8 FPS 是视频输入速率，并发和远距离回忆都没测，VQA 评测走的是普通推理路径。这篇是系列的总览，把我读论文时的六个疑问对应到上中下三篇，最后给出总的结论——模型能力一半在权重里，一半在推理时的运行规则里，两半要一起设计。
status: 已读全文
---

# 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（总览）

> 本系列共四篇：总览（本篇）讲论文本身和总的结论；[上篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)、[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)、[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)按我读论文时依次冒出来的六个疑问逐一展开。

去读 [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（MIT 与 NVIDIA，Ruyi Xu、Guangxuan Xiao 等，v2），起因是[系列十](../Notes/AI/computer-use/Computer-Use与Browser-Use系列10：从轮询到流式.md)里留下的一个问题：OpenAI 说 Skydive 和旧的截图式 computer use 用的是同一个 GPT-6.1 Terra，反应却快了十几倍，官方只说"优化了推理栈，把实时音频和图像尽快流给模型，重建了连接模型和电脑的软件"。同一个模型，换一套运行方式，用起来就是另一种东西——模型本身、推理服务和交互架构各动了多少？Skydive 闭源，看不到。StreamingVLM 是一个能一路查到训练代码、权重和推理代码的公开案例：拿现成的 Qwen2.5-VL-7B-Instruct，让它对平均两个多小时的体育比赛逐秒解说，单张 H100 上稳定实时。

## 一、论文要解决什么

论文图 1 把对无限视频流的处理分成三种，都有问题：

- **完整注意力**：历史一直留着，计算按长度平方增长，显存无界。看两到五分钟视频就超出训练长度，延迟也跟不上。
- **不重叠的滑动窗口**：显存有界，但每个窗口从头开始，解说前后接不上；窗口开大一点，窗口后半段的延迟又冲过实时线。
- **重叠的滑动窗口**：每次把最近一段重新算一遍，连贯了，但大量重复计算，延迟高。

而且问题不只在推理方式。基座 Qwen2.5-VL 本身不会"跨轮接着说"：在论文的 Inf-Streams-Eval 上按 100 秒分块跑，它对 GPT-4o mini 的解说胜率只有 0.01%。真正的困难是训练和推理对不上——实时流要求无限输入、极低延迟，训练却不可能用极长的视频，现有的 KV 淘汰方法大多没和训练阶段对齐。作者的核心问题是：

> How can we train VLMs to understand video chunks in real time and reason stably over infinite video?

## 二、推理：三段缓存，视觉和文字分开留

作者的思路是：既然推理时必须不断丢掉历史，训练时就该让模型提前适应这种信息不全的环境。推理时只保留三段 KV：

| 缓存区域 | 保留量 | 用途 |
|---|---:|---|
| Attention sink | 开头 512 个文字 token | 稳定注意力，保留最初的上下文（系统提示和最早的文字） |
| 文字窗口 | 最近 512 个文字 token | 保持解说连贯和近期的语义信息 |
| 视觉窗口 | 最近 16 秒的视觉 token | 理解正在发生的连续动作 |

这里我觉得最重要的一个思想是：**视觉信息和语言信息的保留价值不同。** 新画面进来时最先淘汰的是旧画面，文字超出预算才淘汰早期文字。留下来的 token 不重算，直接复用之前的 KV。

淘汰之后还要处理位置编号。按原样往上数，跑几个小时后位置会远远超出训练见过的范围。作者的 **Contiguous RoPE** 在每次淘汰后把后面 token 的位置左移，和最后一个保留的 token 首尾相接，视频再长，有效位置也停在固定范围里。Qwen-VL 的视觉 token 用三维位置（时间、高、宽），所以做的是三维版本的连续重排。

![StreamingVLM 推理时的缓存窗口：绿色为 attention sink，黄色为视觉 token，蓝色为历史文字，红色为当前文字，灰色为已淘汰；格子里的数字是重排后的 RoPE 位置|900](../asset/streamingvlm-paper-fig3-inference-2026-12-19.png)

*图：论文图 3（Xu et al., 2026，CC BY 4.0）。第 2～4 轮里灰色格子被淘汰后，后面格子的编号仍然连续。*

这套规则意味着什么，用一个假设的例子看最直观。比赛第 60 分钟，蓝队 7 号吃到一张黄牌，解说只在这一刻提了一句。按每秒 4 个文字 token 的示意语速，最近 512 个文字 token 大约覆盖 128 秒：

![黄牌发生后，16 秒画面窗口和 512 token 解说窗口随时间推移：出牌画面 16 秒后移出，黄牌那句解说要到约 128 秒后才移出|900](../asset/streamingvlm-yellow-card-memory-2026-12-19.webp)

*图：示意动画，比赛情节和语速都是教学假设，真实窗口按 token 数而不是秒数移动。*

出牌 16 秒后那一帧画面就不在了，黄牌这件事只靠那句解说留在上下文里；两分钟后那句话也被挤出窗口，除非它落在开头的 512 个 token 里。所以论文标题里的 Infinite Video Streams，准确的意思是**能持续接收任意长的视频输入，但模型直接保留的上下文始终有限**。这里说的"长期记忆"其实是文字形式的记忆。更早的信息可能借后续文字和隐藏状态间接传下去，论文没有证明它能准确回忆任意历史事件。

还有一个理论细节：保留下来的第 2 秒画面的 KV，计算时曾经受过第 1 秒的影响。所以直接复用它，和删掉第 1 秒后重新计算整个窗口，并不严格等价。作者靠训练和实验来验证这种近似在任务里是否够用。

## 三、训练：重叠的短片段，模仿推理时的上下文

- 把长视频切成 **24 秒的片段，相邻片段重叠 12 秒**；
- 片段内画面和文字**每秒交替**，而不是常见的视觉 token 全放在前面；
- 某一秒没有解说，就放一个 `...` 占位，保持交替格式，模型由此学会什么时候开口、什么时候不说；
- 损失只算在文字位置上；
- 片段之前的全部解说作为历史文字，只取**开头 512 个 token 和最后 512 个 token**，对应推理时的两段文字窗口；
- 片段内用完整注意力、原生 RoPE，训练代价和普通短视频 SFT 差不多，不需要逐步重演推理时的每一次淘汰。

![左：推理时的注意力图；中：重叠切片的四个训练样本；右：四个样本拼起来后的训练注意力图，形状与左图接近|900](../asset/streamingvlm-paper-fig4-training-2026-12-19.png)

*图：论文图 4（Xu et al., 2026，CC BY 4.0）。左右两张注意力图对照着看，就是作者说的 unified：训练时构造的上下文形状，就是推理时会出现的形状。*

数据是五种运动（篮球、足球、冰球、棒球、美式橄榄球）共 2,449 场比赛，WhisperX 转写出 6,000 多小时英文解说，用 GPT-5 逐句判断保留、修改还是删除（46.32% 保留、37.89% 修改、15.79% 删除）。第一阶段用自建的 Inf-Streams-Train（525K 样本）加 LiveCC 的 Live-WhisperX-526K，教会模型无限流式推理的模式；第二阶段用 14,786 条精选的"实时动作解说"片段退火，提升解说质量。总计算约 128 H100·天。

所以作者说的"统一"，是**训练与推理对齐**（Training–Inference Alignment）。它没有要求模型部署后继续训练，也没有提出一套取代现有训练集群和推理集群的通用基础设施。

## 四、主要结果

| 结果 | 数字 | 出处 |
|---|---|---|
| 连续解说，对 GPT-4o mini 的胜率 | StreamingVLM 无限模式 66.18%；基座 Qwen 分块 0.01%；LiveCC-7B 无限模式 1.82% | 表 1 |
| 连续解说，对 LiveCC-7B 的胜率 | 对其分块模式 87.81%，对其无限模式 99.12% | 表 1 |
| 短片段解说 LiveSports-3K CC | 对 LLaVA-Video-72B、GPT-4o、Gemini、LiveCC 的胜率 44%～56% | 表 1 |
| 视频问答（未做问答专项微调） | MVBench +1.82，Video-MME 持平，LongVideoBench +4.30，OVOBench Realtime +5.96 | 表 3 |
| 效率 | 每 token 延迟约 50 ms 且平稳；单张 H100 最高 8 FPS 视频输入；连续解说三小时以上 | 图 7、结论 |
| 长时间稳定性 | 两小时视频按 20% 切五段，后段胜率不下降，接近重叠滑窗 | 附录图 8 |

消融实验把训练和推理的作用分开测了：同一份权重只换位置规则，胜率从 25.09% 到 66.18%（表 4）；换成 ReKV 淘汰直接归零（表 2）；推理时比训练多留缓存反而掉分（表 5）；同样数据换成重叠切片才有明显提升（表 7）。这些放在下篇细读。

## 五、读这些数字要注意什么

- **解说胜率是两两偏好投票。** 评测集 20 场比赛、平均 2.12 小时，切成 100 秒、至少 200 个词的片段，由 GPT-5 参照真实解说在两份输出之间投票。它衡量解说偏好，不是逐帧事件识别准确率，也覆盖不到大段静默。表头写 GPT-4o，正文和图 1 写的是 GPT-4o mini，而且 GPT-4o mini 只能按分块模式评测。
- **延迟只算生成阶段。** 作者的性能脚本按"生成耗时 ÷ 解码 token 数"算每 token 延迟，视频读取、输入处理、历史 KV 整理单独计时，所以不是从画面变化到看到正确解说的端到端延迟。
- **8 FPS 是视频输入速率**，不能换算成 8 路并发。论文没有测多路并发、吞吐、单位成本，比较的是不同的上下文处理算法，不是和 vLLM、SGLang 比服务性能。
- **长时间稳定不等于能回忆远处的细节。** 图 8 能支持"两小时里解说质量不掉"，但没测"几小时前某一帧的细节还答不答得出"，按窗口规则这本来也不在设计范围里。
- **VQA 的提升是在普通推理路径下测的。** 公开的问答评测走 Transformers 常规生成，没有用流式缓存和连续 RoPE；"outperforms the base on all tasks"实际是三项上升、一项持平。官方仓库里有人问过提升来自权重还是推理架构，截至 2026-12-19 作者没有回复。
- **作者自己也说明了局限**：附录的演示是连续推理约 100 分钟后的解说，剪掉了长停顿和广告；因为基座模型规模不大，偶尔会有幻觉。

## 六、我读论文时的六个疑问

读的过程中，问题是一个接一个冒出来的，每个都建立在上一个的回答上。下面是六个疑问、一句话的回答，以及展开的位置：

1. **一个"训练—推理一体的框架"，怎么和 vLLM、SGLang 共用？是要替代它们吗？性能能达到吗？还是只在小众场景胜出？**——共用，不替代。它是训练方法加推理规则，和推理引擎不在一层，交集在 KV cache 和注意力；单路长视频的持续推理优势明确，并发吞吐没证据；价值不限于小众场景。见[上篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)。
2. **vLLM 本身已经能流式输入，vLLM-Omni 也有 Qwen3-Omni 的流式视频接口，那还差哪些？社区在推进什么？一般用户用 vLLM-Omni 够不够？**——先把流式视频分成持续输入、增量推理、主动感知、长期运行与记忆四个层次，支持第一层不等于具备后三层；vLLM 核心缺的是活跃会话里淘汰 KV 和位置修正，vLLM-Omni 里 MiniCPM-o 4.5 机制上最接近，JoyAI 在主动感知和记忆上走得最远；大部分验证选对模型就够。见[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)第一至七节、第十三节。
3. **这四个层次，落到服务器、推理框架、编码阶段、推理阶段、KV cache 管理上，到底各改什么？vLLM-Omni 是不是每个模型都要单独适配？vLLM 核心的持续输入包括多模态吗？**——能力和系统模块是两个维度，交叉成一张矩阵；难点集中在长期请求的状态管理、按模态淘汰 KV、淘汰后位置编码的正确性；vLLM 核心支持追加多模态特征，vLLM-Omni 按模型架构和交互方式各写插件。见[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)第八至十二节。
4. **表 3 说没做问答微调也提升了问答，这是推理框架加基础模型开箱即用的能力吗？是不是视频任务都该用它？KV cache、注意力、RoPE 在哪个层面确定？**——不是。提升来自微调后的权重，公开评测走普通推理路径；不是所有视频任务都受益；四个层面共同决定，架构定规则、训练学参数、引擎管执行、配置选策略。见[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)第一节。
5. **我一直以为微调只改少量权重，推理框架、注意力、KV cache 都不变，那它凭什么能"优化"？**——注意力公式没变，算出来的结果变了；StreamingVLM 冻结视觉、对语言模型整体做 SFT，不是少量权重；16 秒窗口、按模态淘汰、连续 RoPE 都在推理代码里，单靠权重拿不到。见[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)第二节。
6. **照这么说推理框架、权重、注意力都相关，那我在训练框架里微调好的模型，怎样在 vLLM 或 SGLang 里同等生效？**——只改权重、数据、损失的微调可以直接迁移；部署时还要执行的新逻辑必须在引擎里重新实现；验收分输入一致、概率一致、收益一致三层。见[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)第三节。

## 七、总的结论

**这篇论文真正的贡献**，不在于某一个缓存技巧——attention sink 来自 StreamingLLM，位置连续的想法也有 YaRN、LongRoPE 在前——而在于把"sink + 滑动窗口 + 连续位置"搬到跨模态的逐秒流式场景里，并且**在设计训练时就把推理时的约束考虑进去**：训练构造的上下文形状，就是推理时会出现的形状。它提出的是一种有状态、持续运行的多模态推理方式，以及让模型适应这种方式的训练方法。

**它让我重新理解了"模型能力"这个词。** 我现在把它拆成三个问题：

1. **模型学会了什么**——取决于训练数据、训练目标、模型结构和参数更新，存在权重里，可以带走；
2. **模型运行时能看到什么**——取决于输入组织、注意力、位置编码和历史状态管理，存在推理代码里，换引擎要重写；
3. **模型最终以什么方式工作**——还取决于推理引擎、调度机制、服务接口和上层应用。

普通的微调只改第一项：权重 θ 变成 θ′，计算过程 F 不变。StreamingVLM 同时改了两项：θ 变成 θ′，F 变成带状态的 F_stream，每一步都要决定哪些历史留下、给它们什么位置。连续解说这个能力，一半在 θ′ 里，一半在 F_stream 里，而且两半是一起设计出来的。这和我之前记的[模型与执行框架协同设计](../wiki/concepts/model-harness-codesign.md)是同一个道理，只是从 harness 往里推了一层，推到了训练与推理之间（Training–Inference Co-design）。

**回到 Skydive。** 我的判断是整体都有修改——就算微调了，整体也都应该有变化。StreamingVLM 不能拿来反推 Skydive 的实现（一个是连续解说，一个是边看边执行动作），但它给了这个判断依据：同一份权重只换运行规则，效果可以差四十个百分点，所以"同一个 Terra、反应快 17 倍"不需要新权重来解释；反过来，权重一旦为某种运行方式训练过，就离不开那套运行方式，这和 Skydive 不开放换模型是一致的。推理栈和交互软件一定改了，这有官方说法；权重是否也动过，公开资料分不出来，即使动过，学的东西也很可能是"适应新的运行时"，而不是"变得更聪明"。

**落到我自己的工作**：做企业视频模型微调，目标是提高问答准确率，就把功夫放在数据、训练目标和权重上，保留标准架构和标准推理路径，好继续享受 vLLM、SGLang 的 kernel、量化和并发优化；业务真的要求长时间连续运行，才去动运行时，而一旦动了，就要把训练时的上下文格式和推理时的淘汰规则当成一个设计来做。

## 相关

- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（上）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（下）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)
- [论文阅读：Thinking in Streaming Video（上）](2026-12-20-Thinking-in-Streaming-Video（上）.md)：接着读的 ThinkStream，把"持续地看"推进到"持续地想"
- [Computer Use 与 Browser Use 系列 10：从轮询到流式](../Notes/AI/computer-use/Computer-Use与Browser-Use系列10：从轮询到流式.md)
- [模型与执行框架协同设计（model-harness-codesign）](../wiki/concepts/model-harness-codesign.md)

## 参考

- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（arXiv 2510.09608v2）
- [mit-han-lab/streaming-vlm](https://github.com/mit-han-lab/streaming-vlm)（官方代码）
- [mit-han-lab/StreamingVLM](https://huggingface.co/mit-han-lab/StreamingVLM)（发布的权重）
- [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453)（StreamingLLM，attention sink 的出处）
- [Meet Skydive](https://openai.com/index/meet-skydive/)（OpenAI）
- [GPT-6.1 Terra 系统卡 Skydive 附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)（OpenAI Deployment Safety Hub）
