---
title: 论文阅读：Thinking in Streaming Video（下）
created: 2026-12-20
tags:
  - paper
  - thinkstream
  - streaming-memory
  - kv-cache
  - cuda-graph
  - vllm-omni
  - context-compression
description: RCSM 没有从机制上保证记忆有效——什么时候删旧画面由规则定，从画面里提炼什么由模型训练出来的策略定，所以只能在统计意义上更可能留下有用的东西；未来问题完全开放时，有损压缩不可能保证留住一切，记忆还会过期，要分清真实性、时效性和相关性。LLM 领域其实已经在做类似的事（MEM1、LightThinker、OpenAI 的 Compaction）。ThinkStream 确实自己写了一个约 1,700 行的专用推理引擎——静态 KV、视频区间登记、gather 搬移淘汰、两张独立的 CUDA Graph、思考预算——复用 Qwen-VL 结构、FlashAttention 和 FlashInfer，淘汰后不改位置编码；自己写引擎的另一半原因是 GRPO 要大量高吞吐的流式 rollout。vLLM-Omni 的全双工路线图已经写进了模型内部记忆压缩和压缩准确性评测，MiniCPM-o 的 KV 滑窗、JoyAI 的分层摘要、Qwen3-Omni 的历史策略各自做了一部分，但没有直接对应 RCSM 的实现。
status: 已读全文
---

# 论文阅读：Thinking in Streaming Video（下）

> 本系列共三篇，按我读 [Thinking in Streaming Video](https://arxiv.org/html/2603.12938v1) 时依次冒出来的疑问展开。[上篇](2026-12-20-Thinking-in-Streaming-Video（上）.md)讲论文本身和问题一，它和 StreamingVLM 的总体区别；[中篇](2026-12-20-Thinking-in-Streaming-Video（中）.md)讲问题二、三，奖励和数据怎么设计、放到 Skydive 式实时交互还有没有效；下篇（本篇）讲问题四、五，推理压缩的记忆怎样才算有效、它自己的推理引擎改了什么。

## 一、问题四：怎么确保记住的信息有效

论文对 RCSM 的定义是：

> 将中间推理痕迹视为紧凑的语义记忆，在保留关键上下文的同时替换过时的视觉 token。

我的疑问是：**这种机制怎么确保记住的信息是有效的？一直在变，哪些是重要的？如果这种机制有效，为什么 LLM 不把它加进去？**

压缩在技术上相对容易，难的是：模型怎么知道哪些信息值得留下，尤其在未来任务未知的时候？第二个问题是：即使当时留下的信息是对的，随着时间、环境和用户意图变化，它还有效吗？我的结论有三点：

1. **ThinkStream 没有从机制上保证记忆有效**，它通过训练让模型在统计意义上更可能留下对后续任务有用的信息；
2. **信息的重要性本身是动态的**，取决于当前任务、未来可能出现的任务，以及重新获取它的成本；
3. **LLM 领域其实已经在做很类似的事**，而且有的研究比 ThinkStream 更早。

### RCSM 其实只做了两件事

仔细看公式 3（上篇第三节），RCSM 并没有一个独立的重要性评分算法给过去所有信息排序、挑最重要的存下来。它做的是：

- **按时间淘汰视觉信息**：最近 20 个视频块的画面保留，超出窗口的视觉 token 不管多重要都删。这是一条确定性的运行规则，[推理代码](https://github.com/CASIA-IVA-Lab/ThinkStream/blob/bd5dc284f84a19d1ea822e8b2ef81f1d91f80225/thinkstream/model/inference.py#L844-L871)里就是直接移走最旧的一块。
- **在视觉信息被淘汰之前，让模型生成一段推理文字**，这段文字的 KV 留下来供后续使用。大量密集的视觉 token，经模型观察、理解、提炼，变成少量推理 token，作为记忆保留；超出窗口的原始视觉 KV 被删掉。

真正决定哪些信息能留下来的，是**模型生成推理时的行为**：

| 问题 | 谁负责 |
|---|---|
| 什么时候删旧画面 | 推理框架 |
| 删多少 | 滑动窗口规则 |
| 从画面里提取什么 | 模型 |
| 哪些事情值得记录 | 模型通过训练习得的策略 |
| 记录的信息对不对 | 主要靠模型的理解能力 |
| 记录的信息是否仍然有效 | 靠模型结合新观察重新判断 |
| 将来是否一定用得上 | 无法提前保证 |

**RCSM 把信息选择交给了模型，把缓存淘汰交给了推理系统。** 这又回到了训练和推理的协同设计。

### 哪些是重要的，连人也很难提前知道

换一个比黄牌更贴近 Skydive 的例子。打开一张 Excel 报表停留 10 秒：

| 区域 | 销售额 | 同比 | 负责人 | 客户数 | 状态 |
|---|---:|---:|---|---:|---|
| 华东 | 1,200 万 | 15% | 张三 | 120 | 正常 |
| 华南 | 980 万 | −8% | 李四 | 95 | 风险 |
| 华北 | 850 万 | 12% | 王五 | 82 | 正常 |

推理预算有限，模型可能提炼出一句很合理的记忆："区域销售报表，华东最高，华南同比下降 8%，有业务风险。"一分钟后用户的问题却可能完全不同：哪个区域最高、哪个负增长、华南降了多少——这句记忆够用；华南负责人是谁、华东和华北一共多少客户、哪个单元格是红的、当时鼠标停在哪、文件叫什么——都答不出来。（实际 RCSM 留下的是带上下文的 KV 状态，可能间接带着没明确写出来的信息，这里用文字摘要来说明压缩带来的选择问题。）

在看到 Excel 的那一刻，该记销售额、客户数、负责人，还是鼠标位置？用户之前没提任务，就不存在唯一正确的答案。

从数学上看，这个问题甚至不可能彻底解决。设完整历史 H 经压缩得到记忆 M = f(H)，将来用户问 Q，模型根据记忆回答 A = g(M, Q)。两段历史只在"华南负责人是李四"和"是赵六"上不同，压缩时没留负责人，就会 f(H₁) = f(H₂)——两段历史产生完全相同的记忆。对相同的记忆和相同的问题，模型再聪明也没有足够的信息区分李四和赵六。**这就是有损压缩的基本限制：只要未来问题完全开放、记忆容量有限，就无法保证留住将来可能需要的一切。**

### 那模型是怎样学会判断重要性的

模型提前知道不了具体问题，但能通过大量训练学到哪些信息**更可能**被用到。假设构造 100 万条企业办公场景的样本，用户后续关注的内容大致是业务指标和金额 30%、异常和风险 20%、任务完成状态 15%、人员和客户身份 12%、时间日期 10%、操作历史 8%、页面布局和颜色 3%、鼠标位置 2%（比例只是举例）。只记画面颜色和鼠标位置的模型，在大量训练任务上得分会很低；倾向于记金额、异常、客户信息和操作状态的，更可能拿到正确奖励。强化学习之后，模型形成一种统计意义上的信息选择偏好。

可以用一个概念式来表达训练想达到的效果（这是我对问题的抽象，论文没有给出）：在记忆预算 |M| ≤ B 的约束下，选出让未来任务期望奖励最大的记忆，M* = argmax E_{Q∼P(Q|H)}[R(g(M, Q))]，P(Q|H) 是给定当前历史后、将来可能出现的问题分布。由此有一个很实际的推论：**训练数据的分布在塑造模型的记忆偏好。** 用大量体育视频训练，它倾向于记球员、比分、犯规、动作；用企业软件操作数据训练，它倾向于记文件名、客户、金额、操作状态、用户改过的要求；用编程交互训练，它倾向于记代码修改、依赖关系、异常栈、试过的方案。

### "一直在变"：记忆还会过期

就算当时完整准确地留下了信息，也不能保证将来仍然有效。让 Skydive 操作 Excel：10:00 打开报表，华东 1,200 万；10:01 用户改成 1,350 万；10:02 撤销，恢复 1,200 万；10:03 切到另一个工作表，显示年度数据；10:04 用户问"华东销售额是多少"——要先确定时间范围和当前工作表。三个状态在各自的时刻都是对的。旧记忆该删吗？也不能简单删，因为用户可能问"我刚才把 1,200 万改成了多少"，这时已经失效的 1,350 万反而成了答案所需要的信息。所以记忆至少要分清三件事：

| 维度 | 核心问题 |
|---|---|
| 真实性 | 当时观察到的信息对不对？ |
| 时效性 | 这条信息此刻是否仍然成立？ |
| 相关性 | 这条信息对当前任务有没有用？ |

一条信息可能是真的但已失效；可能已失效但对回答历史问题很重要；也可能仍然有效但和当前任务毫无关系。再加上未来任务未知，还有第四个维度——它将来可能产生的价值。这几个维度没法用一个固定的重要性分数概括。

RCSM 允许模型通过后续推理修正之前的判断，但按公式 3 它会不断累积历史推理——"华东 1,200 万"、"用户改成 1,350 万"、"用户撤销，恢复 1,200 万"、"用户切到年度报表"可以同时留在上下文里，要模型在后续生成时靠注意力和推理能力判断该用哪一条。论文没有提出一套显式机制来管理：哪条事实已被覆盖、哪条已被撤销、哪条只是未经证实的假设、两条冲突的记忆怎样消解、哪些历史推理该重新压缩或删除。**写入记忆时决定什么值得留，读取记忆时决定什么值得信和用。RCSM 对前者给了一个很有价值的训练思路，后者仍然主要靠模型自己。**

### 为什么 LLM 不把它加进去——其实已经在做了

**MEM1**（[MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents](https://arxiv.org/abs/2506.15841)，2025 年 6 月）研究的正是纯语言模型在长时间、多轮 Agent 任务里的推理和记忆。普通 LLM Agent 不断往上下文后面追加"推理 + 工具结果"，历史越来越长；MEM1 让模型每一步都更新一份融合了推理和记忆的内部状态（上一步的状态 + 新的工具结果 → 新状态），之前的中间过程和用过的工具输出可以从当前上下文里删掉。它用强化学习训练模型怎样维护这份状态，并用专门的注意力掩码保证训练时的信息可见范围和推理时一致。作者在局限性里明确写了：MEM1 假设能拿到定义良好、可验证的奖励，开放式任务里奖励模糊、稀疏、延迟或隐含的情况留待以后——正好对应中篇里 Skydive 随时切换和打断的问题。

**LightThinker**（[LightThinker: Thinking Step-by-Step Compression](https://arxiv.org/abs/2502.15589)，2025 年 2 月，ThinkStream 引用了它）处理的是推理模型生成大量思维链后上下文越来越长：每个推理阶段结束后，把这一段推理压进少量特殊 token 的隐藏状态，删掉原来的详细内容再继续。

**OpenAI 的 Compaction** 是离日常使用最近的例子。Responses API 提供服务端在达到阈值后自动压缩，以及通过 `/responses/compact` 主动生成压缩后的上下文。[官方文档](https://developers.openai.com/api/docs/guides/compaction)说压缩后的内容"carries forward key prior state and reasoning into the next run using fewer tokens"。返回的 compaction 内容是不透明的加密内容，官方没有说明内部是否用了和 RCSM 一样的训练方法或记忆表示——能确认的是产品能力和设计目的相近，实现不能等同。

| | ThinkStream 的 RCSM | MEM1 | LightThinker |
|---|---|---|---|
| 原始输入 | 视频画面 | 文本、工具结果、环境观察 | 推理模型自己的思维链 |
| 用什么压缩什么 | 用推理文字压缩视觉信息 | 用更新后的综合状态压缩历史交互和推理 | 用少量隐藏状态压缩推理文字 |
| 历史推理 | 按公式一直保留 | 每一步重新整合 | 每阶段压缩后删除原文 |
| 训练方式 | SFT + RLVR | 强化学习 | 构造压缩数据训练，配专门的注意力掩码 |
| 主要目标 | 流式视频实时理解 | 长时间 Agent 推理和任务执行 | 降低长思维链的上下文成本 |

它们是对同一个基本问题的不同探索：**模型能不能在完成理解之后，丢掉一部分产生这个理解所需的原始信息，只保留对未来有用的状态？** RCSM 用推理压缩观察到的世界，MEM1 进一步要求模型在推理过程中压缩自己的历史记忆。

### 既然有了，为什么不让所有 LLM 默认每一步都这样跑

我想到五个原因：

1. **文本和视频的压缩收益不同。** 一秒视频产生大量视觉 token，大部分是重复的——盯着一个 Excel 页面 30 秒，可能只有一个单元格变了，压成"用户把 B5 从 1200 改成 1350"收益巨大。原始输入已经是组织好的文字时（合同金额 12,385,671.53 元、期限、违约金比例 0.075%），再压缩很容易丢掉业务上至关重要的精确信息。法律合同、财务报表、代码、数学证明、技术规范这类任务，保留原文往往很有价值。
2. **生成压缩记忆本身要计算。** ThinkStream 的表 4 就很直接：每秒推理 token 从 0 到 20，OVO 历史回溯从 41.8 升到 52.3，延迟也从 130 ms 涨到 380 ms；加到 30 个只到 52.6，延迟 505 ms。记忆管理本身也要成本预算，对只有几轮对话的普通应用，持续压缩可能比直接保留上下文更贵。
3. **压缩错误会传播，还可能被不断强化。** 第一次观察就把 7 号认成了 9 号，原始画面被淘汰后，后续判断都建立在错误记忆上，再压缩时继续保留这个错误。原始证据一旦消失，越来越难发现最初的错；多次递归压缩后，细节逐渐丢失，假设逐渐变成事实。所以在重要的企业系统里，我倾向于让压缩记忆保留可供重新核查的来源。
4. **模型要专门学怎样写入和读取这种记忆。** 今天就能让任何会总结的 LLM 做简单的记忆压缩——上下文到一定长度就生成摘要替换对话。但这不意味着它知道哪些细节将来要用、哪些用户要求绝不能漏、哪些旧指令已失效、怎样区分事实和推测、怎样在压缩后的状态上继续复杂推理。表 6 正好说明这一点：普通画面描述当记忆反而把历史回溯从 41.8 拉到 36.9，冷启动推理 47.6，RLVR 优化后 52.3。同时 52.3 也说明，即使经过针对性训练，离可靠地记住所有历史还很远。
5. **压缩记忆和持久化记忆是两回事。** RCSM 管的是当前视频流会话内的上下文，不会因为记住了一张黄牌就把它写进权重，也没有跨会话的永久记忆。

| 机制 | 信息存在哪 | 主要解决什么 |
|---|---|---|
| 模型参数 | 权重 | 训练形成的知识和能力 |
| KV cache | 当前推理状态 | 复用已经完成的计算 |
| RCSM | 推理 token 对应的 KV | 压缩过去的视觉观察 |
| Context Compaction | 压缩后的上下文状态 | 延长当前任务能持续的时间 |
| RAG | 外部文档和检索系统 | 按当前问题重新获取信息 |
| Agent 持久化记忆 | 数据库、文件、记忆服务 | 跨任务、跨会话保留信息 |

### 如果是我设计 Skydive 这样的系统

我不会只用 RCSM，而是把记忆分成几部分、各用不同的保留和更新策略（我的设想，不代表 Skydive 已公开的实现）：

| 记忆类型 | 保存什么 | 怎样更新 |
|---|---|---|
| 最近原始观察 | 最近看到的画面、界面变化 | 滑动窗口 |
| 当前环境状态 | 当前文件、工作表、选中对象、最新金额 | 新状态覆盖旧状态，必要时重新核实 |
| 历史事件 | 谁改了什么、什么时候撤销了 | 按时间记录，按需整理 |
| 任务记忆 | 当前目标、用户约束、未完成的工作 | 随用户意图变化更新 |
| 原始证据 | 文件位置、文档引用、业务系统记录 | 按权限和保留规则重新读取 |

金额是 1,200 万还是 1,350 万，可以在执行重要操作前直接重新读 Excel；"不要修改原文件"是一条仍然有效的任务约束，保留优先级更高；"改成 1,350 万又撤销"是一个历史事件，可以和当前金额分开存。这样能降低模型必须准确记住所有细节的压力。**记忆系统的价值还在于让模型知道：哪些信息自己已经掌握，哪些需要重新获取，哪些已经不能再信。**

把这几天读的东西串起来，是一条很清楚的线：

| 研究工作 | 想回答的问题 |
|---|---|
| StreamingLLM | 上下文无限增长时，怎样保持稳定推理？ |
| StreamingVLM | 视频无限增长时，怎样保持稳定的多模态推理？ |
| ThinkStream | 原始视觉信息被删之前，怎样通过推理留住有用的语义？ |
| LightThinker | 推理过程本身也很长，能不能进一步压缩？ |
| MEM1 | 能不能让模型在推理过程中持续更新自己的记忆状态？ |
| 开放式实时 Agent | 环境和用户目标不断变化时，怎样判断什么值得记、什么要修正、什么可以忘？ |

最后这个问题，我觉得比扩大上下文窗口更接近我们通常理解的智能。就算有一个能装下一亿个 token 的模型，也仍然要面对：什么该关注、什么是噪声、什么已过期、什么该忘、什么过去不重要现在变重要了、什么要回到原始来源再确认。**上下文窗口决定模型有机会看到多少信息，记忆管理决定模型怎样组织和保留信息，推理决定模型此刻怎样理解和使用这些信息**，三者一起决定一个模型能不能在持续变化的环境里长期工作。

## 二、问题五：它自己到底实现、修改了哪些

和读 StreamingVLM 时一样，我想把推理这一侧拆开看。论文 4.3 节写：

> vLLM 和 SGLang 等优化引擎实现了高解码吞吐量，但对 RCSM 所需的自定义 KV 缓存更新支持有限……基于 CUDA Graph 设计了一个流式推理后端。执行流程分两个阶段：预填充阶段以 eager 模式执行，处理新到的视觉 token 并更新 KV cache；解码与剪枝阶段捕获成 CUDA Graph，在可重放的执行图里同时完成解码和 KV 剪枝。

我当时的判断是：**它不是推理框架，主要是 RCSM 的处理吧？** 同时想知道 vLLM-Omni 有没有对应的路线图。

查完论文 4.3 节、附录的 Algorithm 1、作者的推理源码，以及 vLLM、vLLM-Omni 的路线图和 PR，这个判断要部分修正：

1. **ThinkStream 确实自己实现了一套推理引擎，在引擎层面做得比 StreamingVLM 更深**——静态 KV cache、流式窗口管理、prefill 与 decode 循环、CUDA Graph 捕获与重放、KV 淘汰、采样控制都是自己写的。但目标是给特定模型和 RCSM 提供高效的运行环境，范围比 vLLM、SGLang 这样的通用框架小得多。
2. **RCSM 是它自己写引擎的主要原因之一，另一个重要原因是强化学习需要大量、高吞吐的流式 rollout。**
3. **vLLM-Omni 已经有明确的路线图在推进长时间会话、模型内部的记忆压缩和历史上下文管理**，部分能力已经进入正式版；截至 2026-12-20，我没找到直接以 ThinkStream 或 RCSM 命名的接入计划。

### ThinkStream 处在推理系统的哪一层

一套多模态推理服务从上到下大致是：应用 / Agent → API Server、WebSocket、会话 → 请求调度、continuous batching、并发 → Model Runner、prefill、decode → KV cache 管理、注意力、RoPE → CUDA Graph、采样、GPU kernel → 模型结构与权重 → GPU。vLLM、SGLang 要解决整个体系里大量的通用问题，ThinkStream 重点实现了和流式推理直接相关的那部分：

| 技术层次 | ThinkStream 的实现 | vLLM / SGLang |
|---|---|---|
| HTTP / OpenAI 兼容服务 | 没有完整的通用服务 | 支持 |
| 多用户会话管理 | 有流式状态，范围有限 | 多种服务方式 |
| 请求调度 | 专用的生成循环 | 通用调度器 |
| continuous batching | 公开实现用固定 batch | 动态请求调度 |
| Model Runner | 自己实现 | 自己实现 |
| prefill / decode | 自己实现控制逻辑 | 自己实现 |
| KV cache | 自己实现静态缓存 | 分页缓存等机制 |
| KV 淘汰 | 自己实现 RCSM 对应的逻辑 | 多种缓存策略，可定制程度看具体路径 |
| 注意力 | 自定义适配，复用 FlashAttention | 多种优化后端 |
| CUDA Graph | 自己捕获和重放 | 已有通用优化 |
| 采样 | 自己控制，复用 FlashInfer | 已有优化实现 |
| 模型结构 | 复用 Hugging Face Transformers | 广泛适配 |
| 多机多卡 | 没有完整的通用实现 | 多种并行策略 |
| 量化推理 | 没有完整的通用实现 | 多种量化方案 |

如果说昨天的 StreamingVLM 是"一种带特殊缓存机制的流式推理方法"，ThinkStream 可以更具体地定义为：**一个专门训练过的流式推理模型，加上一套围绕 RCSM 设计的专用推理引擎，以及配套的强化学习训练系统。** 论文里的 framework 指的是这三部分的整体。

### 作者自己写了什么，复用了什么

核心推理代码集中在约 1,700 行的 [`inference.py`](https://github.com/CASIA-IVA-Lab/ThinkStream/blob/bd5dc284f84a19d1ea822e8b2ef81f1d91f80225/thinkstream/model/inference.py)：

| 类 / 函数 | 职责 |
|---|---|
| `StreamingCache` | 管理每层 Transformer 的 K、V 缓存和有效长度 |
| `GraphDecoder` | 捕获和重放单步解码的 CUDA Graph |
| `StreamingInferenceEngine` | 管理 prefill、decode、采样、位置编号和跨轮状态 |
| `StreamingWindowInferenceEngine` | 识别视频 token、维护视觉滑动窗口、决定何时淘汰 |
| `CacheEviction` | 用独立的 CUDA Graph 执行 KV 搬移、清理和长度更新 |
| `flash_attention_2_infer()` | 把自己的 KV cache 接到 FlashAttention |
| `think_budget_sample()` | 限制每段推理能生成的 token 数 |
| `streaming_video_chat()` | 组织视频块、用户问题和每一步的流式生成 |

调用关系是：`streaming_video_chat()` 驱动带窗口和淘汰策略的 `StreamingWindowInferenceEngine`，它继承负责 prefill、decode、采样的 `StreamingInferenceEngine`；后者用 `GraphDecoder`（解码图）和 `CacheEviction`（淘汰图）操作同一个静态的 `StreamingCache`，最底下是 Transformers 和 FlashAttention。这里面有一个货真价实的 inference engine，比给 Transformers 加一个 KV 处理函数做得多得多。

但它没有从头写 Transformer，也没有重新发明 FlashAttention。模型从 Transformers 直接引入 `Qwen2_5_VLForConditionalGeneration` 和 `Qwen3VLForConditionalGeneration`，注意力用 `flash_attn_with_kvcache`，采样用 FlashInfer 的 `top_k_top_p_sampling_from_logits`：

| 模块 | 来源 | 作者做了什么 |
|---|---|---|
| 视觉编码器、Transformer 解码器 | Qwen-VL | 复用结构，训练权重 |
| 矩阵乘法 | PyTorch / CUDA 底层库 | 复用 |
| FlashAttention | FlashAttention | 适配自己的缓存布局和长度 |
| top-k / top-p 采样 | FlashInfer | 接入自己的采样循环 |
| CUDA Graph | PyTorch / CUDA | 自己设计捕获范围、缓冲区和重放方式 |
| KV cache 数据结构与淘汰策略 | ThinkStream | 自己实现 |
| 流式生成流程、推理 token 预算 | ThinkStream | 自己实现 |
| 训练时的注意力掩码 | FlexAttention + ThinkStream | 自己定义可见性规则 |
| RLVR rollout | ThinkStream | 用自己的推理引擎生成训练轨迹 |

把已有的高性能 GPU 组件按自己需要的推理方式重新组织起来，这本身就是开发推理引擎的一条常见路线。这也是我上篇开头说"没有写新的 CUDA kernel"的依据。

### 普通推理引擎为什么很难直接满足 RCSM

设 P 是系统提示，V1 是第 1 秒的视觉 token，R1 是第 1 秒的推理，A1 是第 1 秒的响应或沉默标记，视觉窗口只有 3 秒：

| 时刻 | 缓存里的序列 |
|---|---|
| 第 3 秒结束 | P V1 R1 A1 V2 R2 A2 V3 R3 A3 |
| 第 4 秒，淘汰 V1 后加入新块 | P R1 A1 V2 R2 A2 V3 R3 A3 V4 R4 A4 |
| 第 5 秒，再淘汰 V2 | P R1 A1 R2 A2 V3 R3 A3 V4 R4 A4 V5 R5 A5 |

这个需求有几个特别之处：必须知道哪些是视觉 token、哪些是推理 token；必须能在一个仍在运行的请求里删掉中间一段 KV；必须保留被删区间之后已经算过的 KV；必须保证后续注意力能正确读取剩下的 KV；必须让新视频继续进入同一个推理状态；还要尽量不重算看过的历史。普通前缀缓存只能复用相同前缀；普通的固定滑动窗口会把过早的视觉和推理 token 一起移出；模型架构原生的滑动窗口注意力通常按位置或层级的预定义规则限制范围。而 RCSM 要的是**按 token 所代表的模态，在活跃的推理序列里选择性地移除历史 KV**。这就是论文说 vLLM、SGLang"支持有限"的具体含义——针对的是这种特定操作，也随引擎版本变化，不等于这些引擎技术上做不到。

### KV 是怎样被删掉的

1. **预先申请固定大小的 KV cache**：`StreamingCache` 给每层分配形状为 (batch_size, num_key_value_heads, max_len, head_dim) 的 K、V 缓存，相当于提前在 GPU 上开好一块固定容量的空间，新 token 直接写进后面的空位。演示程序和 GRPO rollout 都设 `max_len = 16384`。固定容量的工程好处是：CUDA Graph 重放时能继续用稳定的显存地址和固定的计算形状。
2. **单独登记每段视觉 token 的起止位置**：`StreamingWindowInferenceEngine` 通过检测 `video_token_id` 找到本次输入里的视觉 token，记下对应的 KV 区间（每块各有起止位置）。所以它能准确找到该淘汰的画面，同时保留前后的文字。默认的 `DEFAULT_VIDEO_FLEX_WINDOW_SIZE = 20`，严格说是 20 个**视频块**，每块对应 1 秒时才是论文里的 20 秒窗口。
3. **在 GPU 上搬移 KV 数据**：`CacheEviction` 的核心是对每层的 K、V 缓存做 `torch.gather`，把被删区间之后的内容整体左移，再清理尾部、更新有效长度。这会产生真实的显存读写，但复用了之前算出来的历史 KV，不用重跑整个 Transformer。腾出来的空间仍属于这块预分配缓存，供后续 token 使用——和 vLLM 把分页 KV block 释放回公共内存池供其他请求使用，是不同的资源管理方式。

### RoPE：保留原位置，不重排

删掉一段历史 KV 之后，后面 token 在缓存里的位置变了，可 Key 里已经应用过原来的旋转位置编码，怎么办？StreamingVLM 的答案是连续 RoPE 重排。ThinkStream 不一样，[`CacheEviction.evict()`](https://github.com/CASIA-IVA-Lab/ThinkStream/blob/bd5dc284f84a19d1ea822e8b2ef81f1d91f80225/thinkstream/model/inference.py#L1087-L1099) 的注释写得很明白：把 [end:] 的缓存搬到 [start:]，原地更新 `cache_seqlens`，**Does NOT modify position encodings**。下一次生成要用的位置由 `next_start_pos` 接着往下编。上篇的[对照图](2026-12-20-Thinking-in-Streaming-Video（上）.md)里，删掉 V1 之后 StreamingVLM 的位置是 0、1、2、3，ThinkStream 是 0、2、3、4。

| | StreamingVLM | ThinkStream |
|---|---|---|
| 视觉 KV 淘汰 | 支持 | 支持 |
| 保留历史文字 | 开头和最近窗口 | 累积的推理和响应文字 |
| 缓存存储位置 | 压缩到一起 | 压缩到一起 |
| 位置编码 | 连续重排 | 保留原有位置 |
| 位置编号是否持续增长 | 靠重排控制住 | 继续往前增长 |
| 长时间运行的主要挑战 | 有限记忆里的信息损失 | 推理文字累积和位置范围增长 |

KV 的**物理存储位置**和 RoPE 表示的**逻辑位置**可以分开。保留旧位置并不天然意味着注意力算错——只要新 token 和留下的 Key 用同一套位置体系，淘汰之后允许位置有空缺。但视频无限持续下去，位置编号最终仍可能超出模型训练时熟悉的范围；再加上 16,384 的静态缓存容量，**在严格意义上的无限流式运行上，StreamingVLM 仍然给出了更完整的设计。**

### 为什么还要自己做 CUDA Graph

![ThinkStream 的流式推理循环：新视频块到达，窗口满了就重放淘汰图，然后 eager 模式 prefill、采样第一个 token、循环重放解码图并用 FlashInfer 采样，遇到结束符后登记这一块的视觉区间；右侧是训练用掩码、rollout 和部署用物理淘汰的同一条规则|900](../asset/thinkstream-streaming-engine-2026-12-20.svg)

几项技术各管一件事：RCSM 决定哪些信息留在上下文里；KV 淘汰负责把不要的移出缓存；CUDA Graph 降低重复执行 GPU 计算时的调度开销；FlashAttention 让注意力算得快；FlashInfer 让采样等操作执行得快。

不用 CUDA Graph、用 PyTorch eager 模式解码时，CPU 要一个接一个地向 GPU 提交 kernel，每次提交都有调度开销；而自回归解码每生成一个 token 都重复执行高度相似的一组操作。CUDA Graph 把这组操作和依赖关系提前捕获下来，之后直接整体重放，省掉了 CPU 逐个提交的开销——**它通常不减少模型本身要做的数学运算量。** Prefill 用 eager 模式，是因为每个视频块的视觉 token 数可能不同，有时还追加了用户问题，张量形状在变；解码阶段每次只处理一个新 token、batch 也已确定，更容易捕获成可重复使用的图。这是一个实现选择，别的引擎也能用分桶、padding、分段图等方式优化变长 prefill。

论文正文有一处容易误读：它说 Decode-and-Prune 阶段"captured as a CUDA graph that performs token decoding together with KV cache pruning"，读起来像是解码和淘汰在同一张图里。但附录 Algorithm 1 和代码里实际是**两张独立的 CUDA Graph**：初始化时分别捕获解码图和淘汰图；每个新视频块到达时，窗口满了先重放淘汰图，再 eager prefill，然后循环重放解码图、在图外采样，直到结束符，最后更新视频窗口登记。解码图捕获的是单步前向（包括写 KV），淘汰图只在窗口达到容量时重放。

### 比 StreamingVLM 更有动力自己写引擎：强化学习

StreamingVLM 主要是 SFT，ThinkStream 用 GRPO，每条样本采样 8 条轨迹。设一条视频 100 个视频块、每块允许 20 个推理 token，光这一条样本的 8 条轨迹就可能生成 100 × 20 × 8 = 16,000 个推理 token，还不算格式标记、最终回答和视频输入的计算。整个训练反复执行"当前策略并行生成 8 条流式轨迹 → 持续 prefill、淘汰 KV、decode → 计算奖励 → GRPO 更新权重 → 下一轮采样"，**推理速度直接决定强化学习的训练成本**。作者在 GRPO 代码里直接创建自己的 `StreamingWindowInferenceEngine`，`batch_size` 就是轨迹组大小，`max_len=16384`。所以写这个引擎还有一个非常直接的目的：**在训练过程中，高效地模拟模型将来实际运行时的 RCSM 环境。**

训练侧还专门实现了对应的注意力：用 FlexAttention 定义视频滑动窗口掩码，最关键的一行是"可见 = 非视频 token，或者与当前块的距离小于窗口大小"，再与因果关系和有效输入取交集——文字 token 一直能被后面看到，视觉 token 只在窗口内能被看到。

| 阶段 | 怎样实现 RCSM |
|---|---|
| SFT、GRPO 参数更新 | 用注意力掩码让模型看不到过早的视觉 token |
| GRPO rollout | 推理过程中实际淘汰视觉 KV |
| 最终部署 | 继续用同样的视觉窗口和文字保留机制 |

**训练时靠逻辑屏蔽做到信息不可见，推理时靠物理淘汰做到信息不可见。** 这和 StreamingVLM 一脉相承，只是实现训练推理对齐的方式不同。

### 推理速度能超过 vLLM、SGLang 吗

论文 6.3 节的数据：batch 1 时 Transformers eager 30.06 tokens/s、自研引擎 154.07 tokens/s（5.13 倍）；batch 8 时 276.10 对 766.87（2.78 倍）。但对照组是标准 Transformers eager，论文没有和 vLLM、SGLang 在同等条件下直接比。用固定 batch 生成 8 条强化学习轨迹，和在生产环境里为 8 个随机到达、输入长度各不相同的用户持续服务，也是两回事。

| 场景 | 我的判断 |
|---|---|
| 复现 ThinkStream 论文 | 原生推理引擎最合适 |
| 研究新的 KV 淘汰机制 | 原生引擎非常方便 |
| 跑对应的 GRPO 强化学习 | 原生引擎有直接价值 |
| 通用多用户 VLM 服务 | vLLM、SGLang 更成熟 |
| 大规模并发、动态调度、量化、多机部署 | 优先成熟推理框架 |
| 把 ThinkStream 部署成企业级服务 | 值得考虑把特殊机制移植进成熟引擎 |

### vLLM-Omni 有没有对应的路线图

有，而且比我预期的更直接（以下状态截至 2026-12-20）。

**全双工开发路线图**：2026 年 10 月底提出的 [Roadmap: Full-Duplex Development for vLLM-Omni](https://github.com/vllm-project/vllm-omni/issues/9508) 在 JoyAI 部分写着"Support model-internal memory compression for continuous conversations longer than ten minutes, while retaining access to key information from earlier turns"（支持模型内部的记忆压缩，让连续对话超过十分钟，同时保留访问更早轮次关键信息的能力）；在 Qwen3-Omni 部分写着"Support long contexts and full-duplex conversation-history management"，并明确要"Add context-compression accuracy benchmarks to cover long conversations"。社区已经认识到三件事：长时间连续运行需要记忆压缩，压缩不能简单丢掉早期关键信息，需要专门的长期记忆准确性评测——和 ThinkStream 的研究目标明显重叠。这是路线图讨论，不代表所有事项都已完成。

**会话级上下文压缩**：[Session-level context compression for heterogeneous full-duplex pipelines](https://github.com/vllm-project/vllm-omni/issues/9234) 这份 RFC 讨论的问题比 ThinkStream 还复杂，因为一个会话里可能有多个模型阶段（负责理解的 Thinker、负责发声的 Talker 等），各自的上下文保留方式不同。RFC 当时列举了现状：MiniCPM-o 4.5 在分页 KV 层删掉中间一段并对留下的 Key 重新做 RoPE；Qwen3-Omni 保留最近 16 条消息和少量音频槽位；AURA 保留 45 轮视频后剥掉最旧 30 轮的像素、只留文字；PersonaPlex 只维护逐帧的模型状态。它提了一个很有价值的问题：负责理解的模型记住了某件事，负责发声的模型却已丢掉这段上下文，整个会话还算不算"记得"？用户中途打断，模型生成了整段文字但用户只听到前半段，历史摘要该记哪部分？这些已经涉及中篇讨论的实时打断和任务切换。相关的基础工作——[会话层统一的历史账本与各阶段视图](https://github.com/vllm-project/vllm-omni/pull/9441)——已在 11 月合入；不过这一层管的是会话历史和媒体信息，和 RCSM 在活跃 Transformer 序列里直接淘汰视觉 KV 不在同一层。

### 已经发布的实现里，有没有和 RCSM 类似的

有三个特别值得看：

- **JoyAI-VL-Interaction，语义记忆上最接近。** 10 月合入的 [bounded same-stage summary memory](https://github.com/vllm-project/vllm-omni/pull/8932) 实现了三级视觉记忆：近期原始帧 → 片段摘要（每段最多 100 帧）→ 每 5 段汇总成长期块，最多 15 块，用同一个已部署的 VLM 做中期和长期摘要。它和 RCSM 的差别值得研究：**ThinkStream 让执行任务时的推理本身就有记忆价值，不需要专门的摘要调用；JoyAI 专门安排额外的推理来整理记忆，分层摘要对历史大小有进一步控制。**
- **MiniCPM-o 4.5，底层 KV 管理最接近。** 9 月合入的块对齐 KV 滑动窗口和原地 Re-RoPE（读 StreamingVLM 时看过），实现了活跃会话里淘汰旧 KV、用 block table 调整映射、避免大规模搬移、对留下的 Key 原地重做 RoPE、保留持续需要的初始上下文；正式版还有 `context` 模式，保留 24 个近期单元和最多 500 个更早的模型文字 token。12 月 17 日又合入了[双片段保留](https://github.com/vllm-project/vllm-omni/pull/11868)：在既定预算内按画面变化和音频能量额外留最多两段更早的媒体 KV，默认关闭。对应的[需求讨论](https://github.com/vllm-project/vllm-omni/issues/10953)提了一个几乎和我上面一样的问题：会议中有人悄悄拿走了红杯子，几分钟后用户问"谁拿走了杯子"，相关画面可能早被淘汰，之前的对话里也没提过。
- **Qwen3-Omni，在推进历史摘要和常驻 KV。** 全双工路径里，11 月合入的[可替换的历史策略](https://github.com/vllm-project/vllm-omni/pull/9960)提供四种：`full_history`（默认，保留全部有效历史，超容量时报错）、`recent`（最近 16 条消息和有限的音频缓存）、`bounded_recent`（在 token 和媒体预算内保留最近的完整轮次）、`incremental`（有效摘要加选择性保留的原始轮次）。还有两个进行中的 PR：[稳定异步视频历史压缩](https://github.com/vllm-project/vllm-omni/pull/11730)（目标是稳定支持十分钟视频会话）和[在常驻的 Thinker KV 上持续追加对话轮次](https://github.com/vllm-project/vllm-omni/pull/9825)，一个解决历史怎样压缩，一个解决计算状态怎样持续存在和复用。两者结合会更接近 ThinkStream 需要的运行环境，但要复现 RCSM，仍需专门的模型训练、推理输出协议和选择性的视觉 KV 淘汰。

![旧画面被淘汰之前怎样留下有用的东西：ThinkStream 用模型生成的推理当记忆，MiniCPM-o 按画面变化和音频能量挑最多两段原始媒体 KV，JoyAI 做近期帧、片段摘要、长期摘要三级记忆；三者都绕不开在未来问题未知时做选择|900](../asset/thinkstream-three-memory-routes-2026-12-20.svg)

三条路各留了不同的东西：ThinkStream 留模型自己写的推理，MiniCPM-o 留挑出来的原始证据，JoyAI 留分层摘要。图下方的数字来自不同的评测（OVO-Bench、MemInStream 回放、16 题 Video-MME 子集），只能各自看，不能横向比。将来完全可以把三种机制组合起来。

### vLLM 核心层的进展

读 StreamingVLM 时看过的 [Bounded-memory video sessions RFC](https://github.com/vllm-project/vllm/issues/51948)，放到 ThinkStream 旁边看意义更清楚。其中[有界流式会话](https://github.com/vllm-project/vllm/pull/53876)这个 PR 明确写着"Positions: survivors keep theirs"——淘汰中间的 KV 后允许位置空间有空缺，不重新旋转留下的 Key，**和 ThinkStream 的做法非常像**。但它还多考虑了 ThinkStream 没充分展开的一步：位置持续增长、快要超出模型训练范围时，把剩下的有效上下文从位置 0 重新 prefill 一次再继续跑。相关的几个 PR（保留 attention sink 并淘汰中间 KV、活跃请求中按区间回收 KV block、持续视频输入的会话 API）截至 2026-12-20 都还没合入，回收 KV block 那个只提供按完整 block 回收的底层操作，有界会话的保留策略也没有实现 ThinkStream 的推理记忆规则，不能说正式版已经具备 RCSM。

### 要把 ThinkStream 接进 vLLM-Omni，改哪些模块

| 模块 | 要做的工作 | 难度 |
|---|---|---|
| 模型加载 | 加载 ThinkStream 训练过的 Qwen2.5-VL 权重 | 较低，需验证兼容性 |
| Tokenizer | 处理 `<think>`、`<silent>`、`<response>` 等标记 | 较低 |
| 视频预处理 | 按训练格式组织连续视频块和时间戳 | 中 |
| 双工插件 | 持续接收视频和用户指令，区分推理与对外响应 | 中 |
| 调度器 | 在同一个活跃请求里持续追加输入、维护跨轮状态 | 高 |
| KV Cache Manager | 跟踪并选择性淘汰视觉 KV，保留推理和文字 KV | 高，核心工作 |
| Block Table | 让视觉区间和分页 KV 正确映射、回收 | 高，核心工作 |
| 位置编号 / M-RoPE | 物理位置压缩的同时延续逻辑位置 | 高 |
| 注意力后端 | 保证留下的 KV 和有效长度能被正确读取 | 中到高 |
| CUDA Graph | 复用现有图机制，适配缓存更新和调度 | 中到高 |
| 采样 | 实现每段推理的预算和结束条件 | 中 |
| 长期上下文管理 | 处理历史推理文字不断累积的问题 | 高 |
| 结果验证 | 和原生实现对比生成内容、记忆和响应时机 | 高 |

如果由 vLLM-Omni 原生支持 ThinkStream，我不会把作者那套 1,700 行的引擎原样搬进去——vLLM 已经有 GPU Model Runner、高性能注意力后端、CUDA Graph、分页 KV、请求调度、动态 batch、多卡并行和优化过的采样。**真正值得移植的是 ThinkStream 特有的运行语义**：Watch–Think–Speak 的输入输出协议、每段推理的 token 预算、按视频块识别和登记视觉 KV、只淘汰过期的视觉 KV而保留推理文字、跨视频块延续逻辑位置、持续的推理状态和响应决策。这些机制要和训练过的权重一起用；至于用 `torch.gather` 搬 KV 还是改分页缓存的 block table、要不要另外捕获淘汰图，都可以按目标框架重新选。只要模型拿到的有效上下文、位置表示和输出行为符合训练时的预期，就有机会换成更适合生产的实现。

### 两篇论文放在同一张技术地图上

| 技术问题 | StreamingVLM | ThinkStream | vLLM-Omni 社区进展 |
|---|---|---|---|
| 持续输入视频 | 支持 | 支持 | 已有多种实现 |
| 增量 prefill | 支持 | 支持 | 已有部分专用实现 |
| 历史 KV 复用 | 支持 | 支持 | 支持 |
| 活跃会话 KV 淘汰 | 支持 | 支持 | MiniCPM-o 已有，通用机制在推进 |
| 按模态淘汰 | 视觉和文字分开管 | 淘汰视觉、保留推理文字 | 有模型专用策略 |
| 淘汰后位置管理 | 连续 RoPE | 保留逻辑位置 | 已有 Re-RoPE，保留位置的方案在推进 |
| 主动决定响应 | 支持 | 支持 | MiniCPM-o、JoyAI 已有 |
| 推理文字充当记忆 | 主要利用解说文字 | 核心设计 | 没查到直接对应的实现 |
| 分层语义记忆 | 未重点研究 | 未重点研究 | JoyAI 已有 |
| CUDA Graph 优化 | 非论文核心 | 专用解码图与淘汰图 | 通用推理优化已有 |
| 长时间记忆压缩 | 固定窗口 | RCSM | 已进入明确的路线图 |
| 针对记忆和响应的强化学习 | 无 | 有 | 主要属于模型训练侧 |

读 StreamingVLM 时我的结论是：应该把它的流式推理机制做成 vLLM 里的一种推理模式。对 ThinkStream 我仍然这样判断，只是要多加一层。**StreamingVLM 主要改变了模型在运行时能看到哪些历史；ThinkStream 进一步训练模型决定，该主动生成哪些信息留给将来的自己用。** 为此它同时做了三方面的工作：

- **模型能力**：通过 SFT 和 RLVR 学会增量推理、形成语义记忆、选择响应时机；
- **运行规则**：通过 RCSM 规定哪些历史 KV 可以删、哪些必须留；
- **执行效率**：通过专用推理引擎、静态 KV、FlashAttention 和 CUDA Graph，让这些规则高效执行。

vLLM-Omni 社区在第三方面已经有比较成熟的通用基础设施，在第二方面推进得很快（MiniCPM-o 的分页 KV 管理、JoyAI 的长期摘要、Qwen3-Omni 的历史压缩）；第一方面仍然主要取决于模型开发者怎样设计和训练模型。想从推理框架角度继续深入，我会按顺序看三个项目：vLLM 的[有界流式会话](https://github.com/vllm-project/vllm/pull/53876)（怎样把持续输入、KV 淘汰和位置管理抽象成通用引擎能力）、vLLM-Omni 的[会话级上下文压缩 RFC](https://github.com/vllm-project/vllm-omni/issues/9234)（一个多模型、多阶段的实时会话该由谁管理记忆）、JoyAI 的[分层摘要记忆](https://github.com/vllm-project/vllm-omni/pull/8932)（已经进入推理框架的分层语义记忆是怎样实现的）。这三个和 ThinkStream 放在一起看，差不多就能看清流式多模态模型从论文走向通用推理基础设施，还要补齐哪些环节。

## 三、读完这两天的两篇

回到最开始的概括：**更积极的记忆压缩、底层执行方式的改造、SFT 加 RL、再改推理框架去适配**——这四件事在 ThinkStream 里是一个设计，而不是四个独立的改进。RCSM 定下了"只留推理、淘汰画面"的规则，RLVR 训练模型在这个规则下写出有用的推理，自研引擎让这个规则在训练 rollout 和部署时都能高效执行，FlexAttention 掩码保证训练时看到的上下文形状就是推理时的形状。

和昨天的 StreamingVLM 放在一起，我对"[模型能力有多少在权重里](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)"这个问题有了更细的答案。StreamingVLM 说明：同一份权重，运行规则一变，效果可以差很多，所以权重和运行时要一起设计。ThinkStream 再往前走一步：**运行规则不只是决定模型能看到什么，还反过来定义了模型要学会做什么**——因为旧画面一定会被删，模型才必须学会在删之前把有用的东西写下来；因为写下来的东西要在 RL 里被检验，数据设计才变成了定义能力的地方。对我自己的工作，最实际的启发有两条：做流式或长时间运行的 Agent 时，记忆不能只靠一种机制，模型写下的推理、挑出的原始证据、能回头重新读取的外部状态要分层配合；而要训练模型具备某种能力，先想清楚"什么样的任务，不具备这种能力就拿不到分"。

## 相关

- [论文阅读：Thinking in Streaming Video（上）](2026-12-20-Thinking-in-Streaming-Video（上）.md)
- [论文阅读：Thinking in Streaming Video（中）](2026-12-20-Thinking-in-Streaming-Video（中）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（总览）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（总览）.md)
- [论文阅读：StreamingVLM——Real-Time Understanding for Infinite Video Streams（中）](2026-12-19-StreamingVLM-Real-Time-Understanding-for-Infinite-Video-Streams（中）.md)
- [模型与执行框架协同设计（model-harness-codesign）](../wiki/concepts/model-harness-codesign.md)

## 参考

- [Thinking in Streaming Video](https://arxiv.org/html/2603.12938v1)（arXiv 2603.12938v1，ECCV 2026）
- [CASIA-IVA-Lab/ThinkStream](https://github.com/CASIA-IVA-Lab/ThinkStream)（官方代码，文中链接固定在提交 bd5dc28）
- [MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents](https://arxiv.org/abs/2506.15841)
- [LightThinker: Thinking Step-by-Step Compression](https://arxiv.org/abs/2502.15589)
- [OpenAI Compaction 文档](https://developers.openai.com/api/docs/guides/compaction)
- [Roadmap: Full-Duplex Development for vLLM-Omni](https://github.com/vllm-project/vllm-omni/issues/9508)
- [Session-level context compression for heterogeneous full-duplex pipelines](https://github.com/vllm-project/vllm-omni/issues/9234)
- [Bounded-memory video sessions RFC](https://github.com/vllm-project/vllm/issues/51948)（vLLM）
