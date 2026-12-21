---
title: "强化学习（Reinforcement Learning）"
created: "2026-04-17"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - ai-theory
  - reinforcement-learning
  - machine-learning
  - agent
aliases:
  - "强化学习"
  - "Reinforcement Learning"
  - "RL"
related:
  - "[[rl-infra-framework-selection]]"
  - "[[agent-lightning]]"
  - "[[agent-paradigms]]"
  - "[[automatic-prompt-optimization]]"
  - "[[bitter-lesson]]"
  - "[[continual-self-improving-ai]]"
  - "[[harness-engineering]]"
  - "[[online-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[skillopt]]"
  - "[[world-model]]"
  - "[[rlvr]]"
---

# 强化学习（Reinforcement Learning）

## 摘要

强化学习（Reinforcement Learning, RL）是机器学习的一个分支，核心思想是 Agent 通过与环境交互（trial-and-error）自主学习策略。Rich Sutton 是 RL 领域最重要的奠基人，其核心贡献包括 TD Learning、Policy Gradient、Dyna 架构。

RL Agent 与 LLM Agent 共享"观察 → 决策 → 行动 → 反馈 → 循环"的基本骨架，但在学习机制、环境假设和决策方式上有本质差异。理解这种差异是理解"Harness 本质是对缺失学习能力的工程补偿"这一洞察的基础。

## Claims

### Claim: RL 的核心贡献是 Search + Learning 的统一
- **ID**：reinforcement-learning-c01
- **来源**：[[2026-03-21-The-Bitter-Lesson]]
- **首次出现**：2026-03-21
- **最近更新**：2026-07-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Sutton 刻意把 Search 和 Learning 并列为"两种利用算力的方法"。在 AlphaZero 中，Search（MCTS）和 Learning（self-play 训练神经网络）同时使用、相互增强——这种 search + learning 的结合是利用算力的最高形态。

### Claim: RL Agent 与 LLM Agent 是"同一个词，两种实体"
- **ID**：reinforcement-learning-c02
- **来源**：[[2026-03-21-The-Bitter-Lesson]]
- **首次出现**：2026-03-21
- **最近更新**：2026-07-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 两者共享观察-决策-行动-反馈循环，但 RL Agent 通过梯度更新内化经验（权重变化），LLM Agent 依赖外部 Harness 提供知识和约束（无权重更新）。这解释了为什么 LLM Agent 需要如此庞大的 Harness——它是对缺失学习能力的工程补偿。**范围限定（2026-07-18 补）**：此区分特指经典/参数化 RL；梯度更新是 RL 式策略改进的**充分而非必要条件**——见本页 JitRL Claim（"经典 RL 把策略改进与参数更新焊死，JitRL 证明二者可拆开"）：JitRL 不改参数、只在外部 memory + advantage 上做非参数策略改进，仍是货真价实的 RL（广义策略迭代 GPI 的一个实例）。判据落在"学到的知识存哪"而非"改没改参数"，参见 [[online-learning]]。

### Claim: Bitter Lesson 不是 RL 论文而是 AI 方法论论文
- **ID**：reinforcement-learning-c03
- **来源**：[[2026-03-21-The-Bitter-Lesson]]
- **首次出现**：2026-03-21
- **最近更新**：2026-07-06
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Sutton 从 RL 研究出发，但发现"计算终将胜出"这个规律在所有 AI 子领域都成立。RL 只是他得出这个结论的起点——Bitter Lesson 的适用范围远超 RL。

### Claim: LLM RL 的四种形态——PPO/GRPO/RLHF/RLVR，最终都收敛到 rollout↔training 交替
- **ID**：reinforcement-learning-c04
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 大模型语境下 RL 主要四种形态：PPO（actor+critic 两套网络，RLHF 标准内核）、GRPO（组内相对优势替代独立 critic、省显存，近年主流）、RLHF（奖励来自人类偏好训练的奖励模型）、RLVR（奖励来自可自动验证规则如数学答案/代码通过测试，无需奖励模型，Agent 场景最常用）。算法层差异最终都收敛到同一工程结构：生成数据（rollout）与更新模型（training）两阶段交替。与 SFT 的本质分野：SFT 模仿正样本、便宜稳定但受限于已有能力；RL 用试错探索换更高上界，代价是最贵、最不稳。

### Claim: Rollout 与 Epoch 是两个维度——数据采集 vs 优化，不是层级关系
- **ID**：reinforcement-learning-c05
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Rollout 属数据采集维度（Agent 实际执行了多少次任务，一条"提问→Search→Observation→Answer"即一条 rollout，`1000 rollouts` = 采集 1000 条轨迹）；Epoch 属优化维度（采集到的数据被反复学习几遍，`epoch 3` = 这批轨迹训练 3 次）。监督学习对应物：rollout ≈ sample/trajectory 而非 epoch。标准流程先后关系：收集 rollouts（policy_v1 产 1000 条轨迹）→ 计算 reward → 训练（这 1000 条跑 epoch1→2→3）。这也是 RL 日志刻意分 `Collect Rollouts` 与 `Optimize Epochs` 两段统计的原因，是读懂"rollout 与 training 解耦"的前提。

### Claim: Agent 时代 RL 是分布式系统问题而非算法问题——单轮→多步轨迹的分水岭
- **ID**：reinforcement-learning-c06
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-06-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 传统 RLHF 假设单轮交互（`prompt→model→output→reward→update`，同步简单）；Agent 真实执行是多步轨迹（思考→调工具→观察→再决策→…→最终答案获 reward），具备四个传统 RL 不具备的特征：多轮、有状态、异步、依赖外部环境（API/DB/浏览器/代码执行器）。这四个特征使瓶颈从「算法」迁移到「基础设施」：rollout 占 80~90% 时间、需 training-rollout 解耦避免 GPU 互相空转。由此 Agent RL 的本质升维——不再是「怎么写 PPO loss」，而是「rollout 机制 + 训练推理解耦 + 分布式编排」的系统问题，框架选型（见 [[verl]]/[[slime-rl-framework]]）几乎必然建立在分布式基础设施架构之上。

### Claim: 广义策略迭代（GPI）是 RL 的中轴——策略评估 + 策略改进交替迭代
- **ID**：reinforcement-learning-c07
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 广义策略迭代（Generalized Policy Iteration, GPI）是 Sutton & Barto 那本书的中轴：任何 RL 方法都可拆成两步交替——**策略评估**（估计当前策略的 $V/Q$）+ **策略改进**（依 $Q$ 让策略更贪心），反复迭代直到收敛。绝大多数 RL 算法都是 GPI 的某种实例，差别只在"评估怎么做、改进怎么做、在哪个空间迭代"。JitRL 就是教科书级的 GPI，只是搬到推理期、且非参数：策略评估 = memory 上 kNN 的蒙特卡洛回报平均（非参数 MC policy evaluation），策略改进 = $z'=z+\beta\hat A$（KL 正则的改进步），迭代 = memory 越攒越准策略持续改进。所以它是"以 LLM logits 作为 base-policy 先验的、非参数（近乎 tabular）的强化学习"。

### Claim: 经典 RL 把「策略改进」与「参数更新」焊死，JitRL 证明二者可拆开
- **ID**：reinforcement-learning-c08
- **来源**：[[2026-07-06-CL-RL全景与JitRL]]
- **首次出现**：2026-07-07
- **最近更新**：2026-07-07
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> "一个方法自称 learning 却不改参数"之所以绕，是两个不同问题被混成一个：**轴 A**（在不在做 RL 式的策略改进？）与**轴 B**（改进有没有写回参数？）。经典 RL 的信条是"通过改参数来改进策略"——两轴焊成一件事。JitRL 把它们撬开：保留 RL 的大脑（advantage-based 改进目标），扔掉 RL 惯用的身体（对权重求梯度），把学到的东西存进外部持久 memory、只在 logits 上瞬时生效。所以 [[online-learning]] 那条"改没改参数"的硬标准只在回答轴 B（结果存哪），从不是在说"这里没有 RL 计算"。这也接上一个更细的判据：判断学习的关键不只是"改没改参数"，而是"学到的知识存在哪"（见 [[online-learning]] 的存储位面 Claim）。

### Claim: GRPO/RLVR 数据流不变量——一条样本两个消费方，prompt 进 rollout、ground truth 只活在 reward 函数
- **ID**：reinforcement-learning-c09
- **来源**：[[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]]
- **首次出现**：2026-07-14
- **最近更新**：2026-07-14
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> RLVR 式训练（GRPO 为代表）的数据流有一条跨框架不变量：**同一条样本被两个消费方分食**——`prompt`（问题）流向 rollout 引擎让 policy 生成 k 个候选；`ground truth`（标准答案）**从不进模型上下文**，只作为 reward 函数的参数用于判分。这与 SFT 的"prompt+response 一起进 loss"根本不同——RL 里答案是评分键不是模仿目标（与 [[rejection-sampling-finetuning]] 的"target 是评分键"同一原理在 RL 端的表达）。工程证据（ms-swift GRPO）：数据集需要 `solution` 列，该列通过 kwargs 透传给自定义 reward 函数而不进 chat template；且 reward 函数按**行式对齐**配对——第 i 个 completion 对应第 i 行的 solution，数据框架（如 pandas `orient` 参数）一旦破坏行序，reward 就静默错配（分数还在算、但配对全错，训练照跑不报错）。同一不变量在 verl 里的对应物是 reward pipeline 的 `data_source + ground_truth` 字段约定。读任何 RL 框架的数据格式文档时，先问"哪列进模型、哪列进 reward"即可快速定位。

### Claim: 世界模型概念在 RL 中成型——model-based/model-free 之分、交叉的三档深度、L2→L4 数据飞轮裂缝
- **ID**：reinforcement-learning-c10
- **来源**：[[世界模型系列01：世界模型不是一种架构]]、[[世界模型系列03：世界模型与强化学习的边界]]、[[落地实践系列02：自动驾驶与世界模型]]、[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 世界模型最早在 RL 里成型（Ha & Schmidhuber 2018、Dreamer 系列）：用学出来的"可微分环境代理"替代真实环境训练策略，省掉昂贵交互。与 RL 共享 MDP 词汇表但学不同函数：RL 学 π(a|s)（怎么得高分），世界模型学 P(s'|s,a)（世界怎么变）；model-free RL 从头到尾不学世界模型。交叉三档深度：reward 浅则推理时给想象轨迹打分（MPC/CEM，不训练任何东西）、中则在想象里训练 actor-critic（Dreamer，模型自带 reward 头）、深则由 reward/value 直接定义模型训练目标（MuZero value equivalence）；不变分界：预测误差训练"世界怎么变"、reward 训练"什么算好"。产业侧：L2→L4 数据飞轮的裂缝——L2 量产数据学的是 human driving distribution 而非"我该怎么开"，必须插入 World Model+Simulation+RL 环节（驾驶数据天然自带 observation→action→consequence 三元组，是 action-conditioned 模型的理想形态）。真机侧：π0.6/π*0.6 的 RECAP 转向真机经验 RL，与软件 Agent 的 APO→SFT→RL 阶梯平行（先模仿/监督做扎实再上强化信号；其"从经验学习"含人工纠正+离线迭代，非部署中实时更新）。


### Claim: exploration 的三个搜索空间与"采样太贵→离线复用"母题——Dream-RSI 是 off-policy evaluation 的退化特例
- **ID**：reinforcement-learning-c11
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **置信度**：0.6
- **状态**：active

> "exploration"在 RL 里至少有三个搜索空间：状态-动作序列空间、策略参数空间、经验-数据空间——含义各不同；Dream-RSI 的 exploration policy 属第一个（=搜索控制策略），优化它本身可形式化为 meta-MDP（state=discovery tree/action=扩哪个分支+预算/reward=发现质量），落进 learning to search / metareasoning 传统。OPE（off-policy evaluation，属 offline RL）：用已记录轨迹评估未跑过的策略，经典方法需 importance sampling 修正随机转移（IS/WIS/DR/FQE，偏差-方差权衡）；Dream-RSI 是其退化特例——确定性转移免 IS、零估计误差、只剩 coverage 约束（对应 offline RL 的 OOD action，CQL/IQL 用悲观主义处理）。母题："采样太贵所以离线复用已有轨迹"在权重层与搜索策略层是同一件事——PPO ratio+clip 就是 off-policy 修正、GRPO 组内复用同理、agent-lightning/verl 的存在动机一字不差，区别只在优化对象（模型权重 vs 搜索策略代码）。（论文初读，replay objective/防作弊机制未精读，置信度留低）

### Claim: RLHF 与 RLVR 的区别恰是 AI"好用/不好用"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标
- **ID**：reinforcement-learning-c12
- **来源**：[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 对照：reward 来源（人对回复的主观偏好训成 learned reward model vs 程序化验证器直接给 correct/incorrect）、性质（连续主观可被 reward hacking vs 二值客观难投机但覆盖有限）、训练出的能力（让人满意即"辅助" vs 得到正确答案即"完成任务"）、对应栏（左栏人当场看一眼点个赞即验收 vs 右栏有 ground truth）、产品阶段（Copilot/Cowork 人在环给偏好 vs 迈向 Super App 前提）。TypeSafe 创始人（RLHF 早期核心研究者之一）演讲总结四句：we optimized for assistance / don't have AI make decisions with stakes / other paths than RLHF / Automation is coming soon™——第一句是原因（左栏不是 LLM 碰巧擅长而是训练目标直接投影），第二句是训练目标的边界而非智能的边界（stakes 可量化为错误成本 × 失败率），第三句指向 RLVR（[[cost-per-task]] 公式第二项人工验证由此可压到接近零），第四句的 ™ 是自嘲（自动化是逐任务跨阈值的过程不是时间点）。RLVR 两个工程限制：覆盖面（写不出验证器的任务只能退回 LLM judge）与延迟稀疏（需 [[process-reward-model]] / 规则校验 / 抽样复核作近端代理）。第三条路 RLCD（Reinforcement Learning for Calibrated Decisions）：问"这个决策上概率分布应是什么"，reward 来自参考概率分布（当前为前沿模型共识），优化出校准过的不确定性——比 RLVR 覆盖宽、正确性保证弱（见 [[confidence-calibration]]）。

## 冲突与演进

- 2026-03-21：从 Bitter Lesson 角度首次系统对比 RL Agent 与 LLM Agent。
- 2026-06-29：从 agent-lightning 系列 07 补充 LLM RL 四形态、Rollout vs Epoch 维度辨析、Agent RL=系统问题的分水岭，并关联 VERL/Slime 两大 RL infra 框架。
- 2026-07-07：从 JitRL 论文解读补充 GPI（RL 中轴）与"策略改进 vs 参数更新可拆开"两条 Claim，接入 [[advantage-function]] 基础构造页与 [[online-learning]] 存储位面判据。
- 2026-07-14：从 ms-swift 全景文补 GRPO/RLVR 数据流不变量 Claim——一条样本两个消费方（prompt→rollout、ground truth→reward 函数），行式对齐配对是静默错配的高危点。
- 2026-09-06：镜像冗余边清理——删除本页指向 [[advantage-function]] 的 `uses` 行（对方页已声明 `part-of`，有向关系单侧保留）。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——RLHF/RLVR 从训练方法对照升到"决定 AI 在哪些任务上好用"的解释框架，并补 RLCD 为第三条训练目标；07-14 GRPO/RLVR 数据流 Claim 获应用侧续证。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 9
- 2026-12-18：新建子页 [[rlvr]]（解除 09-28 HOLD）；本页 RLHF / RLVR 对照与 GRPO / RLVR 数据流两条 Claim 保留，子页收验证器边界、目标即监督、仿真器即验证器三条。

## 关联概念

- [[rl-infra-framework-selection]] — `part-of` RL 基建框架选型的决策页
- [[bitter-lesson]] — `grounds` RL 是 Bitter Lesson 的经验来源（Search + Learning 统一）
- [[continual-self-improving-ai]] — `extends` 自我改进方法试图赋予 LLM Agent 类 RL 的学习能力
- [[agent-paradigms]] — `grounds` RL 的 trial-and-error 是 Agent 范式的理论起点
- [[harness-engineering]] — `contrasts` Harness 是 LLM Agent 对 RL 学习能力缺失的工程补偿
- [[rejection-sampling-finetuning]] — `contrasts` RAFT 用 reward 只过滤不进梯度，是"RL 的数据哲学 + SFT 的更新机制"，SFT 到顶后升级到 RL
- [[automatic-prompt-optimization]] — `contrasts` APO 把 reward 用于离线 prompt 搜索，RL 把 reward 当梯度信号；同属 method-agnostic 阶梯
- [[agent-lightning]] — `part-of` VERL（RL）是 agent-lightning 内置算法，三级阶梯最高级，需 SFT warmup
- [[online-learning]] — `contrasts` RL 只改参数，在线学习同时改行为+参数（双回路）；在线学习的慢回路可以是在线 policy gradient
- [[skillopt]] — `contrasts` SkillOpt 把分数当选择/门控信号（离散筛选），RL 把 reward 当梯度信号（连续参数更新）
- [[world-model]] — `contrasts` 共享 MDP 词汇表但学不同函数：RL 学 π(a|s)，世界模型学 P(s'|s,a)；交叉有三档深度（MPC/Dreamer/MuZero）
- [[rlvr]] — `part-of` 子项：reward 来自程序化验证器的一支，与 RLHF、RLCD 按 reward 来源并列

## 来源日记

- [[2026-03-21-The-Bitter-Lesson]] — Section 二-三 RL 的核心贡献与 RL/LLM Agent 对比
- [[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]] — GRPO 数据格式、solution 列 kwargs 透传、行式对齐 reward 配对
- [[FinOps系列02：数据飞轮与RSI]] — RLHF vs RLVR 五维对照表、演讲四句逐句对齐、RLVR 两个工程限制（2026-09-26）
- [[TypeSafe-Jev：可校准的决策原语]] — RLHF / RLVR / RLCD 三目标对照、RLCD 参考分布来源（2026-09-27）
