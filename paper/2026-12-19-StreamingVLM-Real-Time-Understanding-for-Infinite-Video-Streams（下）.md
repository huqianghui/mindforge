---
title: 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（下）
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
description: 表 3 的 VQA 提升来自权重，不来自推理框架，作者公开的 VQA 评测走的是普通推理路径，"without any VQA SFT"只排除了问答专项微调。微调没有改注意力公式，却改了 Q、K、V 的内容；StreamingVLM 冻结视觉编码器、对语言模型整体做 SFT，而 16 秒窗口、文字 sink、按模态淘汰和连续 RoPE 都是推理代码里的规则，单靠权重拿不到。同一份权重只换位置规则，解说胜率从 25.09% 到 66.18%，换成 ReKV 淘汰直接归零，推理比训练多留缓存反而掉分。换到 vLLM 或 SGLang 时，只改权重、数据、损失的微调可以直接迁移，部署时还要执行的新逻辑必须在引擎里重新实现；验收分输入一致、概率一致、收益一致三层。Skydive 用同一个 Terra 却体验大变，我的判断是推理栈和交互软件一定改了，权重是否动过公开资料分不出来。
status: 已读全文
---

# 论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（下）

> 本系列共四篇，按我读 [StreamingVLM](https://arxiv.org/html/2510.09608v2) 时依次冒出来的疑问展开。[总览](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)讲论文本身和总的结论；[上篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)讲问题一，这个训练推理一体框架和 vLLM、SGLang 是什么关系；[中篇](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)讲问题二、三，流式视频的四个层次各落在哪些模块，vLLM 和 vLLM-Omni 还差什么；下篇（本篇）讲问题四至六，表 3 的分数从哪来、微调凭什么能优化、微调后的模型怎样在 vLLM 和 SGLang 里同等生效。

前两篇讲的是引擎，剩下的问题都落在模型本身。

## 一、表 3 的分数，是开箱即用的吗

论文 3.2.2 节有这样一句：

> We evaluate StreamingVLM and its base model, Qwen-2.5-VL-7B-Instruct, on four VQA tasks. As shown in Table 3, even without any VQA SFT, StreamingVLM outperforms the base on all tasks, showing that our SFT improves general visual ability.

我读到这里的理解是：用这个推理框架加上基础模型，不做特定调优，就能提升一些分数——这就是"开箱即用"带来的能力吗？如果是，那是不是只要是视频推理任务，用这个框架就有好处？直接用 vLLM-Omni 能不能享受到？还是要改成 streaming API 才行？KV cache、注意力和 RoPE 本身又是在哪个层面确定的？

查完论文和代码，我的这个理解要整个反过来：**表 3 的提升，应该理解为模型经过流式解说数据微调之后产生的能力迁移；把原始的 Qwen2.5-VL 换到 StreamingVLM 的推理框架上跑，没有证据能拿到这些提升。**

### "without any VQA SFT"排除的是什么

`without any VQA SFT` 的准确意思是**没有额外做视频问答专项的监督微调**。作者做了大量别的 SFT：第一阶段用自建的 Inf-Streams-Train（525K）加 Live-WhisperX-526K 学流式视频理解与解说，第二阶段用约 14K 条高质量实时动作解说退火，得到新的模型权重 `mit-han-lab/StreamingVLM`，总计算约 128 H100·天。这份权重既用于实时解说，也用于表 3 的问答评测。

所以这篇论文其实有两项可以分开看的创新：**训练策略**改变的是模型权重和它学到的能力，带来视频感知、时间关系理解、解说能力和部分 VQA 准确率；**推理策略**改变的是推理时怎样计算和管理上下文，带来持续推理、显存有界、低延迟和长时间稳定。两者能协同，也能分别起作用。

### 表 3 是在什么推理方式下测的

| 基准 | Qwen2.5-VL-7B-Instruct | StreamingVLM | 变化 |
|---|---:|---:|---:|
| MVBench | 67.34 | 69.16 | +1.82 |
| Video-MME（无字幕） | 65.10 | 65.10 | 持平 |
| LongVideoBench | 54.70 | 59.00 | +4.30 |
| OVOBench Realtime | 56.00 | 61.96 | +5.96 |

严格说，"outperforms the base on all tasks"有点说过了：三项上升，一项持平。真正要追问的是这些分数在什么推理环境下得到。

作者公开的 [VQA 评测脚本](https://github.com/mit-han-lab/streaming-vlm/blob/main/scripts/eval_VQA.sh)用 VLMEvalKit，三个基准分别按每秒 1 帧（Video-MME、LongVideoBench）和 64 帧（MVBench）采样，加载的是微调后的 StreamingVLM 权重，走 Transformers 常规的 `generate`，针对选择题限制候选答案。这条路径里没有逐秒持续推理、16 秒视觉窗口、512 个 sink 文字 token、跨时间段淘汰 KV，也没有给历史 Key 做连续 RoPE 重定位。

OVOBench Realtime 总该用了流式推理吧？也没有。[OVOBench 脚本](https://github.com/mit-han-lab/streaming-vlm/blob/main/streaming_vlm/eval/ovobench/distributed_evaluate_ovobench.py)直接用 Transformers 加载模型，按题目规定的时间把视频截到提问那一刻（提问在第 60 秒，模型就只看 0～60 秒），采样后连同问题一起输入，计算候选答案的概率。这里的 Realtime 描述的是**任务**——理解提问时刻的画面——不要求评测程序用持续运行的流式推理引擎，也不测实时处理速度。

作者仓库里有人提过和我几乎一样的问题：[Clarification on Inference Strategy for VQA Benchmarks](https://github.com/mit-han-lab/streaming-vlm/issues/15)，问 VQA 上的提升是否主要来自 SFT 和数据改变了权重，而不是流式推理架构本身。截至 2026-12-19 作者没有回复。我能确认的是公开代码展示的评测方式和论文报告的结果，不能断言仓库逐行对应论文当时跑的所有代码，也没有在 GPU 上复现表 3。

### 四种组合，各自代表什么

把"权重"和"推理机制"两个维度交叉，有四种组合：

| | 普通推理机制 | StreamingVLM 的流式推理机制 |
|---|---|---|
| **原始 Qwen2.5-VL 权重** | A：最常见的部署方式 | B：有资源管理收益，但不一定会连续解说 |
| **StreamingVLM 微调权重** | C：最接近表 3 | D：论文用于连续体育解说的完整方案 |

- **A**：Qwen2.5-VL-7B-Instruct 加 Transformers / vLLM / SGLang，就是我们平时的部署方式。
- **B**：理论上能拿到资源管理的收益——KV 有界、上下文不持续增长、不重复计算重叠窗口、能更长时间地持续输入。但模型没经过流式视频训练，未必会连续解说、保持跨轮一致、适应被选择性淘汰的历史。论文也没证明这个组合能拿到表 3 的提升。
- **C**：从公开评测代码看，最接近表 3。用户可以直接用作者训练好的权重，拿到一部分视频理解能力的迁移，不用自己再做 VQA 微调，也不用先实现整套流式推理引擎。换到 vLLM 等后端时，仍要检查模型加载、视频采样、prompt、分辨率、位置编码和解码设置是否一致。
- **D**：同时用上训练收益和推理系统收益。

### 只做解说训练，为什么也能提升问答

我觉得这是这篇论文里比推理框架更有研究价值的发现：**针对时间连续性设计的密集视频—语言监督，可能改善模型对视频动态变化的理解，并迁移到别的任务。**

传统 VQA 训练给一段视频、一道四选一的题（"这个人最后做了什么"），监督信号只有一个字母 B。流式解说训练则是每秒一句：第 1 秒一个人走进厨房，第 2 秒拿起桌上的杯子，第 3 秒走向饮水机……第 8 秒拿起杯子离开。后者提供了密得多的时间和语义对应，模型有机会学到动作的开始、发展和结束，画面之间的状态变化，同一物体在连续时间里的变化，动作的先后顺序，历史语言信息和当前画面的关系，以及哪些变化值得说出来。这些能力回答视频问题时同样用得上。

还要注意，作者的[训练代码](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/train.py#L71-L82)冻结了视觉模块。所以论文说的 general visual ability，指的是语言模型对视觉特征的利用、对时间关系的建模、视觉与语言的对齐，**没有单独证明视觉编码器本身变强了**。

### 是不是只要是视频任务，用它都有好处

不能这样推。作者自己的消融就有反例。表 6 里第一步只加 Live-WhisperX-526K，MVBench 掉 3.63，Video-MME 掉 3.00，LongVideoBench 掉 0.40，只有 OVOBench 涨 1.69；换上自建的重叠切片数据才涨回来。表 7 用同一套数据比较重叠和不重叠切片，MVBench +0.37、Video-MME −0.40、LongVideoBench +0.10、OVOBench Realtime +2.76，明显的收益集中在实时感知上，其他变化很小甚至略降，论文也没有重复实验判断显著性。

不同视频任务对历史信息的要求差得很远：

| 视频任务 | 对 StreamingVLM 类方法的预期收益 | 原因 |
|---|---|---|
| 实时体育解说 | 很高 | 论文直接验证的任务 |
| 实时动作识别 | 较高 | 需要连续观察和时间对齐 |
| 第一视角实时助手 | 较高 | 要理解持续变化的环境 |
| 工业操作流程理解 | 值得测 | 涉及动作顺序和状态变化 |
| 视频问答 | 取决于问题 | 部分靠动态理解，部分靠单帧细节 |
| 视频里的 OCR | 不确定 | 更依赖分辨率、采样和文字识别 |
| 整部电影剧情分析 | 不确定 | 要跨很长时间建立关联 |
| 查找两小时前某个画面的细节 | 可能受损 | 相关视觉 KV 可能早已被淘汰 |
| 离线视频精确审查 | 要另外验证 | 往往要求保留可追溯的历史证据 |

视频推理不能统一套一个滑动窗口。用户的问题恰好依赖窗口之外的一张图时，过于积极地淘汰视觉历史反而会降低准确率。

### KV cache、注意力、RoPE 到底在哪一层确定

这个问题要分成四层看：模型架构、模型权重与训练、推理引擎与运行时、服务接口与配置。它们共同决定最终行为。

| 技术机制 | 模型架构 / 配置 | 模型训练 | 推理引擎实现 | API / 部署配置 |
|---|---|---|---|---|
| 注意力的基本结构 | 主要决定 | 学习参数 | 执行计算 | 通常不直接改变 |
| 注意力头、KV 头数 | 决定 | 学习参数 | 按结构执行 | 不直接改变 |
| RoPE 的类型和维度 | 主要决定 | 学会适应这种位置表示 | 实际执行旋转 | 部分可配置 |
| M-RoPE 的时间和空间位置 | 定义规则 | 学会利用位置关系 | 计算具体位置 ID | 视频采样等参数间接影响 |
| KV 的存储与分页 | 提供维度约束 | 通常不涉及 | 主要决定 | 调显存预算等 |
| KV 是否跨轮保留 | 提供架构条件 | 影响跨轮适应性 | 主要决定 | 通过会话模式选择 |
| 哪些 KV 被淘汰 | 可能有原生窗口设计 | 影响淘汰后的表现 | 主要决定 | 可暴露策略和窗口参数 |
| 淘汰后是否重新旋转 Key | 必须与位置规则兼容 | 影响对位置的适应 | 主要决定 | 需要后端先支持 |
| 什么时候保持沉默 | 定义控制信号 | 可以训练出来 | 解释并执行控制信号 | 也可由应用策略控制 |
| 视频输入是否持续 | 要兼容输入格式 | 影响持续处理的质量 | 管理请求和计算状态 | 决定外部交互方式 |

三处值得展开：

**KV 的数据结构由模型决定，管理方式主要由引擎决定。** StreamingVLM 发布的 [config.json](https://huggingface.co/mit-han-lab/StreamingVLM/blob/main/config.json) 里是 28 层、28 个注意力头、4 个 KV 头、`use_sliding_window: false`——论文的特殊窗口是推理时额外实现的逻辑，不是打开配置里的标准滑窗开关。模型决定 KV 的层数、维度、头数和怎样使用；引擎决定用什么数据类型存、放在哪些物理显存块、是否跨请求复用前缀、是否跨时间段保留、哪些可以删、删了怎样重排。

**RoPE 的数学规则由架构定义，具体位置由运行时计算。** 简化写成 K = W_K·h，加位置后的 K̃ = R(p)·K：W_K 是训练得到的参数，h 是当前 token 的隐藏状态，p 是运行时赋给它的位置编号，R(p) 是 RoPE 规定的旋转。一个 token 原来在位置 1000，删掉前面 400 个历史 token 后应该在 600。W_K 可以不变，但推理时必须让这个 Key 的位置表示和新的逻辑位置一致——在标准一维 RoPE 下，缓存的是已旋转的 Key 时，可以用相对旋转修正：K̃_new = R(p_new − p_old)·K̃_old。Qwen2.5-VL 是多模态三维位置编码，时间、高、宽都要处理，实际更复杂。所以**同一份权重，引擎采用不同的 KV 管理和位置重排策略，输出就会不同。**

**注意力 kernel 要和注意力策略分开。** FlashAttention、FlashInfer、Triton、PagedAttention 解决的是怎样高效执行注意力和访问缓存；StreamingVLM 还要决定哪些历史 token 对当前 token 可见、哪些历史该留、用什么位置编号、是否继续复用算过的状态。换一个更快的 kernel，不会自动得到这种上下文管理策略。

那推理阶段的 RoPE 修改本身能不能提高准确率？能，而且效果很明显，但证据在另一张表。表 4 里，作者训练时只用原生 RoPE，推理时比较两种位置管理：持续推理下原生 RoPE 胜率 25.09%，连续 RoPE 66.18%，差 41.09 个百分点；但和"原生 RoPE + 每 100 秒重新分段"的 63.23% 比只差 2.95 个百分点。所以它最突出的贡献是**防止模型在长时间连续运行中严重退化，同时避免频繁重置上下文**。这和表 3 的通用问答能力迁移，是两个不同的实验结论。

### 用 vLLM-Omni 能不能直接享受到

要看"这些能力"指的是哪一种。

如果指**表 3 的视频理解准确率提升**：

| 使用方式 | 能否预期拿到表 3 的收益 |
|---|---|
| vLLM + 原始 Qwen2.5-VL-7B | 没有相关证据 |
| vLLM-Omni + 原始 Qwen2.5-VL 权重 | 换引擎本身没有这种保证 |
| vLLM-Omni + Qwen3-Omni | 另一个模型，看它自己的评测 |
| vLLM-Omni + MiniCPM-o 4.5 | 另一个模型，看它自己的评测 |
| vLLM + MIT StreamingVLM 微调权重 | 有机会保留训练得到的能力，要验证兼容性和评测设置 |
| Transformers + MIT StreamingVLM 微调权重 | 最接近作者公开的 VQA 评测路径 |
| MIT StreamingVLM 权重 + 官方流式实现 | 最接近论文连续解说的完整方案 |

想要作者训练出来的视频理解能力，最直接的是用作者发布的[权重](https://huggingface.co/mit-han-lab/StreamingVLM)。做普通视频问答，**从公开评测代码看，并不需要改成 streaming API**。vLLM 正式版支持 Qwen2.5-VL 的标准架构，可以先用普通 vLLM 验证这份权重的离线问答能力（我没有实际加载验证）。

如果指 **KV cache 和记忆机制**，中篇已经对过：vLLM-Omni 里 MiniCPM-o 4.5 已经有分页 KV 的淘汰和原地 Re-RoPE，建会话时传 `extra_body={"sliding_window_mode": "context", ...}` 就能启用对应的历史窗口；但这是 MiniCPM-o 的专门适配，把同样的参数传给任意 Qwen-VL 不会得到相同能力。原版 StreamingVLM 的完整推理流程，我没找到在 vLLM-Omni 里原生集成的证据。

按实际需求分三种情况：

1. **只想提高已有视频问答的准确率**（会议视频、培训视频、用户操作电脑的过程、操作步骤判断）：优先看模型权重和训练数据、视频采样策略、分辨率、时间信息的表示、输入上下文预算、真实业务数据上的准确率。把 StreamingVLM 的微调权重加进候选列表，和其他通用或专门的视频模型比。**不需要为了 VQA 提升把整个系统改成 streaming API。**
2. **想让 AI 助手持续观察实时视频**：直接用 vLLM-Omni 验证 Qwen3-Omni（持续发画面、用户主动提问）、MiniCPM-o 4.5（实时视频与语音、原生持续感知）、JoyAI-VL-Interaction（长期交代任务、模型自己判断何时回应）；持续生成体育解说则看 StreamingVLM。这时 streaming API 很重要，因为要持续输入、会话状态、低延迟响应和合适的历史管理。
3. **想让模型长期运行，还记得几小时前的事**：单靠 KV cache 和 RoPE 很难满足。要另外设计长期记忆：流式 VLM 负责当前事件理解和短期 KV，事件提取加时间戳写进事件库、视频片段索引、语义记忆或知识图谱，有人问历史问题时检索相关事件，再结合原始证据回答。企业应用里历史事件的可追溯很重要，即使模型已经生成了文字摘要，也要能在需要时回到原始视频核实。

### 这篇论文其实是三份可以分开用的成果

| 成果 | 解决什么问题 | 怎样获得 |
|---|---|---|
| **模型权重** | 提升连续视频理解、解说和部分通用 VQA 能力 | 下载作者微调后的权重 |
| **推理算法** | 降低重复计算、稳定长期推理、控制上下文和显存 | 用官方推理实现，或在推理引擎里适配 |
| **训练方法** | 让别的基础模型也有机会学会连续视频感知 | 按同样的数据组织方式和 SFT 方法重新训练 |

所以可以分别做三件事：拿它的权重、用普通推理框架，研究准确率；拿它的推理算法、配别的模型，研究长期运行的效率和稳定性；拿它的训练方法、配自己的基础模型和行业视频数据，研究能力迁移。三者不要求每次一起实施。**目标是提高视频理解准确率，先研究模型和训练方法；目标是让模型持续、低延迟、低成本地理解视频，重点研究推理框架、KV cache 和位置编码管理。** 这是表 3 和表 4 分别给我的启示。

## 二、微调只改少量权重，凭什么能"优化"

上面的拆解又让我生出一个更根本的疑问：流式推理是要多个功能组件共同实现的，那为什么 StreamingVLM 这个框架通过微调就能做到优化？我对微调的理解一直是**只改少量模型权重，推理框架、注意力、KV cache 等都不变**。那它怎么能优化？还是说这些功能其实都在流式推理那一侧，微调只是改了少许权重？

读完我发现，这句话拆开来几乎每一条都不成立：语言模型整体都在更新，不是少量权重；推理代码被换掉了一大块；KV cache 改成按模态淘汰、淘汰后重排位置。只有注意力的公式没变，变的是它能看到哪些 token。

这里涉及两个常被混在一起的概念：**模型能力的优化**和**执行效率的优化**。我的理解里有一个对的前提：只做普通的 SFT，Transformer 的计算结构、注意力公式、KV cache 的管理机制和推理引擎一般都可以不变。但 StreamingVLM 做了两件独立的事，再把它们对齐：用微调改变模型怎样理解和利用视频信息；用推理代码改变模型在运行中怎样处理和保留历史。

### 公式没变，不等于结果没变

注意力是 Q = XW_Q、K = XW_K、V = XW_V，再算 softmax(QKᵀ/√d)·V。这里有两类完全不同的东西：

| 内容 | 由谁决定 | SFT 是否可能改变 |
|---|---|---|
| 注意力的计算公式 | 模型架构、执行代码 | 通常不变 |
| W_Q、W_K、W_V 权重矩阵 | 模型训练 | 可以改变 |
| 注意力头数、层数 | 模型架构 | 通常不变 |
| KV cache 里实际存的数值 | 当前输入和模型权重 | 会随之改变 |
| KV cache 怎样分配显存 | 推理引擎 | 不会自动改变 |
| KV cache 怎样淘汰历史 | 推理算法 | 不会自动改变 |
| RoPE 位置编号怎样重排 | 推理算法 | 不会自动改变 |

关键在于：**注意力的公式没变，不代表算出来的结果没变；KV cache 的管理方式没变，也不代表里面存的内容没变。** 模型权重参与了 Q、K、V 的计算，这就是微调能优化模型能力的基础。

举个示意的例子（数值只为说明原理，不是论文实测）：篮球视频里第 1 秒 A 持球、第 2 秒 A 传球、第 3 秒 B 接球、第 4 秒起跳、第 5 秒投篮、第 6 秒进球，问"谁完成了助攻"。同样的推理框架、同样的帧、同样的注意力公式，不同的权重可能给出完全不同的注意力分布：

| 视频信息 | 原始模型的示意关注度 | 微调后的示意关注度 |
|---|---:|---:|
| 第 1 秒，持球 | 10% | 5% |
| 第 2 秒，传球 | 10% | **35%** |
| 第 3 秒，接球 | 10% | **30%** |
| 第 4 秒，起跳 | 15% | 5% |
| 第 5 秒，投篮 | 25% | 10% |
| 第 6 秒，进球 | 30% | 15% |

大量视频解说训练让模型有机会学会哪些画面之间有重要的语义关系、怎样用过去的动作理解当前事件；MLP 和层间特征变换也会改善这种理解，实际行为不能只凭某个注意力头的数值解释。但这个例子说明了一件事：相同的推理程序 + 不同的权重 → 不同的 Q、K、V → 不同的内部表示和注意力结果 → 不同的输出，推理框架完全可以不变。这就解释了表 3。

### StreamingVLM 的微调并不是"少量权重"

| 微调方式 | 修改参数的范围 |
|---|---|
| 全参数微调 | 可以更新整个模型 |
| 部分参数微调 | 冻结部分模块，更新其他模块 |
| LoRA | 冻结原始权重，训练额外的低秩矩阵 |
| QLoRA | 在量化基座上训练低秩适配参数 |
| SFT | 描述的是监督训练方式，可以和上面任意一种结合 |

**SFT 这个词本身没有规定只能改少量权重。** 作者的训练入口冻结了视觉编码模块，两个阶段的启动脚本都是 DeepSpeed ZeRO-3、学习率 1e-5，训练入口和脚本里没有 LoRA、没有只训练少数几层的代码。按发布的配置估算，语言模型部分（词嵌入、28 层 Transformer、独立的输出头）约 76 亿参数，原则上都参与训练——这是按结构算的可训练规模，不是实际统计的更新量。所以它更接近**冻结视觉编码器、对语言模型主体做大规模监督微调**。每个参数的变化幅度可能很小，但"变化幅度小"和"只有少量参数参与更新"是两回事。

### 单靠 SFT 能自动得到什么

假设做完 SFT，拿着新权重仍用标准的 Transformers / vLLM、原来的完整注意力和原来的 KV 管理：

| 能力 | 单靠这种 SFT 能否自动获得 |
|---|---|
| 更好地理解视频动作 | 有可能 |
| 更好地理解时间顺序 | 有可能 |
| 更准确的视频问答 | 有可能 |
| 学会生成连续解说 | 有可能 |
| 学会何时保持沉默 | 有可能 |
| 自动把视觉历史限制在 16 秒 | ❌ |
| 自动只保留 512 个历史文字 token | ❌ |
| 自动淘汰历史视觉 KV | ❌ |
| 自动重排 RoPE 位置 | ❌ |
| 自动让 KV 显存保持有界 | ❌ |
| 自动让注意力总计算从平方增长变成近似线性 | ❌ |

后面这些都要靠推理算法和代码。同样长度、批次、硬件和稠密结构下，只更新权重通常也不会显著减少每次前向的矩阵运算量；模型输出更短或更早结束而少花时间，是另一种收益。

作者实际改的推理代码，[`convert_qwen2_5_to_streaming`](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/qwen2_5/patch_model.py#L18-L40) 在加载权重后用运行时方法替换（monkey patching）装上了这些逻辑：

| 被替换的方法 | 作用 |
|---|---|
| `model.generate` | 改变生成与多轮推理流程 |
| `model.prepare_inputs_for_generation` | 改变新增输入和已有上下文的组织 |
| `model._sample` | 改变生成中的采样和状态处理 |
| `model.forward`、`model.model.forward` | 调整模型整体前向执行 |
| `language_model.forward` | 调整语言模型运行逻辑 |
| `language_model._update_causal_mask` | 调整注意力 mask |
| 每层的 `layer.forward`、`self_attn.forward` | 改变注意力和 KV 的计算配合 |
| `visual.forward`、每个视觉块及其注意力的 forward | 修改视觉编码路径 |
| `get_rope_index` | 修改多模态位置编号的计算 |

另有一个独立的[历史 KV 整理函数](https://github.com/mit-han-lab/streaming-vlm/blob/a940d8cbfa14eefe651b7f4adeb81825c28cc6c6/streaming_vlm/inference/inference.py#L87-L172)负责保留和淘汰。**所谓 inference framework，实际上是对 Transformers 的大量运行时扩展**：保留了 Qwen2.5-VL 的模型结构和 FlashAttention 算子，改的是执行这些计算时的数据流和状态管理，所以还能用标准的权重格式。

### 既然改了推理代码，为什么还要微调

反过来想：不训练模型，直接给原始 Qwen2.5-VL 加滑动窗口、KV 淘汰和位置重排，程序上可以跑，效果却未必好，因为模型训练时见过的上下文和现在推理时看到的不一样了：

| 场景 | 模型看到的上下文 |
|---|---|
| 传统 VLM 熟悉的输入 | 系统提示 → 第 1～6 帧 → 用户问题 → 回答 |
| StreamingVLM 推理时 | 系统提示 → 第 1 帧、文字 1 → 第 2 帧、文字 2 → 第 3 帧、文字 3 …… |
| 持续运行、淘汰之后 | 系统提示 → 文字 1、2、3（对应画面已删） → 第 4 帧、文字 4 → 第 5 帧、文字 5 → 第 6 帧、文字 6 → 新的第 7 帧 |

模型要面对的是：前面只有解说文字、原始画面已经没了；后面画面和文字交替；片段可能从某个动作中间开始；每过一秒都要决定要不要继续说；上一轮的输出会影响下一轮；上下文在持续被裁剪。这对一个以完整视频问答为主的模型来说，输入分布和任务形式都变了，所以要靠训练让它适应——这就是上篇讲的重叠切片训练，让训练时构造的上下文尽量接近推理时能拿到的上下文，模型学会利用不完整的视觉历史、从文字里恢复之前的事件、衔接新画面、让解说和动作同步、没必要时保持沉默。

### 黄牌那一刻，谁在负责什么

再用比赛的例子。第 60 分钟 7 号被出示黄牌，第 61 分钟他又参与了一次争议动作。四种组合的可能结果：

| 组合 | 模型能力 | 推理机制 | 可能的结果 |
|---|---|---|---|
| A | 原始模型 | 普通推理 | 能理解局部视频，但长期运行成本持续增长 |
| B | 原始模型 | 流式缓存和位置重排 | 历史计算成本降了，但未必能持续连贯地解说 |
| C | 微调后的模型 | 普通推理 | 解说和问答能力可能更好，但历史上下文仍在增长 |
| D | 微调后的模型 | 流式缓存和位置重排 | 有机会同时拿到持续推理效率和连贯的解说 |

看组合 D：第 60 分钟模型输出"7 号球员被出示黄牌"；30 秒后原始画面已被 16 秒视觉窗口淘汰，推理引擎仍保留着这句解说的文字 KV；第 61 分钟新画面进来，模型能看到历史文字里的黄牌和近期画面里的争议动作，经过适当训练的模型可以说出"7 号已经有一张黄牌了，这次动作要格外小心"。这里面的分工是：

| 发生的事情 | 谁负责 |
|---|---|
| 认出裁判出示了一张黄牌 | 模型能力 |
| 把这件事转化成有用的解说文字 | 模型能力 |
| 淘汰过期的视频 KV | 推理代码 |
| 继续保留近期的解说文字 KV | 推理代码 |
| 重新调整历史 Key 的位置 | 推理代码 |
| 理解之前的黄牌和当前动作的关系 | 模型能力 |
| 控制 GPU 显存和推理开销 | 推理引擎 |

前提是那句解说还在文字窗口里。黄牌当时没被正确说出来，或者那句话也超出了保留范围，这个方法同样会忘掉这件事。这也正是模型能力和缓存管理要一起设计的原因。

### 论文里把两侧分开看的实验

| 实验 | 固定不变的 | 改变的 | 结果（对 GPT-4o mini 的解说胜率） |
|---|---|---|---|
| 表 4 | 同一训练结果 | 持续推理下的位置规则 | 原生 RoPE 25.09%；连续 RoPE 66.18%；原生 RoPE 每 100 秒重新分段 63.23% |
| 表 2 | 同一份微调权重 | KV 淘汰策略 | 换成 ReKV 0.00%（常常不输出）；作者的策略 66.18% |
| 表 5 左（篮球子集） | 训练时文字窗口 512 + 512 | 推理时的文字窗口 | 推理也用 512 + 512 为 73.64%；加倍到 1024 + 1024 为 71.43%；训练和推理都不淘汰为 60.41% |
| 表 5 右 | 同一训练结果 | 视觉窗口长度 | 0 秒 52.90%；16 秒 66.18%；32 秒 65.49% |
| 表 7 | 同一套训练数据 | 切片是否重叠 | 不重叠 62.51%，重叠 66.18%；OVOBench 59.20 → 61.96，Video-MME 65.50 → 65.10 |

- **表 4：保持训练后的模型，只改推理机制**，输出质量就会严重下降或恢复。
- **表 2：专门训练过的模型可能高度依赖推理时的上下文组织方式。** ReKV 是不需要训练的流式方法，套在原始 Qwen 上还能用，套在 StreamingVLM 上直接归零。这不能否定 ReKV 在别的任务上的价值，但说明了作者为什么叫它 unified training–inference framework。
- **表 5 左：推理时保留更多历史，反而可能降低准确率。** 推理时把文字窗口加倍、比训练时多给模型看历史，胜率从 73.64% 降到 71.43%；附录表 8 里训练和推理同时把 sink 加到 1024，胜率 74.82%，略高于 512。掉分的原因是训练和推理不一致，而不是缓存大小本身。
- **表 7：保持推理方式，只改训练样本的组织**，模型效果也会变，收益集中在实时感知上。

读这些数字时要清楚它们量的是什么：解说胜率的做法是把比赛切成 100 秒、至少 200 个词的片段，由 GPT-5 参照真实解说在两份输出之间投票，它衡量解说偏好，不是逐帧事件识别准确率，也覆盖不到大段静默。附录图 8 显示两小时里前后五段的解说质量基本持平，能支持"长时间稳定"，但没测"几小时前某一帧的细节还答不答得出"。

### 用一个式子收束

普通模型的推理是 Y = F(X; θ)，X 是输入、θ 是权重、F 是计算过程。普通微调只改 θ → θ′，推理过程不变、输出质量变了。StreamingVLM 同时改了两处：

- **θ → θ′**：让模型更有能力利用提供给它的信息；
- **F → F_stream**：推理变成 (Y_t, S_t) = F_stream(X_t, S_{t−1}; θ′)，X_t 是这一秒新增的画面，S_{t−1} 是之前保留的 KV、文字和位置状态，S_t 是经过保留、淘汰、更新后的新状态，它决定运行中哪些信息能留下来、怎样高效处理。

论文最核心的贡献，是设计第一个变化时就充分考虑了第二个变化带来的约束。这才是 Training–Inference Alignment 的真正含义。

回到我的问题：这些特殊的 KV 管理、注意力处理和位置编码机制，确实都在流式推理的代码里实现；微调负责让模型学会适应这些机制提供的有限上下文，发挥更好的视频理解和解说能力。作者的微调涉及大规模的语言模型参数更新，但无论更新了多少参数，单靠权重都不会让普通推理引擎自动获得这些缓存管理功能。

## 三、微调好的模型，怎样在 vLLM 和 SGLang 里同等生效

照这个说法，推理框架、权重、注意力都相关。那我自己微调一个模型，在训练框架里调好之后，怎样让它在 vLLM 或 SGLang 里也同等生效？

结论是：**绝大多数基于标准模型架构的微调，可以直接迁移到 vLLM 和 SGLang；即使微调了注意力层全部的 Q、K、V 权重，通常也不需要修改推理框架。** 真正需要额外适配的，是训练或推理里引入了新的计算逻辑、而部署时仍然依赖这些逻辑。StreamingVLM 恰好两种情况都占。

### 模型架构是训练和推理共同遵守的计算规则

以 Qwen2.5-VL 为例：模型架构（Transformer 层、注意力、MLP、M-RoPE、视觉编码器）规定了计算规则；训练环境（Transformers、DeepSpeed / FSDP、SFT / LoRA / DPO）产出导出的模型（config、safetensors、tokenizer、processor）；推理环境（vLLM、SGLang、Transformers）按同一套计算规则加载执行。两边的内部实现可以完全不同：

| 模块 | 训练框架 | vLLM / SGLang |
|---|---|---|
| Transformer | PyTorch Module | 优化后的模型执行代码 |
| 注意力 | FlashAttention、SDPA 等 | FlashAttention、FlashInfer、Triton 等 |
| 权重管理 | DeepSpeed ZeRO、FSDP | 张量并行等 |
| KV cache | 训练时通常不需要自回归缓存 | 分页 KV、RadixAttention 等 |
| 批处理 | 训练 batch | continuous batching |
| 优化器、梯度 | AdamW 等，需要梯度 | 不需要 |
| 模型权重 | 参与训练和更新 | 加载训练后的权重 |

只要两边的计算规则相同、权重映射和输入处理正确，就能得到数学上等价或数值上接近的结果。这是现代大模型生态能把训练和推理解耦的基础。

微调改了 W_Q、W_K、W_V，保存新矩阵即可，vLLM 加载后照样算 Q′ = XW′_Q 等等。实际代码里，Transformers 分别定义 `q_proj`、`k_proj`、`v_proj` 三个矩阵；vLLM 为了提高 GPU 效率把三个合并执行，Qwen2.5-VL 里有 `packed_modules_mapping = {"qkv_proj": ["q_proj", "k_proj", "v_proj"], ...}`；SGLang 有对应的 `stacked_params_mapping`，把三者装进 `.qkv_proj`。引擎可以改变矩阵的组织方式、执行顺序、kernel 和并行策略，X·[W′_Q, W′_K, W′_V] = [XW′_Q, XW′_K, XW′_V] 这个计算不变。所以**在训练时改注意力内部的权重，照样可以用现成的 vLLM 或 SGLang 实现。**

### 关键在于改的是权重，还是计算规则

做微调之前，我会先按这张表判断自己的方案属于哪种：

| 训练或研究中做的修改 | 能否直接迁移到现有推理框架 | 需要额外做什么 |
|---|---|---|
| 修改训练数据 | ✅ | 正常导出模型 |
| 修改损失函数 | ✅ | 推理时不用的损失无需移植 |
| 修改学习率和优化器 | ✅ | 无需移植优化器 |
| 全参数微调 | ✅ | 导出完整权重 |
| 冻结视觉编码器，微调 LLM | ✅ | 导出完整权重 |
| 微调 Q、K、V 权重 | ✅ | 用现成的权重映射 |
| 微调 MLP 权重 | ✅ | 用现成的权重映射 |
| 标准 LoRA | ✅，目标模块需受支持 | 加载 adapter 或提前合并 |
| 修改 chat template | 有条件 | 部署时用同样的模板 |
| 增加特殊 token | 有条件 | 同步 tokenizer、embedding 和输出层 |
| 修改视频帧采样方法 | 有条件 | 对齐 processor 和预处理 |
| 修改 RoPE scaling 参数 | 有条件 | 引擎要支持对应策略并读取配置 |
| 修改训练专用的注意力 mask | 看用途 | 判断推理时是否仍依赖 |
| 修改推理时的注意力公式 | 需要适配 | 实现对应的模型层或注意力后端 |
| 修改 KV 淘汰策略 | 需要适配 | 修改运行时缓存管理逻辑 |
| 修改历史 Key 的 RoPE 重定位 | 需要适配 | 修改缓存和位置计算逻辑 |
| 新增模型内部的长期记忆模块 | 需要适配 | 增加模型模块和状态管理 |
| 修改整个模型架构 | 需要适配 | 注册新模型和执行逻辑 |

判断原则是一句话：**训练时新增的逻辑，如果只影响模型怎样学习，训练结束就可以留在训练框架里；如果部署时还要执行，就必须确保目标推理框架能表达并执行它。**

四个例子：

- **改了损失函数**：给工业视频里的关键动作更高的损失权重（普通背景 1、人员移动 2、操作设备 5、关键工艺动作 10），模型可能更会识别和描述关键动作。部署到 vLLM 时完全不需要实现这个损失，推理不算损失，加载学好的权重就行。
- **改了视频训练数据的组织方式**：StreamingVLM 的 24 秒重叠切片、每秒交替、历史文字、只在特定文字位置算损失，大多属于训练数据和训练目标。微调后在普通视频问答上验证能力，用标准推理代码就行——这就是 VQA 收益有机会迁移到普通 vLLM 的原因。但要在生产里持续逐秒解说，仍要按模型熟悉的格式组织运行时输入，实现对应的生成节奏和状态管理。
- **改了注意力公式**：比如加一个按历史事件时间动态计算的偏置，softmax(QKᵀ/√d + B_time)·V，训练和推理都依赖它。原有 vLLM 实现没有这个偏置，模型运行时就丢了训练依赖的一部分计算，权重全加载对了，行为照样会变。要找引擎已有的等价机制，或者自己加实现。
- **改了 KV cache 管理**：StreamingVLM 的"始终保留 512 个初始文字 token、保留最近 512 个文字 token、保留最近 16 秒视觉 token、淘汰后重算连续位置"要在模型运行中不断执行，每进一帧都要重新判断留什么、删什么。它没法只靠保存一个 `model.safetensors` 完成迁移，这就是 StreamingVLM 需要额外推理代码的原因。

### 实际做项目时的流程

**第一步，训练前就确定目标推理架构。** 确认基础模型的标准架构（如 `Qwen2_5_VLForConditionalGeneration`）在目标引擎里已被支持（[vLLM 支持的模型](https://docs.vllm.ai/en/latest/models/supported_models/)、[SGLang 多模态模型](https://docs.sglang.io/docs/supported-models/multimodal_language_models)）。想要最大的跨框架可移植性，第一版优先用已支持的架构、标准的注意力和 RoPE、标准视觉编码器、标准的 Hugging Face 权重格式，靠训练数据、训练目标和参数更新提升能力；实验证明现有架构确实限制了业务效果，再考虑加新的运行机制。

**第二步，导出完整、自包含的模型。**

```python
trainer.save_model("./export/my-qwen-vl")
processor.save_pretrained("./export/my-qwen-vl")
```

导出目录通常包含 config.json、generation_config.json、分片的 safetensors 和索引、tokenizer、preprocessor 配置、chat template。用 DeepSpeed ZeRO-3 或 FSDP 时，要确保分布式参数已经正确聚合，导出成引擎能读的完整格式——断点续训用的原始分布式 checkpoint 可能只含训练分片（见 [Hugging Face DeepSpeed 说明](https://huggingface.co/docs/transformers/deepspeed)）。

### LoRA 微调的两条路线

**提前合并**：可合并的标准 LoRA 是 W′ = W + (α/r)·BA，部署前直接算出最终矩阵。要把同一个微调模型部署到不同引擎，我优先选这条：

```python
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
from peft import PeftModel

base = Qwen2_5_VLForConditionalGeneration.from_pretrained(
    "Qwen/Qwen2.5-VL-7B-Instruct", torch_dtype="bfloat16", device_map="auto")
merged = PeftModel.from_pretrained(base, "./my-lora-adapter").merge_and_unload()
merged.save_pretrained("./export/my-qwen-vl-merged", safe_serialization=True)
AutoProcessor.from_pretrained("Qwen/Qwen2.5-VL-7B-Instruct").save_pretrained("./export/my-qwen-vl-merged")
```

这里假设训练时没改 tokenizer、特殊 token、词表和 processor；改过就要保存并加载训练时的版本，同时处理新增的 embedding。QLoRA 通常建议重新加载与训练一致的高精度基座再合并，验证精度后再按部署需要量化（见 [PEFT 合并说明](https://huggingface.co/docs/peft/developer_guides/checkpoint)）。合并后两个引擎看到的都是正常的完整模型，减少了对 adapter 特定实现的依赖。

**推理时动态加载**：vLLM 和 SGLang 都支持（`vllm serve ... --enable-lora --lora-modules industry-v1=./my-lora-adapter`；`sglang.launch_server ... --enable-lora --lora-paths industry-v1=./my-lora-adapter`），请求里要明确选 adapter，并确认模型支持对应的目标层和 rank。

多模态这里有一个值得注意的差异。LoRA 除了改语言模型的 q/k/v/o 和 MLP 投影，如果还改了视觉编码器、Vision Transformer、多模态 projector 或 merger，两个引擎的支持不一样：

| 能力 | vLLM | SGLang |
|---|---|---|
| 标准语言模型 LoRA | 支持 | 支持 |
| Qwen2.5-VL 语言侧注意力 LoRA | 支持 | 支持 |
| 视觉塔 LoRA | 实验性支持（`--enable-tower-connector-lora`，目前只覆盖 Qwen VL 等部分模型） | Qwen2.5-VL 的 LoRA 匹配规则只覆盖语言模型层 |
| Connector / merger LoRA | 实验性支持 | 需确认具体模块适配 |
| 合并后的完整权重 | 走原生加载路径 | 走原生加载路径 |

所以训练了带视觉编码器 LoRA 的企业视频模型、又要部署到多个引擎，我会先合并再部署；要用一套基座动态服务几十个客户的不同 adapter，动态加载的价值更大，就要在训练前核实目标引擎支持哪些模块。

标准、完整、兼容的模型目录，分别用 `vllm serve ./export/my-qwen-vl-merged --served-model-name my-industry-vlm --dtype bfloat16` 和 `python3 -m sglang.launch_server --model-path ./export/my-qwen-vl-merged --served-model-name my-industry-vlm --dtype bfloat16` 部署，都提供 OpenAI 兼容接口。**但成功加载只说明文件和架构满足了加载条件，微调效果有没有保留，还要验证。**

### 验证微调效果是否同等生效：三层

先把训练框架里的 Transformers 当作参考实现，再逐层比：

**第一层，输入是否相同。** 很多差异出在模型之前。比如同一段 60 秒视频，Transformers 和 SGLang 按 2 FPS 取 120 帧、448×448，vLLM 却按 1 FPS 取了 60 帧、336×336，每帧视觉 token 和时间位置编号就都不一样了。要逐项对齐：tokenizer 和 chat template、系统提示、视频帧索引与时间戳、FPS、分辨率和最大像素预算、视频块划分、视觉 token 数、特殊 token、M-RoPE 的时间和空间信息。

**第二层，模型内部的输出概率是否接近。** 用同一道选择题（"视频里的操作员最后做了什么？A 打开设备 / B 关闭设备 / C 调整参数 / D 离开现场"）比较候选答案的概率（下表为示意）：

| 候选答案 | Transformers | vLLM | SGLang |
|---|---:|---:|---:|
| A | 0.0310 | 0.0312 | 0.0309 |
| B | **0.9120** | **0.9117** | **0.9124** |
| C | 0.0420 | 0.0421 | 0.0418 |
| D | 0.0150 | 0.0150 | 0.0149 |

几个后端的概率非常接近，说明计算基本一致。如果某个后端给 A 0.864、B 只有 0.053，就要查：LoRA 是否真的加载到目标层、基座版本是否正确、权重映射、prompt 和视频输入、position IDs、注意力 mask、是否启用了不同的量化或缓存策略。

**第三层，微调收益是否真正保留。** 不只看微调模型的绝对分数，而是在每个引擎里各跑基座和微调模型，看收益 Δ = 微调模型得分 − 基座得分（下表为示意）：

| 模型 | Transformers | vLLM | SGLang |
|---|---:|---:|---:|
| 原始模型 | 72.0% | 71.8% | 72.1% |
| 微调模型 | 85.0% | 84.9% | 84.8% |
| 微调带来的提升 | **+13.0** | **+13.1** | **+12.7** |

做这层比较时，先用相同的 BF16 精度、暂不量化、相同的采样和停止参数、尽量确定性的解码（温度 0）、相同的输入和预处理。

![微调模型换引擎的一致性评估流程：训练框架导出到统一模型仓库，分别在 Transformers、vLLM、SGLang 上过输入一致、概率一致、收益一致三层评估，通过后再做性能与成本优化，有差异则逐项排查后重测|900](../asset/streamingvlm-finetune-parity-flow-2026-12-19.svg)

如果从企业模型微调平台的角度设计，我会把跨推理框架兼容性提前放进训练平台：标准基础模型加企业数据进训练框架，导出完整权重或合并后的 LoRA，进统一的模型仓库，再分别在参考实现和两个候选引擎上跑自动化一致性评估，通过了才做性能与成本优化。这样就能比较自由地选训练成本更低的框架、更适合行业数据的训练框架、吞吐更高或更适合当前 GPU 的推理引擎、满足成本和精度要求的量化方式，同时保证每一次迁移、版本升级和性能优化都没有明显损害模型能力。

### 微调真的引入了新的注意力或 KV 机制，怎么办

| 改动深度 | 可用的实现方法 |
|---|---|
| 修改 prompt 和输入组织 | 应用层封装 |
| 修改抽帧和图像预处理 | 自定义 processor |
| 修改已有参数能表达的位置编码 | 配置模型和推理引擎 |
| 新增兼容的模型层 | 注册自定义模型 |
| 修改视觉或语言模型的 forward | 写模型适配代码 |
| 修改注意力的计算语义 | 用能表达该语义的注意力后端，或自定义实现 |
| 修改运行时 KV 淘汰机制 | 扩展 KV Manager、调度器、Model Runner |
| 修改持续会话和生成方式 | 扩展会话和服务逻辑 |

可以参考 [vLLM 自定义多模态模型指南](https://docs.vllm.ai/en/latest/contributing/model/multimodal/)和 [SGLang 新模型适配指南](https://docs.sglang.io/docs/supported-models/support_new_models)。

### 回到 StreamingVLM，它到底能迁移多少

![StreamingVLM 的能力分成三块：左边装进权重文件，可以直接加载；中间是两边必须一致的输入约定；右边是运行时每一步都要执行的淘汰、位置重排和长期会话|900](../asset/streamingvlm-weights-vs-runtime-2026-12-19.svg)

把作者权重直接用 vLLM 或 SGLang 加载：

| StreamingVLM 的能力 | 直接加载权重能否获得 |
|---|---|
| 微调后的 Q、K、V 权重 | 可以，前提是正确加载 |
| 微调后的语言模型参数 | 可以 |
| 学到的视频动作理解能力 | 有机会保留 |
| 学到的时间关联能力 | 有机会保留 |
| 表 3 的 VQA 能力迁移 | 值得验证 |
| 按秒交替的输入输出 | 要组织运行时流程 |
| 16 秒视觉 KV 窗口 | 要推理实现 |
| 单独保留历史文字 KV | 要推理实现 |
| 512 个 attention sink | 要推理实现 |
| 连续 3D RoPE | 要推理实现 |
| 数小时持续运行的有界显存 | 要相应的运行时实现和测试 |
| 论文报告的单卡 8 FPS | 要在目标环境重新测 |

我觉得要抓住的核心是一句话：**模型权重定义模型学到了什么，模型架构定义模型怎样计算，推理引擎负责高效地执行这些计算，运行时策略决定模型在执行中能用到哪些信息。** 正常的微调项目里，微调模型 = 标准架构 + 更新后的权重，vLLM 和 SGLang 已经实现了标准架构，正确加载权重通常就能保留微调成果；StreamingVLM 这样的研究项目里，StreamingVLM = 标准 VLM 架构 + 更新后的权重 + 流式运行时策略，最后这部分运行时逻辑，同样是需要交付和部署的成果。

**如果我来负责一个企业模型微调项目，会优先把创新放在数据、训练目标、训练策略和模型权重上，尽量保留标准模型的推理架构。** 这样能最大程度享受 vLLM、SGLang 社区持续带来的 kernel、量化、并发和显存优化，也少维护一套专用推理框架。业务确实需要 StreamingVLM 这种持续状态、特殊注意力或历史记忆机制时，再把这些功能当作独立的推理能力去研发和验证。

## 四、这些证据对 Skydive 说明了什么

读到这里我又想起系列十的那个问题。Skydive 的说法和 StreamingVLM 有相似的地方：都说用的是同一个基础模型，体验却完全不一样。我的感觉是**整体都有修改**——就算微调了，整体也都应该有一些变化。

把两边能查到的东西摆在一起：

| 技术层面 | StreamingVLM | Skydive |
|---|---|---|
| 基础模型 | Qwen2.5-VL-7B-Instruct | GPT-6.1 Terra |
| 专项后训练 | 已公开两阶段 SFT | 是否为 Skydive 单独后训练未披露 |
| 持续视觉输入 | 已公开 | 已确认 |
| 训练数据组织变化 | 已公开 | 未披露 |
| KV cache 策略变化 | 已公开 | 未披露 |
| RoPE 位置管理变化 | 已公开 | 未披露 |
| 推理运行时优化 | 已公开 | 官方确认优化了推理栈 |
| 上层软件与交互方式 | 连续观察、实时解说 | 连续观察、实时执行动作 |

能确认的是：[Meet Skydive](https://openai.com/index/meet-skydive/) 说旧版 computer use 和 Skydive 用的是同一个 GPT-6.1 Terra，并且"优化了推理栈，把实时音频和图像尽快流给模型，重建了连接模型和电脑的软件"；[系统卡附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)也只写了模型名。17 倍和 26 倍是 Default 和 Fastest 两档从屏幕出现新信息到据此点击的反应速度，不是推理吞吐或所有任务的加速比。

StreamingVLM 不能拿来反推 Skydive 的实现：它做连续解说，Skydive 要在画面不断变化时执行动作，还多了一个前者完全不涉及的问题——模型看到第 t 帧决定点击，点击落下时屏幕已经变了。但这篇论文给了我判断"整体都有修改"的依据，以下是推测：

- **权重不变，也足以换来完全不同的体验。** 表 4 里同一份权重只换位置规则，解说胜率差了四十个百分点。"同一个 Terra、反应快 17 倍"本身不需要新权重来解释。
- **反过来，权重一旦为某种运行方式训练过，就离不开那套运行方式。** 表 2 里换一种淘汰策略就归零。这和 Skydive 不开放换模型是一致的：别家模型没在这种上下文形状下训练过，服务层改得再好也接不上。
- 所以我对"整体都有修改"的判断可以说得更具体：推理栈和交互软件一定改了，这一点有官方说法；权重是否也动过，公开资料分不出来。即使动过，学的东西也很可能是"适应新的运行时"，而不是"变得更聪明"——就像 StreamingVLM 的 SFT，主要教会模型在残缺的历史里接着说。

模型能力有多少在权重里、有多少在运行时，这个总的结论放在[总览](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)第七节。

## 相关

- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（总览）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（上）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（上）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)
- [Computer Use 与 Browser Use 系列 10：从轮询到流式](../Notes/AI/computer-use/Computer-Use与Browser-Use系列10：从轮询到流式.md)
- [模型与执行框架协同设计（model-harness-codesign）](../wiki/concepts/model-harness-codesign.md)

## 参考

- [StreamingVLM: Real-Time Understanding for Infinite Video Streams](https://arxiv.org/html/2510.09608v2)（arXiv 2510.09608v2）
- [mit-han-lab/streaming-vlm](https://github.com/mit-han-lab/streaming-vlm)（官方代码，文中链接固定在提交 a940d8c）
- [mit-han-lab/StreamingVLM](https://huggingface.co/mit-han-lab/StreamingVLM)（发布的权重）
- [Clarification on Inference Strategy for VQA Benchmarks](https://github.com/mit-han-lab/streaming-vlm/issues/15)（官方仓库提问，作者未回复）
- [Hugging Face PEFT：合并 LoRA](https://huggingface.co/docs/peft/developer_guides/checkpoint)
- [vLLM LoRA Serving](https://docs.vllm.ai/en/latest/features/lora/)、[SGLang LoRA Serving](https://docs.sglang.io/docs/advanced_features/lora)
- [Meet Skydive](https://openai.com/index/meet-skydive/)（OpenAI）
- [GPT-6.1 Terra 系统卡 Skydive 附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)（OpenAI Deployment Safety Hub）
