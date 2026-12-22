---
title: GPT-6.3 Astra 升级背后的后训练逻辑
created: 2026-12-16
tags:
  - AI
  - post-training
  - reinforcement-learning
  - verifier
  - reward-design
  - CodingDINO
  - agent-harness
  - benchmark
description: 从 GPT-6.3 Astra 三周迭代、马自达整车阻力反转和 CodingDINO 单次生成保留 85.4% 三件事，看后训练如何把推理端的多轮循环压进权重，以及验证器的边界如何决定能力的边界
---

# GPT-6.3 Astra 升级背后的后训练逻辑

12 月 11 日 OpenAI 发布 GPT-6.3 Astra，距离 6.2 Astra 上线不到一个月。社交媒体照例沸腾了几天，我看了「数字黑魔法」的解读视频（[揭秘：GPT-6.3 Astra 升级背后的真正原因](https://www.youtube.com/watch?v=e5HOkPh9-wo)），觉得他抓住了一条值得认真对待的线：这次升级的来源是后训练，而后训练的边界由验证器决定。把这条线和我这半年在 agent-lightning、SkillOpt 上做的事对起来，几件原本零散的事串成了一篇。文中的数字我都回到 OpenAI 博客和论文原文核对过，和视频转述有出入的地方以原文为准。

## 一、6.3 不是 7：小版本号背后是后训练

先把发布事实摆清楚。GPT-6.3 Astra 于 2026 年 12 月 11 日上线 ChatGPT、Codex 和 API，前一代 6.2 Astra 是 11 月 17 日发布的。API 价格没动，仍是每百万 token 输入 8 美元、输出 40 美元。新增的两项能力是持续模式（persistent mode，单个请求最长跑 24 小时）和原生的音频、视频理解。OpenAI 自己强调的进步方向是 coding、视觉设计和专业工作，点名提到把 3D 零件转成 2D 工程图、PCB 布线这类工程任务。

版本号只从 6.2 跳到 6.3，而不是 GPT-7，说明基础模型没有大换，专业能力的跃升主要来自后训练。这一点视频是推断，我认同，而且有一个旁证：6.2 Astra 发布稿里引用了 Higgsfield AI CEO Alex Mashrabov 的话，他们内部的 3D 生成评测中 6.2 Astra 有 73% 的情况一次达标，而 GPT-6 Astra 要三轮以上迭代。这是合作方的内部评测，不是公开 benchmark，但方向很清楚：原来要多轮尝试才偶尔做到的事，正在变成一次就稳定做到。6.3 是这条曲线的下一个点。

## 二、后训练能做什么：解题难，判题易

2025 年 DeepSeek R1 把这条路线讲透了：基础模型已经具备某种能力，只是不稳定；只要有一个自动、便宜、准确的判题器，就可以让模型在大量题目上反复尝试，答对给奖励，答错不给，用 RL 把「偶尔对」拉成「稳定对」。

底层的不对称是「解题很难，判断答案对错相对容易」。编程里写出通过所有测试的代码很难，但跑一遍测试几秒钟；3D 建模里写出和参考图一致的 Blender 脚本很难，但渲染出来比一下视觉特征很便宜。只要这个不对称存在，RL 就有用武之地。

值得强调的一点是：RL 在这里并没有凭空教会模型新东西。它做的是把「搜索」从推理时搬到训练时——原来在推理端靠多次采样加挑选才能找到的那个好答案，训练时找到后直接写进权重，推理时一次就输出。我在[拒绝采样微调](../../../wiki/concepts/rejection-sampling-finetuning.md)那页记过同一个判断：把 pass@k 压成 pass@1，把搜索成本内化进权重。GRPO 和 RSFT 的区别只在更新机制，数据哲学是一样的。

## 三、四个领域、一套假说

6.3 Astra 进步最明显的四个领域——计算机图形（CG）建模、PCB 电路设计、编程、机器人——在人看来是四个互不相干的行业，在训练者看来是同一件事：每个领域都有一个确定、可量化、能自动跑的验证环境。

![四个领域、一套训练假说：每个领域的验证环境、奖励信号与验证器覆盖不到的地方|900](../../../asset/verifier-four-domains-2026-12-16.svg)

每张卡片最下面那一格才是重点。验证器能量化什么，模型就在什么上变强；验证器量化不了的，后训练帮不上忙。

## 四、验证器的边界就是能力的边界

两个证据，一个来自 CG，一个来自汽车工程。

**CG 领域复刻强、从零设计弱。** 给参考图时 6.3 Astra 能精确复刻，不给参考图从零设计时质感明显一般。原因不在模型，在奖励信号的来源：CG 后训练的奖励是「渲染结果 vs 参考图」的视觉特征差距，有参考图才有奖励。没有参考图时，「设计得好」没有量化定义，训练信号就断了。模型学到的是「像」，不是「好」。

**马自达的车头面板。** OpenAI 在 12 月 9 日的博客 [How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra) 里记录了一个很诚实的反转。他们让 Astra 优化 face upper（连接格栅和引擎盖的面板），指标选的是局部总压损失（local total-pressure deficit），衡量气流经过车头时损失了多少能量。约 24 小时里 Astra 试了几十个设计，找到一个比量产件局部压力损失低 12.8% 的方案，安装点不变、外扩幅度受限，一切合规。然后马自达工程师用 STAR-CCM+ 做整车高精度瞬态仿真：车头的改善保住了，整车总阻力反而上升。原因是车头气流带走的能量更多，被导向车身两侧，最后卷进车尾扰乱了尾流，车尾新增的阻力压过了车头的收益。

![马自达车头面板：局部总压损失降 12.8%，整车阻力反而上升|900](../../../asset/mazda-face-upper-drag-reversal-2026-12-16.svg)

模型严格执行了给它的优化目标，错的是目标本身：局部代理指标一旦被当成最终目标，优化器一定会找到让代理涨、目标不涨甚至反转的路。这就是我在 [Reward 设计三份输入与两本账分家](../../../wiki/methods/reward-design-three-inputs.md)里反复碰到的问题——优化用的 reward 和验收用的指标不是一回事，两本账必须分开记。马自达这个案例把它放大到了整车物理的尺度。

OpenAI 的后续做法也值得记：既然单部件优化会被整车反噬，就改成四组、每组四个 agent 的团队各自负责车身不同区域，通过共享留言板交换发现，最后组合出一个估计降阻 9.3% 的方案。注意两点：驱动这些 agent 的是未发布的内部模型，9.3% 仍然是仿真估计，不是风洞或实车数据。OpenAI 自己给出的结论是：生成设计变快以后，瓶颈转移到了评估——怎样可靠地判断整车物理。

同一篇博客还透露了一个方向：他们把流体力学、结构力学、机器人三类「通过仿真做优化」的工作流做成训练任务，训练一个内部模型。在训练中没见过的任务（整车降阻、承受多种载荷的自行车车架、能操作物体的机械手）上，给更多推理时间后内部模型的平均分从 0.26 升到 0.52，而 Astra 停在 0.21 到 0.25。仍是内部模型加仿真打分，但说明「仿真器就是验证器，工作流就是训练任务」这条路 OpenAI 已经在走。

## 五、CodingDINO：多轮循环内化进权重的实证

OpenAI 的内部模型看不到细节，CodingDINO 补上了这一块。论文 [CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning](https://arxiv.org/abs/2611.40817)（2026 年 11 月 30 日）由小鹏、北京大学、香港大学、中科院、清华、港科大（广州）、新加坡国立大学联合完成，[代码](https://github.com/Skywalker-yqz/CodingDINO)按 Apache 2.0 开源，权重放在 Hugging Face。它把「验证器驱动后训练」的整条链路都公开了。

做法分三步：

1. **基座与冷启动。** 从 Qwen3.8-27B 出发，先用 DeepSeek-V4.1-Flash 生成并验证过的轨迹做 SFT，让模型学会在 harness 里干活的基本动作。
2. **统一 harness。** 一套 harness 执行并渲染 SVG、HTML、Three.js、Blender 和动画程序，返回渲染图和执行诊断。模型的工具是查目录、读文件、打补丁、跑 shell、渲染、看图、提交。默认预算是 100 次模型调用、100 次工具调用、6 次渲染。
3. **多轮 agentic RL。** 用 GRPO，每个 prompt 采 8 条 rollout。奖励规则很硬：执行失败，或者没有在成功渲染后提交，一律 0 分；成功提交的，取 DINOv2-L 和 DINOv3-L 对目标图与渲染图的特征相似度均值，Three.js 和 Blender 再加相对深度一致性作为等权的第三项，视频按匹配时间戳取平均。整个过程不需要标准答案代码——目标图本身就是监督信号，这是它借 DINO 之名的原因。

![CodingDINO：训练时在写、渲染、比对、奖励、更新的循环里学，推理时同一份权重多轮与单次共用，单次保留 85.4%|900](../../../asset/codingdino-loop-internalization-2026-12-16.svg)

结果里真正重要的不是它在六个 benchmark、12 项主指标里拿了 10 项第一，而是 CodingDINO-Single 这个变体：同一份权重，推理时不看渲染、只生成一次，平均保留了多轮版本 85.4% 的质量，首稿在 12 项里有 10 项超过老师模型。也就是说，训练时在循环里学到的东西，大部分已经存进权重，推理时不转循环也在。仍然需要多轮的是那些元素会动、轮廓要精确对齐的地方：动画速度指标从 0.241 提到 0.371，图表边缘 F1 从 0.341 提到 0.510。带交互的推理 token 成本也比老师模型低 5 到 7 倍——循环少转了几圈。

这件事我读起来格外亲切，因为它正是我在 Blender 系列里用 MCP 让模型「写脚本、渲染、看图、改」那条路的训练版。推理端的循环和训练端的内化，差别可以归结为谁付 token、什么时候付、能力留在哪里：

| | 推理端多轮循环（harness） | 训练端内化（后训练） |
|---|---|---|
| 搜索成本谁付 | 每次调用的用户 | 训练一次，所有用户摊 |
| 验证器何时参与 | 每次推理都要跑 | 只在训练时跑 |
| 能力存在哪 | harness 代码和 prompt | 模型权重 |
| 换模型后 | 循环还在，效果重新调 | 能力随权重走，harness 可以变薄 |
| 适用前提 | 验证器能在线跑得起 | 验证器能大规模离线跑 |

## 六、对做 harness 的人意味着什么

视频给了一个判断：靠推理端「草稿、校验、修改」循环的简单 harness，窗口期只剩 6 到 12 个月，之后会被厂商的后训练内化。我的看法更具体一些。会被吃掉的，是那些验证器本身便宜、公开、厂商也拿得到的循环——编译、单元测试、渲染比对、物理仿真。CodingDINO 证明这类循环可以压进一个 27B 模型，OpenAI 更没有理由不做。留下来的，是验证器在你手里、厂商拿不到的那部分：业务口径、客户数据、领域专家的判断、私有评估集。

这和我在 [Agent = Model + Harness](../../tool/Agent=Model+Harness.md) 里写的「接口层差异可以推理时适配，能力层差异不能」是同一件事的另一面：能力层正在被后训练吞并，harness 的价值往评估和数据那一端移。[Model-Harness Codesign](../../../wiki/concepts/model-harness-codesign.md) 页上说第一方绑定的优势在训练时对齐，现在看这个优势会继续扩大——厂商有验证器的领域，它在训练时就把 harness 的活干了。

落到我自己的事上：

- **评估集是唯一不会被下一个模型版本抹掉的资产。** [Prompt 优化系列 02：成熟度阶梯](../agent-lightning/Prompt优化系列02：成熟度阶梯.md)里 L2 以上的门槛一直是评估集和 reward 质量，不是优化算法。今天这句话的分量更重了：APO、SkillOpt、SFT、RL 这些手段每一代都在变，但「我这个场景里什么算对」的那份判据，只有我自己能定义，而且每次换模型都用得上。
- **先把 reward 做稳再谈训练。** 马自达的反转和我在客户侧看到的 APO 摆动是同一个病：评估噪声和代理指标偏差。[从 Evaluator 到 Reward Function](../evaluation/从Evaluator到Reward-Function.md) 里的分层思路在这里直接适用——验收分逐字节不动，优化 reward 单独设计，两边定期对账。
- **工具层面。** CodingDINO 是目前「验证器驱动后训练」最完整的公开样本，harness、reward、SFT、RL、评测六个 benchmark 的代码全在一个仓库里。视频还提到几家托管平台（Fireworks AI 支持用 Python 写自定义验证器、Google Cloud 的 Gemini 调优支持自定义 reward、Thinking Machines 的 Tinker 提供远端 GPU 加自定义训练逻辑），这几家当前的具体能力我没有逐个核对。我的选择仍是 verl 本地自控，理由在 [RL 基础设施框架选型](../../../wiki/decisions/rl-infra-framework-selection.md)里写过：自主可控，不引入新的厂商依赖。

## 七、接下来两件事

**学 CodingDINO。** 先跑通 harness 推理（vLLM 服务加渲染沙箱），用自己的图和视频试 SVG、Three.js、Blender 三种任务；再读 reward 计算和 GRPO 配置，看「渲染一致性 reward」的结构能不能搬到我自己的任务上。它和 [Agent Lightning 系列 08](../agent-lightning/Agent-Lightning系列08：RL实战.md) 里的 calc_x 是同一条阶梯上的两级：calc_x 是单轮工具调用加确定性答案，CodingDINO 是多轮 agent 加感知型 reward。

**给自己建一套 benchmark 测试集。** 每次新模型出来，社交媒体的热度是指数的，技术进步是线性的，没有自己的尺子就只能跟着热度走。初步想按我的日常分几组：语音 agent（打断、全双工、工具调用时机）、RAG 与本体问答（黄金集已有雏形）、coding agent 的 harness 任务（fan-out 横评用的那组任务）、知识编译（从文章抽 Claim 的准确率）。每组三五十条、带明确判据，先人工判，再逐步换成自动验证器。顺序和训练正好反过来：先有尺子，再谈优化。

## 相关

- [Agent = Model + Harness](../../tool/Agent=Model+Harness.md)——模型是引擎、harness 是整辆车，以及第一方绑定为什么可能是结构性最优
- [Agent Lightning 系列 08：RL 实战](../agent-lightning/Agent-Lightning系列08：RL实战.md)——verl 上的第一个 RL 实跑
- [Prompt 优化系列 02：成熟度阶梯](../agent-lightning/Prompt优化系列02：成熟度阶梯.md)——评估集是从 L1 到 L2 的门槛
- [从 Evaluator 到 Reward Function](../evaluation/从Evaluator到Reward-Function.md)——验收与优化两套指标的分层
- [SkillOpt 系列 04：APO 与 SkillOpt 联合展望](../SkillOpt/SkillOpt系列04：APO与SkillOpt联合展望.md)——reward 先天错配的溯源与改良
- [Blender 系列 01：为什么是 Blender](../../tool/3D-blender/Blender系列01：为什么是Blender.md)——推理端「写脚本、渲染、看图、改」的那条路
- Wiki：[强化学习](../../../wiki/concepts/reinforcement-learning.md)、[拒绝采样微调](../../../wiki/concepts/rejection-sampling-finetuning.md)、[生成-评估分离](../../../wiki/concepts/generation-evaluation-separation.md)、[Model-Harness Codesign](../../../wiki/concepts/model-harness-codesign.md)、[Reward 设计三份输入](../../../wiki/methods/reward-design-three-inputs.md)、[RL 基础设施框架选型](../../../wiki/decisions/rl-infra-framework-selection.md)

## 来源

- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra)（OpenAI，2026-12-11）
- [How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra)（OpenAI，2026-12-09）
- [CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning](https://arxiv.org/abs/2611.40817)（arXiv 2611.40817，2026-11-30）；[GitHub 仓库](https://github.com/Skywalker-yqz/CodingDINO)；[项目页](https://skywalker-yqz.github.io/CodingDINO/)
- [揭秘：GPT-6.3 Astra 升级背后的真正原因](https://www.youtube.com/watch?v=e5HOkPh9-wo)（数字黑魔法，视频）
