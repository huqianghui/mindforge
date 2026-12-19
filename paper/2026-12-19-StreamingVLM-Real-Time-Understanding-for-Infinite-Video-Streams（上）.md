---
title: 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（上）
created: 2026-12-19
tags:
  - paper
  - streaming-vlm
  - video-understanding
  - kv-cache
  - rope
  - vllm
  - sglang
  - training-inference-codesign
description: StreamingVLM 自称 unified training–inference framework，但它和 vLLM、SGLang 不在同一层。它是一套配套的训练方法加推理规则，推理时只保留开头 512 个文字 token、最近 512 个文字 token 和最近 16 秒画面，淘汰后用连续 3D RoPE 重排位置；训练用 24 秒、重叠 12 秒的短片段模仿这种残缺的上下文。它不替代推理引擎，而是要成为引擎里的一种推理模式。直接放进 vLLM 不够，前缀缓存复用不了滑动窗口，缓存里已旋转的 Key 也没法直接改位置。性能上，它在单路长视频的持续推理上优势明确，并发和吞吐论文没有给证据；vLLM 社区的改编原型里 prefill 省了九成多，每帧总延迟只降 2.2%。
status: 已读全文
---

# 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（上）

> 本系列共三篇，按我读这篇论文时依次冒出来的问题展开。上篇（本篇）：这个训练推理一体框架和 vLLM、SGLang 是什么关系；[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)：流式视频的四个层次各落在哪些模块，vLLM 和 vLLM-Omni 还差什么；[下篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)：表 3 的分数从哪来、微调凭什么能优化、微调后的模型怎样在 vLLM 和 SGLang 里同等生效。

去读 [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（MIT 与 NVIDIA，v2），起因是[系列十](../Notes/AI/computer-use/Computer-Use与Browser-Use系列十：从轮询到流式.md)里留下的一个问题：OpenAI 说 Skydive 和旧的截图式 computer use 用的是同一个 GPT-6.1 Terra，反应却快了十几倍，官方只说"优化了推理栈、重建了连接模型和电脑的软件"。Skydive 闭源，StreamingVLM 是一个能查到训练代码、权重和推理代码的公开案例：拿现成的 Qwen2.5-VL-7B-Instruct，让它对平均两个多小时的体育比赛逐秒解说，单张 H100 上稳定实时。

摘要和结论里反复出现的一句话，是我读这篇论文的第一个卡点：

> We introduce StreamingVLM, a unified training–inference framework that brings real-time streaming perception to existing VLMs.

我们平时做推理用的是 SGLang 或 vLLM。那这个"训练—推理一体的框架"怎么和它们共用？还是要替代它们？它的性能能达到这些最热门的推理引擎的水平吗？还是说它只在实时视频流这个小众场景上胜出？

## 一、这里的 framework 和 vLLM 不是一层东西

先说结论：**已经在用 SGLang 或 vLLM，没有必要因为 StreamingVLM 去换推理引擎。它更适合作为一种新的推理能力，集成进这些引擎里。**

作者说的 framework，指的是一套配套的训练方法加推理算法，和我们说的 inference framework（推理引擎）处在不同的技术层次：

| 维度 | StreamingVLM | vLLM / SGLang |
|---|---|---|
| 核心目标 | 让模型持续理解实时视频 | 高效地运行和服务模型 |
| 主要优化对象 | 模型怎样利用历史信息 | GPU 怎样高效执行推理任务 |
| 训练 | 有专门的 SFT 策略 | 接收训练好的模型做推理 |
| KV cache | 决定哪些视觉和文字信息该留下 | 分配、存储、复用、回收 KV |
| 注意力 | 改变模型实际用到的上下文和位置编码 | 优化注意力的执行效率 |
| 并发调度 | 论文没有重点研究 | continuous batching 等核心能力 |
| 分布式推理 | 论文没有系统评估 | TP、PP、DP 等并行机制 |
| 性能目标 | 持续感知、低延迟、长时间稳定 | 吞吐、延迟、并发、GPU 利用率、成本 |

两者的交集恰好是 **KV cache 和注意力**。这也是为什么 StreamingVLM 既能和 vLLM 共存，又没法完全独立于引擎的底层实现——它要改的正是引擎管的那块。

## 二、它统一了什么：训练时就让模型习惯推理时的残缺

作者的出发点是训练和推理不一致。传统 VLM 训练时看的是一段有限长的视频，然后回答或描述；实时视频流里，模型要第 1 秒看画面、出解说，第 2 秒结合已有上下文接着说，一直说到第 7200 秒。这个过程里不可能无限保留历史。既然推理时必须不断丢掉历史，训练时就该让模型提前适应这种信息不全的环境。

### 推理：三段缓存，视觉和文字分开留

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

出牌 16 秒后那一帧画面就不在了，黄牌这件事只靠那句解说留在上下文里；两分钟后那句话也被挤出窗口，除非它落在开头的 512 个 token 里。所以论文标题里的 Infinite Video Streams，准确的意思是**能持续接收任意长的视频输入，但模型直接保留的上下文始终有限**。更早的信息可能借后续文字和隐藏状态间接传下去，论文没有证明它能准确回忆任意历史事件。

还有一个理论细节：保留下来的第 2 秒画面的 KV，计算时曾经受过第 1 秒的影响。所以直接复用它，和删掉第 1 秒后重新计算整个窗口，并不严格等价。作者靠训练和实验来验证这种近似在任务里是否够用。

### 训练：重叠的短片段，模仿推理时的上下文

- 把长视频切成 **24 秒的片段，相邻片段重叠 12 秒**；
- 片段内画面和文字**每秒交替**，而不是常见的视觉 token 全放在前面；
- 某一秒没有解说，就放一个 `...` 占位，保持交替格式，模型由此学会什么时候开口、什么时候不说；
- 损失只算在文字位置上；
- 片段之前的全部解说作为历史文字，只取**开头 512 个 token 和最后 512 个 token**，对应推理时的两段文字窗口；
- 片段内用完整注意力、原生 RoPE，训练代价和普通短视频 SFT 差不多，不需要逐步重演推理时的每一次淘汰。

![左：推理时的注意力图；中：重叠切片的四个训练样本；右：四个样本拼起来后的训练注意力图，形状与左图接近|900](../asset/streamingvlm-paper-fig4-training-2026-12-19.png)

*图：论文图 4（Xu et al., 2026，CC BY 4.0）。左右两张注意力图对照着看，就是作者说的 unified：训练时构造的上下文形状，就是推理时会出现的形状。*

数据是五种运动共 2,449 场比赛，WhisperX 转写出 6,000 多小时解说，用 GPT-5 逐句判断保留、修改还是删除；第一阶段用自建的 525K 样本加 LiveCC 的 Live-WhisperX-526K，第二阶段用 14,786 条精选的实时动作解说退火，总计算约 128 H100·天。

所以作者说的"统一"，是**训练与推理对齐**（Training–Inference Alignment）。它没有要求模型部署后继续训练，也没有提出一套取代现有训练集群和推理集群的通用基础设施。

## 三、为什么直接放进 vLLM 或 SGLang 还不够

### 前缀缓存复用不了滑动窗口

一个自然的想法是：用普通 vLLM 每秒请求一次，每次带最近 16 秒的视频，靠前缀缓存省掉重复计算。

把交错的文字先忽略，第 16 秒的请求是 `[P][V1][V2]…[V16]`，第 17 秒是 `[P][V2][V3]…[V17]`（P 是固定提示词，V 是每秒的视频）。从人的角度看，两次请求有 15 秒视频完全相同；但从前缀缓存的角度看，固定提示词之后的第一个视觉输入就变了。[vLLM 的 Automatic Prefix Caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) 依赖相同前缀匹配，前面的 token 一变，后面即使内容相同也不能直接复用。SGLang 的 RadixAttention 同样擅长共享前缀，打开 Session-Aware Radix Cache 也不会自动得到"视觉和文字分别淘汰"的机制。

StreamingVLM 要做的更具体：已经算好的 `[P][V1]…[V16]` 里淘汰 V1，保留并继续利用 `[P][V2]…[V16]`，只处理新增的 V17，同时还要留住穿插在视觉 token 之间的文字。

### 更棘手的是位置编码

假设淘汰前的序列和位置是这样，淘汰 V1、V2 之后，StreamingVLM 要把留下的位置重新排列：

| 阶段 | 序列与位置 |
|---|---|
| 淘汰前 | P:0　V1:1　V2:2　V3:3　T1:4　V4:5 |
| 淘汰 V1、V2 后 | P:0　V3:1　T1:2　V4:3　V5:4 |

问题在于，常规 Transformer 应用 RoPE 之后，缓存里的 Key 已经带着位置信息。所以只改下一帧的 position_ids 不够，**已经缓存的 Key 也要处理**。两边代码的计算顺序正好不同：

| 实现 | 关键计算顺序 |
|---|---|
| [SGLang 的 Qwen2 注意力](https://github.com/sgl-project/sglang/blob/main/python/sglang/srt/models/qwen2.py#L238-L245) | 算 Q、K → 应用 RoPE → 进入注意力和缓存 |
| [StreamingVLM 的 shrink 模式](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/qwen2_5/language_forward.py#L187-L200) | 算 Q、K → 把未旋转的 K 写进缓存 → 按重排后的位置对整段旋转 |

这是集成时真正要解决的底层问题。工程上可以缓存未旋转的 Key、对留下的 Key 重新旋转，或者换一种位置管理办法，但都要验证计算成本和模型质量。中篇会把已有的四条路线放在一起比。

### 能加载权重，不等于能无限推理

作者的参考实现是 PyTorch + Transformers + FlashAttention 2，加上自定义的流式生成、KV 管理和注意力。有意思的是，Hugging Face 上发布的 [StreamingVLM 配置](https://huggingface.co/mit-han-lab/StreamingVLM/blob/main/config.json)仍然声明标准架构 `Qwen2_5_VLForConditionalGeneration`，`use_sliding_window` 还是 false，而 vLLM 和 SGLang 都支持这个架构。但作者加载模型之后，还执行了一步关键的[转换](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/qwen2_5/patch_model.py#L18-L40)，在运行时替换了生成、前向、每层注意力、视觉编码和位置计算等方法。

所以要分开两件事：

- **vLLM 能不能加载 StreamingVLM 的权重？** 架构上兼容基础很好，值得测试。
- **加载之后能不能自动做到论文里的无限视频流推理？** 不能。作者在 Transformers 上加的运行时逻辑不会随权重带过去，要获得完整能力，引擎得有对应的支持。

至于引擎这边做到了哪一步：vLLM 社区 2026 年 8 月有一份 [Bounded-memory video sessions RFC](https://github.com/vllm-project/vllm/issues/51948)，明确说自己是"a serving-side adaptation of StreamingVLM"，要把有界缓存和持续视频流融进 vLLM 现有的调度器和 KV 管理里，拆出的几个 PR 截至 2026-12-19 都没合入。作者仓库里也有人问过[能否支持 vLLM 或 SGLang](https://github.com/mit-han-lab/streaming-vlm/issues/27)，仍未关闭。这些进展放到中篇细讲。

## 四、性能能不能达到 vLLM、SGLang 的水平

这个问题要拆成三个维度，答案各不相同。

### 单路长视频的持续推理：这是它最有说服力的优势

设视频总长对应 T 个 token，保留窗口为 W 个 token：

| 推理方法 | 注意力累计计算量的典型增长 | KV cache 空间 |
|---|---:|---:|
| 完整注意力 | O(T²) | O(T) |
| 每次重算完整滑动窗口 | 每次更新约 O(W²) | O(W) |
| StreamingVLM，复用历史 KV | O(TW) | O(W) |

窗口固定时，StreamingVLM 的累计计算随视频长度近似线性增长，单次更新的计算有界。这是算法层面的收益。成熟引擎能把矩阵计算、访存和调度做得非常高效，但只要上下文还是持续增长的完整注意力，计算量和 KV 占用照样增长；反过来，vLLM、SGLang 实现了同类流式缓存策略，也能拿到这份算法收益。

论文图 7 比较了四种方式：完整注意力延迟持续增长后显存不足；不重叠滑窗呈锯齿状，周期性冲过实时线；重叠滑窗从曲线上读大约 250–420 ms/token；StreamingVLM 大约 50 ms/token 且平稳（都是读图的近似值）。最终报告单张 H100 最高 **8 FPS 的视频输入**，连续解说三小时以上。

但看作者的[性能测试脚本](https://github.com/mit-han-lab/streaming-vlm/blob/main/streaming_vlm/eval/efficiency/efficiency_test.py#L69-L98)，每 token 延迟是"生成阶段耗时 ÷ 解码 token 数"，视频读取、输入处理、历史 KV 整理都单独计时。所以这条曲线**不能解释成从摄像头拍到事件、到用户看到正确解说的端到端延迟**；8 FPS 也不能换算成支持 8 路并发。

### 通用引擎的吞吐和并发：论文没有给证据

论文没有系统给出这些结果：一张 H100 能同时支持多少路视频流；8、16、32 路并发时的 P95 延迟；每张 GPU 的总输出 tokens/s；continuous batching 的收益；多卡张量并行效率；每小时视频的处理成本；GPU 利用率和显存碎片。作者比较的是不同的上下文处理算法，参考实现主要是 Transformers 和 FlashAttention。

所以**不能据此推断它在普通问答、通用多模态服务或高并发场景比 SGLang、vLLM 更快**。一个以研究验证为目标的参考实现，没有专门优化，也不该指望它全面达到成熟引擎的服务效率。

### 集成进 vLLM 之后能拿到多少

vLLM 那份 RFC 正好给了一组参考数据：H100 80GB、Cosmos3 Nano（BF16）、128 帧视频（2 FPS）、8 帧滑动窗口、每帧生成三十多个 token，比较"每次重发最近 8 帧"和"有状态的流式会话"：

| 指标 | 每次重发窗口 | 流式会话 | 变化 |
|---|---:|---:|---:|
| 首 token 延迟（prefill） | 57 ms | 32 ms | 降低约 44% |
| 每次 prefill 输入量 | 862 tokens | 约 25 tokens | 减少约 97% |
| 每帧完整回复延迟 | 0.322 s | 0.315 s | 降低约 2.2% |

这组数据最值得琢磨的是：**prefill 减少了 97%，最终延迟只降了 2.2%。** 一次完整推理的时间大致是视频处理、视觉编码、prefill、decode 和其他开销之和。StreamingVLM 类的方法省的是历史上下文的重复计算，如果 decode 已经占了大头，端到端延迟的收益就有限。反过来，在分辨率更高、窗口更长、输出更短、并发会话更多的情况下，这种优化可能释放出更多算力和显存，提升整体服务容量——这一点是我的推断，要靠压测确认。而且这组数据来自 Cosmos3 Nano 的 vLLM 改编原型，不能当成 MIT StreamingVLM 本身的成绩。

## 五、它是不是只在小众场景胜出

我的看法是分两层。

**第一层，模型能力可以迁移到别的视频理解任务。** 作者只做了流式解说的微调，没有用 VQA 专项数据，但几个通用视频问答基准也有提升（LongVideoBench +4.30、OVOBench Realtime +5.96，Video-MME 持平）。逐秒对齐画面和语言的训练，可能帮模型学到时间顺序、动作变化和连续事件之间的关系。这些分数到底来自权重还是推理方式，是下篇的第一个问题。

**第二层，推理算法可以迁移到别的持续输入场景。** StreamingVLM 研究的是一类越来越重要的负载：**一个长期存在的 AI 会话，持续接收新的外部信息，同时保持有限的计算和记忆开销。** 除了论文验证过的体育解说，下面是我按算法特点做的适用性判断：

| 应用场景 | 适用潜力 | 原因 |
|---|---|---|
| 体育直播解说 | 很高 | 论文直接验证过的场景 |
| 工业生产线视频分析 | 高 | 连续输入，需要及时感知动作变化 |
| 智能眼镜、第一视角助手 | 高 | 持续感知周边环境 |
| 机器人视觉感知 | 高 | 需要利用近期连续画面 |
| 实时屏幕理解 Agent | 高 | 桌面状态不断变化 |
| 长时间会议助手 | 有潜力 | 持续的视频、语音和文字输入 |
| 普通文档问答 | 较低 | 通常没有持续变化的视觉输入 |
| 常规企业 RAG | 较低 | 更依赖检索和精确证据 |
| 整部电影的历史细节检索 | 单用有局限 | 要找回已经移出窗口的原始信息 |

对企业应用，我觉得它很适合和另一类技术搭配：**StreamingVLM 负责实时感知，外部记忆系统负责长期历史。** 一条生产线连续运行 24 小时，模型不需要每次推理都把过去 24 小时的画面重新装进来，它持续看当前画面，把有价值的事件结构化写进事件库、时序库或知识图谱；有人问历史事件时，再通过检索和原始视频回放拿证据。这比单纯追求越来越大的上下文窗口，更符合大多数企业应用对成本和准确性的要求。

## 六、要接进已有的推理平台，我会怎么做

如果已经有 vLLM 或 SGLang 作为通用推理基础设施，要加上流式视频能力，有三条路线：

| 方案 | 做法 | 工程成本 | 能否拿到论文的完整能力 |
|---|---|---|---|
| A. 应用层模拟 | 每秒向现有引擎发送最近的视频窗口和历史文字 | 低 | 部分能力，有重复计算 |
| B. 独立 StreamingVLM 服务 | 保留现有推理集群，另外部署 MIT 参考实现 | 中 | 最接近论文原始实现 |
| C. 引擎原生集成 | 在 vLLM / SGLang 里实现流式会话、KV 淘汰和位置管理 | 高 | 有机会同时拿到算法和引擎优化的收益 |

做验证时先拿 A 和 B 对照；要做能规模化运营的实时视频平台，重点看 C，vLLM 已有的 RFC 能省掉很多从零设计的工作。比较时用同一张 GPU、同一份权重、同样的分辨率和采样帧率，看这几项：

| 测试指标 | 要回答的问题 |
|---|---|
| 事件到首 token 延迟 | 事件发生后，模型多久开始响应 |
| 事件到正确回应延迟 | 多久才能得到正确、完整的事件描述 |
| 持续 FPS | 连续跑两小时后还跟不跟得上视频输入 |
| 单卡并发路数 | 一张 GPU 能承载多少路实时视频 |
| 显存随时间变化 | 显存是否随时间持续增长 |
| 事件召回 / 精确率 | 是否漏报事件、是否描述错误 |
| 每视频小时成本 | 处理一小时视频的实际成本 |

其中我最关心的是这一个：**在满足指定的事件识别准确率和 P95 响应延迟的前提下，一张 GPU 最多能持续处理多少路实时视频？** 这个数比论文里的单路 8 FPS，更能决定一套企业视频 AI 方案有没有商业可行性。

## 七、回到我最初的问题

- **共用还是替代？** 共用。StreamingVLM 是"训练方法 + 推理规则"，不是推理引擎；它的推理规则最终要进到引擎的 KV 管理和注意力里。
- **性能能不能达到？** 单路长视频的持续推理，它的算法优势明确；通用服务的吞吐、并发、成本，论文没有给证据，参考实现也不是为此做的。
- **是不是只在小众场景胜出？** 不是。训练带来的能力能迁移到通用视频问答，"有状态、持续运行"的推理方式适用于所有持续输入的场景。

过去谈推理优化，关心的多半是"怎样让一张 GPU 每秒处理更多请求、生成更多 token"。StreamingVLM 关心的是另一个问题："一个 AI 会话要持续运行几个小时甚至几天时，该保留哪些信息、遗忘哪些信息，怎样让每次新增输入的计算成本保持稳定？"两个方向完全可以结合。我更看好这类算法最终成为 vLLM、SGLang 里的一种原生推理模式，就像今天在引擎里选择前缀缓存、滑动窗口注意力和投机解码一样，将来也会为长期运行的多模态会话选择专门的上下文管理策略。

读到这里，我很自然地想到下一个问题：vLLM 本身已经能流式输入了，vLLM-Omni 也有 Qwen3-Omni 的流式视频接口，那和 StreamingVLM 比到底还差什么？这是[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)要回答的。

## 相关

- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（下）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（下）.md)
- [Computer Use 与 Browser Use 系列十：从轮询到流式](../Notes/AI/computer-use/Computer-Use与Browser-Use系列十：从轮询到流式.md)

## 参考

- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（arXiv 2510.09608v2）
- [mit-han-lab/streaming-vlm](https://github.com/mit-han-lab/streaming-vlm)（官方代码，文中链接固定在提交 a940d8c）
- [mit-han-lab/StreamingVLM](https://huggingface.co/mit-han-lab/StreamingVLM)（发布的权重）
- [Bounded-memory video sessions — KV retention for long-running streaming-input requests](https://github.com/vllm-project/vllm/issues/51948)（vLLM RFC）
- [vLLM Automatic Prefix Caching](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/)
- [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453)（StreamingLLM，attention sink 的出处）
