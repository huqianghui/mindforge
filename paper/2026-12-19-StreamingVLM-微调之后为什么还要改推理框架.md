---
title: 论文阅读：StreamingVLM——微调之后为什么还要改推理框架
created: 2026-12-19
tags:
  - paper
  - streaming-vlm
  - video-understanding
  - kv-cache
  - rope
  - sft
  - vllm
  - sglang
  - training-inference-codesign
description: StreamingVLM 在 Qwen2.5-VL-7B 上做两阶段 SFT，推理时只保留开头 512 个文字 token、最近 512 个文字 token 和最近 16 秒画面，淘汰后用连续 3D RoPE 重排位置；训练用 24 秒、重叠 12 秒的短片段，模仿推理时这种残缺的上下文。它的 VQA 提升来自权重，公开评测走的是普通推理路径；连续解说的质量还取决于推理规则，只换位置规则胜率就从 25.09% 升到 66.18%，换成 ReKV 淘汰直接归零，推理时比训练多留缓存反而掉分。换到 vLLM 或 SGLang 时，权重里的能力可以直接带走，按模态淘汰、位置重排和长期会话要在引擎里重新实现，社区方案截至 2026-12-19 仍未合入。
status: 已读全文
---

# 论文阅读：StreamingVLM——微调之后为什么还要改推理框架

写[系列十](../Notes/AI/computer-use/Computer-Use与Browser-Use系列十：从轮询到流式.md)时我留了一个问题没想清楚：OpenAI 说 Skydive 和旧的截图式 computer use 用的是同一个 GPT-6.1 Terra，从屏幕出现新信息到点击的反应却快了十几倍，官方的解释只有一句——

> We optimized our inference stack to stream real-time audio and images to the model as fast as possible, and we rebuilt the software that connects the model to your computer with an emphasis on speed and real-time control.

同一个模型，换一套运行方式，用起来就是另一种东西。模型本身、推理服务、交互架构各动了多少，Skydive 闭源，看不到。[StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（MIT 与 NVIDIA，Ruyi Xu、Guangxuan Xiao 等，v2）正好是一个能一路查到训练代码、权重和推理代码的公开案例：拿现成的 Qwen2.5-VL-7B-Instruct，让它对平均两个多小时的体育比赛逐秒解说，单张 H100 上稳定实时。

我读之前对微调的理解是"只改少量权重，推理框架、注意力、KV cache 都不变"。读完发现，这句话拆开来几乎每一条都不成立：语言模型整体都在更新，不是少量权重；推理代码被换掉了一大块；KV cache 改成按模态淘汰、淘汰后重排位置。只有注意力的公式没变，变的是它能看到哪些 token。

## 一、三种现成做法为什么都不行

论文的图 1 把对无限视频流的处理分成三种：

- **完整注意力**：历史一直留着，计算按长度平方增长，显存无界。看两到五分钟视频就超出训练长度，延迟也跟不上。
- **不重叠的滑动窗口**：显存有界，但每个窗口从头开始，解说前后接不上；窗口开大一点，窗口后半段的延迟又冲过实时线。
- **重叠的滑动窗口**：每次把最近一段重新算一遍，连贯了，但大量重复计算，延迟高。

而且问题不只在推理方式。基座 Qwen2.5-VL 本身就不会"跨轮接着说"：在论文的 Inf-Streams-Eval 上，按 100 秒分块跑，它对 GPT-4o mini 的解说胜率是 0.01%（表 1）。所以这篇论文要同时改两件事——让模型会做这件事，以及让它能一直做下去。

## 二、推理时：模型此刻还能看到什么

StreamingVLM 的推理只保留三段 KV：

1. **开头的 512 个文字 token**（attention sink，包括系统提示和最早的文字）；
2. **最近的 512 个文字 token**，也就是最近说过的解说；
3. **最近 16 秒的视觉 token**。

新一秒画面进来时，最先淘汰的是旧画面；文字超出预算才淘汰早期文字。被留下来的 token 不重新计算，直接复用之前的 KV，所以每秒只要处理新进来的那一秒。

淘汰之后还有一个麻烦：位置编号。如果按原样往上数，跑几个小时后位置编号会远远超出训练见过的范围。作者的做法叫 **Contiguous RoPE**：每次淘汰后，把后面 token 的位置左移，和最后一个保留的 token 首尾相接，视频再长，有效位置也停在一个固定范围里。Qwen-VL 的视觉 token 用三维位置（时间、高、宽），所以这里做的是三维版本的连续重排。

![StreamingVLM 推理时的缓存窗口：绿色为 attention sink，黄色为视觉 token，蓝色为历史文字，红色为当前文字，灰色为已淘汰；格子里的数字是重排后的 RoPE 位置|900](../asset/streamingvlm-paper-fig3-inference-2026-12-19.png)

*图：论文图 3（Xu et al., 2026，CC BY 4.0）。注意第 2～4 轮：灰色格子被淘汰后，后面格子的编号仍然连续。*

这套规则意味着什么，用一个假设的例子看最直观。比赛第 60 分钟，蓝队 7 号吃到一张黄牌，解说只在这一刻提了一句。按每秒 4 个文字 token 的示意语速，最近 512 个文字 token 大约覆盖 128 秒：

![黄牌发生后，16 秒画面窗口和 512 token 解说窗口随时间推移：出牌画面 16 秒后移出，黄牌那句解说要到约 128 秒后才移出|900](../asset/streamingvlm-yellow-card-memory-2026-12-19.webp)

*图：示意动画，比赛情节和语速都是教学假设，真实窗口按 token 数而不是秒数移动。*

出牌 16 秒后，那一帧画面就不在了；黄牌这件事只靠那句解说文字留在上下文里。四十秒后 7 号再次出现在镜头里，模型能不能说出"他已经有一张黄牌了"，取决于两件事：当时有没有把黄牌说出来，以及那句话还在不在文字窗口里。两分钟后，那句话也被挤出窗口，除非它落在开头的 512 个 token 里，否则就彻底没了。

所以这里说的"长期记忆"，其实是**文字形式的记忆**：画面只保留十几秒，更早的事只剩模型自己说过的话。

## 三、训练时：让模型提前习惯这种残缺

推理时模型看到的上下文是这样拼起来的：一段开头文字、一段最近的解说、最近十几秒画面和文字交替。普通 VLM 训练时见的是"一整段视频放前面、问题和回答放后面"，两者差得很远。直接在原始 Qwen 上套推理规则，模型面对的是一种它没见过的输入。

作者的训练方法是去近似推理时的上下文，而不是逐步重演每一次淘汰：

- 把长视频切成 **24 秒的片段，相邻片段重叠 12 秒**；
- 片段内画面和文字**每秒交替**，而不是常见的视觉 token 全放在前面；
- 这一秒没有解说，就放一个 `...` 占位，保持交替格式——模型由此学会什么时候开口、什么时候不说话；
- 损失只算在文字位置上；
- 片段之前的全部解说作为"历史文字"，只取**开头 512 个 token 和最后 512 个 token**，和推理时的两段文字窗口对应；
- 片段内用完整注意力、原生 RoPE，训练代价和普通短视频 SFT 差不多。

![左：推理时的注意力图；中：重叠切片的四个训练样本；右：把四个样本拼起来后的训练注意力图，与左图形状接近|900](../asset/streamingvlm-paper-fig4-training-2026-12-19.png)

*图：论文图 4（Xu et al., 2026，CC BY 4.0）。把左右两张注意力图对照着看，才能明白作者说的 unified 是什么：训练时构造的上下文形状，就是推理时会出现的形状。*

数据部分：五种运动共 2,449 场比赛，WhisperX 转写出 6,000 多小时的解说；用 GPT-5 逐句判断保留、修改还是删除（46.32% 保留，37.89% 修改，15.79% 删除）。第一阶段用自建的 525K 样本加 LiveCC 的 Live-WhisperX-526K；第二阶段用 14,786 条精选的"实时动作解说"片段做退火。总计算量约 128 H100·天。

还有一处纠正了我的预设。看[公开的训练入口](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/train.py#L71-L82)，作者冻结的只是视觉编码器，没有 LoRA，语言模型整体参与训练。SFT 这个词只说明是监督训练，不说明更新了多少参数——这次是冻结视觉、语言侧大规模更新。

## 四、表 3 的分数来自权重，不来自推理框架

论文里最容易被误读的一句是：

> even without any VQA SFT, StreamingVLM outperforms the base on all tasks, showing that our SFT improves general visual ability.

| 基准 | Qwen2.5-VL-7B-Instruct | StreamingVLM | 变化 |
|---|---:|---:|---:|
| MVBench | 67.34 | 69.16 | +1.82 |
| Video-MME（无字幕） | 65.10 | 65.10 | 持平 |
| LongVideoBench | 54.70 | 59.00 | +4.30 |
| OVOBench Realtime | 56.00 | 61.96 | +5.96 |

先看数字本身：三项上升、一项持平，"all tasks"说过了一点。"without any VQA SFT"排除的只是专门的问答微调，作者在前面已经做了一百多万条样本的解说 SFT。

更关键的是这些分数在什么推理方式下得到。作者公开的 VQA 评测脚本用 VLMEvalKit 加载 StreamingVLM 的权重，按每秒 1 帧或 64 帧采样，走 Transformers 常规的 `generate`；OVOBench 的脚本把视频截到提问时刻，再把画面和问题一起送进去，给候选答案打分。这两条路径里都没有逐秒推理、16 秒视觉窗口、文字 sink 或连续 RoPE。仓库里有人问过[完全相同的问题](https://github.com/mit-han-lab/streaming-vlm/issues/15)：VQA 的提升是来自 SFT 改变了权重，还是来自流式推理架构？截至 2026-12-19，作者没有回复。

所以按公开代码，表 3 对应的是"**新权重 + 普通推理**"。VQA 的提升可以理解为解说训练带来的能力迁移：逐秒对齐的解说是很密的时间监督，动作的起止、先后、状态变化都被反复标注过。视觉编码器是冻结的，所以变强的不是编码器本身，而是语言模型利用视觉特征、建立时间关系的那部分。

这种迁移也不是做了解说训练就自动有的。表 6 里只加 Live-WhisperX-526K 那一步，MVBench 掉了 3.63，Video-MME 掉了 3.00；换上自建的重叠切片数据后才涨回来。数据质量和组织方式比"做没做解说训练"重要得多。

## 五、推理规则本身也决定质量

如果说表 3 显示了权重的作用，下面几组消融显示的是另一面：**同一份权重，推理规则一变，结果差得很远。**

| 实验 | 固定不变的 | 改变的 | 结果（对 GPT-4o mini 解说胜率） |
|---|---|---|---|
| 表 4 | 同一训练结果 | 持续推理下的位置规则 | 原生 RoPE 25.09%；连续 RoPE 66.18%；原生 RoPE 每 100 秒重新分段 63.23% |
| 表 2 | 同一份微调权重 | KV 淘汰策略 | 换成 ReKV 0.00%（常常不输出）；作者的策略 66.18% |
| 表 5 左（篮球子集） | 训练时文字窗口 512 + 512 | 推理时的文字窗口 | 推理也用 512 + 512 为 73.64%；加倍到 1024 + 1024 为 71.43%；训练和推理都不淘汰为 60.41% |
| 表 5 右 | 同一训练结果 | 视觉窗口长度 | 0 秒 52.90%；16 秒 66.18%；32 秒 65.49% |
| 表 7 | 同一套训练数据 | 切片是否重叠 | 不重叠 62.51%，重叠 66.18%；OVOBench 59.20 → 61.96，Video-MME 65.50 → 65.10 |

几处值得细看：

**位置规则的作用主要是防止崩掉。** 原生 RoPE 持续跑，位置编号很快超出训练范围，胜率掉到 25%。但和"原生 RoPE + 每 100 秒重来一次"相比，连续 RoPE 只高 2.95 个百分点。它的价值是让模型不用定期清空上下文，也不会在长时间运行中退化。

**专门训练过的模型对上下文格式很敏感。** ReKV 是一个不需要训练的流式方法，套在原始 Qwen 上还能用，套在 StreamingVLM 上直接归零。作者的解释是 ReKV 的淘汰方式打乱了模型训练时习惯的上下文格式。这不能说明 ReKV 不好，只能说明训练过的模型和推理规则绑在了一起。

**缓存不是留得越多越好。** 推理时把文字窗口加倍，比训练时多给模型看历史，胜率反而从 73.64% 降到 71.43%。附录表 8 里训练和推理同时把 sink 加到 1024，胜率是 74.82%，比 512 略高。掉分的原因是训练和推理不一致，而不是缓存大小本身。

**重叠切片的收益集中在实时感知上。** 同样的数据，重叠切片让解说胜率和 OVOBench Realtime 都明显上升，但 Video-MME 还略降了 0.4。不同任务的变化方向不一致，论文也没有重复实验来判断这些小幅变化是否显著。

读这些数字时还要清楚它们量的是什么。解说胜率的做法是：把比赛切成 100 秒、至少 200 个词的片段，由 GPT-5 参照真实解说在两份输出之间投票。它衡量的是解说偏好，不是逐帧事件识别的准确率，也覆盖不到大段静默的时候。"单张 H100 最高 8 FPS"指的是视频输入速率，图 7 的纵轴是每生成一个 token 的延迟，不能直接换算成并发路数或从画面变化到响应的时间。附录图 8 显示两小时里前后五段的解说质量基本持平，能支持"长时间稳定"，但没测"几小时前某一帧的细节还能不能答出来"——按第二节的窗口规则，这本来也不在它的设计范围里。

## 六、换到 vLLM / SGLang：什么能带走，什么要重做

回到我真正关心的问题：在训练框架里微调好一个模型，怎么让它在 vLLM 或 SGLang 里同样生效？

![StreamingVLM 的能力分成三块：左边装进权重文件，可以直接加载；中间是两边必须一致的输入约定；右边是运行时每一步都要执行的淘汰、位置重排和长期会话|900](../asset/streamingvlm-weights-vs-runtime-2026-12-19.svg)

我用来区分的原则是：**训练时新增的逻辑，如果只影响模型怎么学，训练完就留在训练框架里；如果部署时还要执行，就必须确认目标引擎能表达并执行它。**

**权重这一侧基本不用担心。** StreamingVLM 发布的 [config.json](https://huggingface.co/mit-han-lab/StreamingVLM/blob/main/config.json) 仍是标准的 Qwen2.5-VL 架构，连 `use_sliding_window` 都是 false——论文里的窗口不是靠打开一个配置开关实现的。vLLM 和 SGLang 加载 Qwen2.5-VL 时会把 `q_proj`、`k_proj`、`v_proj` 合并成一个 `qkv_proj` 做融合矩阵乘，靠的是固定的权重映射，所以哪怕微调改了全部 Q、K、V，换引擎也照样加载。重叠切片、`...` 占位、只算文字位置的损失，这些都只影响模型怎么学，部署时不用移植。用 LoRA 训练的话，要跨引擎部署我会先合并成完整权重再发；尤其是动了视觉塔的 LoRA，各引擎的支持程度不一样，动态加载容易踩坑。

**中间那层输入约定最容易被忽略。** chat template、抽帧 FPS、分辨率与像素预算、每帧视觉 token 数、M-RoPE 的时间坐标，训练框架和推理引擎只要有一处不一致，权重完全正确也会答偏。

**运行时这一侧是真正要重写的。** 作者的推理入口在加载权重之后调用一个[转换函数](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/qwen2_5/patch_model.py#L18-L40)，在运行时替换了生成、前向、每层注意力、视觉编码和位置计算等十来处方法，另有一个专门的函数负责[选取保留哪些历史 KV](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/inference.py#L69-L172)。所谓 inference framework，实际上是在 Transformers 上做的一层运行时扩展：模型结构和 FlashAttention 算子都没换，换的是数据流和状态管理。这些规则装不进 safetensors。只加载权重，vLLM 不会自动把视觉历史限在 16 秒，不会只留 512 个文字 token，也不会重排位置。位置重排还牵涉缓存格式：作者的注意力代码有两种模式，常规的 append 模式先旋转再写缓存，用于重排位置的 shrink 模式则[先把旋转前的 K 写进缓存，再按重排后的位置对整段旋转](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/qwen2_5/language_forward.py#L187-L200)。通用引擎缓存的通常是已经旋转过的 K，要重排就得改写每个留下来的 token 的缓存。

换引擎后的验收，我会按三层来做：

1. **输入一致**：同一段视频在参考实现（训练框架里的 Transformers）和目标引擎里，采样帧数、分辨率、视觉 token 数、位置编号是否相同。
2. **概率一致**：BF16、不量化、温度设为 0，同一道选择题的候选答案概率在几个后端之间是否接近。某个后端偏得离谱，多半是 LoRA 没加载到目标层、模板不同或位置编号不同。
3. **收益一致**：基座和微调模型在每个引擎上各跑一遍业务评测集，看"微调带来的提升"是否保留，而不只是看微调模型的绝对分数。

对 StreamingVLM 来说，第 3 层能验证的只是表 3 那类离线问答能力；连续解说的效果要等运行时规则也移植过去之后才谈得上验收。

## 七、社区做到了哪一步

以下状态截至 2026-12-19 查阅，没有实际安装运行。

vLLM 核心已经有流式输入会话：一个长期存活的请求分块接收输入，原本是为实时音频接口做的。缺的是会话跑几个小时之后的显存管理。vLLM 的 [Bounded-memory video sessions RFC](https://github.com/vllm-project/vllm/issues/51948) 明确说自己是 StreamingVLM 在服务端的改编，但做了不同的取舍：

- 固定保留任务指令，保留最近 N 帧和模型生成的文字，**在会话不中断的情况下就地释放最旧帧的 KV block**；
- **留下的 token 不重排位置**，允许位置序列中间有空缺。理由是重排要改写每个留下 token 的缓存，代价高，正确性也不显然；
- 位置编号快到训练上限时做一次"整合"：把留下的窗口从位置 0 重新 prefill 一遍，视觉特征从编码器缓存取，不重跑视觉塔；
- 不改注意力 kernel，不改模型，并且声明**不需要专门的流式微调**。

RFC 给的实测（单张 H100，行车记录仪逐帧描述，8 帧窗口）里，流式会话的首 token 延迟是 32 ms，每帧都重发窗口的做法是 57 ms；但每帧完整回复的延迟只从 0.322 秒降到 0.315 秒。prefill 省了九成多，总时间几乎没变，因为每帧还要解码三十多个 token，大头在解码。拆出来的几个实现 PR（[活跃请求的 KV block 区间淘汰](https://github.com/vllm-project/vllm/pull/53871)、[有界会话的保留与整合](https://github.com/vllm-project/vllm/pull/53876)、[持续视频会话 API](https://github.com/vllm-project/vllm/pull/53879)）都还没有合入。

这里和论文的立场有一处明显的分歧。论文的核心论点是训练与推理要对齐，表 2 里换一种淘汰方式，专门训练过的模型直接归零；RFC 则说机制本身不要求专门微调，准确率只在自己构造的计数任务和事故视频描述上验证过，作者也承认没有对口的公开基准。我的理解是两者说的不是同一件事：RFC 说的是"机制能在兼容的模型上跑起来"，论文说的是"想让输出质量稳定，模型得在同样形状的上下文里训练过"。一个按论文方式训练过的模型，放到"不重排位置、定期整合"的规则下效果如何，目前没有人测过。

vLLM-Omni 那边，MiniCPM-o 4.5 的双工路径已经[合入了块对齐的 KV 滑动窗口和原地 Re-RoPE](https://github.com/vllm-project/vllm-omni/pull/7821)，机制上最接近 StreamingVLM。但这是针对这一个模型的专门适配，不能把同样的参数传给任意 Qwen-VL 就得到相同的能力。原版 StreamingVLM 的完整推理策略，我没有在这两个项目里找到原生集成。

## 八、回到 Skydive：能确认的和猜的

能确认的：Skydive 和旧版 computer use 用的是同一个名字的模型 GPT-6.1 Terra；OpenAI 优化了推理栈，把实时音频和图像尽快流给模型；连接模型和电脑的软件重建了。没有公开的：Skydive 有没有为流式单独做后训练、和 API 里的 Terra 是否逐参数相同、视觉缓存怎么淘汰、位置怎么管理。

StreamingVLM 不能拿来反推 Skydive 的实现。它做的是连续解说，Skydive 要在画面不断变化时执行动作，后者还有一个前者完全不涉及的问题：模型看到第 t 帧决定点击，点击落下时屏幕已经变了。但这篇论文让我对"同一个模型"这句话的理解变了，以下是推测：

- **权重不变，也足以换来完全不同的体验。** 表 4 里同一份权重只换位置规则，解说胜率就差了四十个百分点。"同一个 Terra、反应快 17 倍"本身不需要新权重来解释。
- **反过来，权重一旦为某种运行方式训练过，就离不开那套运行方式。** 表 2 里换一种淘汰策略就归零。这和 Skydive 不开放换模型是一致的：别家模型没在这种上下文形状下训练过，服务层改得再好也接不上。
- 所以我仍然倾向于"整体都有修改"的判断：推理栈和交互软件一定改了，权重是否也动过，公开资料分不出来。论文给我的启发是，即使权重动了，它学的东西也很可能是"适应新的运行时"，而不是"变得更聪明"——就像 StreamingVLM 的 SFT，主要教会模型在残缺的历史里接着说。

## 九、模型能力有多少在权重里

读完这篇，我把"模型能力"拆成三个问题：

1. **模型学会了什么**——由训练数据、训练目标和参数更新决定，存在权重里，可以带走；
2. **模型运行时能看到什么**——由 KV 保留、位置编号、输入组织决定，存在推理代码里，换引擎要重写；
3. **模型最终以什么方式工作**——由推理引擎、会话管理、服务接口和上层应用决定。

普通的微调只改第一项：θ 变成 θ′，计算过程 F 不变。StreamingVLM 同时改了两项：θ 变成 θ′，F 变成带状态的 F_stream，每一步都要决定哪些历史留下、给它们什么位置。这篇论文最核心的贡献，是设计第一个变化时就把第二个变化的约束考虑进去。这和我之前记的[模型与执行框架协同设计](../wiki/concepts/model-harness-codesign.md)是同一个道理，只是从 harness 往里推了一层，推到了训练与推理之间。

落到我自己做企业视频模型微调时的判断：如果目标是提高视频问答的准确率，就把功夫放在数据、训练目标和权重上，保留标准架构和标准推理路径，这样 vLLM、SGLang 后续的 kernel、量化、并发优化都能直接享受到；只有业务真的要求长时间连续运行，才去动运行时，而一旦动了，就要把训练时的上下文格式和推理时的淘汰规则当成一个设计来做，不能各改各的。

## 相关

- [Computer Use 与 Browser Use 系列十：从轮询到流式](../Notes/AI/computer-use/Computer-Use与Browser-Use系列十：从轮询到流式.md)
- [模型与执行框架协同设计（model-harness-codesign）](../wiki/concepts/model-harness-codesign.md)

## 参考

- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（arXiv 2510.09608v2）
- [mit-han-lab/streaming-vlm](https://github.com/mit-han-lab/streaming-vlm)（官方代码，文中链接固定在提交 a940d8c）
- [mit-han-lab/StreamingVLM](https://huggingface.co/mit-han-lab/StreamingVLM)（发布的权重）
- [Clarification on Inference Strategy for VQA Benchmarks](https://github.com/mit-han-lab/streaming-vlm/issues/15)（官方仓库提问，作者未回复）
- [Bounded-memory video sessions — KV retention for long-running streaming-input requests](https://github.com/vllm-project/vllm/issues/51948)（vLLM RFC）
- [Zero-copy block-aligned KV sliding window with in-place Re-RoPE for MiniCPM-o](https://github.com/vllm-project/vllm-omni/pull/7821)（vLLM-Omni）
- [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453)（StreamingLLM，attention sink 的出处）
- [Meet Skydive](https://openai.com/index/meet-skydive/)（OpenAI）
- [GPT-6.1 Terra 系统卡 Skydive 附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)（OpenAI Deployment Safety Hub）
