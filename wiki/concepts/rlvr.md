---
title: "RLVR (Reinforcement Learning with Verifiable Rewards)"
created: "2026-12-18"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - reinforcement-learning
  - post-training
  - verifier
  - reward-design
aliases:
  - "可验证奖励强化学习"
  - "RLVR"
  - "验证器驱动的后训练"
  - "Verifier-driven Post-training"
related:
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[process-reward-model]]"
  - "[[reward-design-three-inputs]]"
  - "[[generation-evaluation-separation]]"
  - "[[model-harness-codesign]]"
  - "[[llm-as-a-judge]]"
---

# RLVR（可验证奖励强化学习）

## 摘要

RLVR 是 LLM 强化学习里 reward 由**程序化验证器**直接给出的那一类：数学答案对不对、代码过不过测试、渲染图像不像目标图、仿真里阻力降没降。它和 RLHF 的区别在 reward 的来源——RLHF 用人对两条回复的偏好训练出一个 learned reward model，给主观分；RLVR 不需要 reward model，验证器给客观信号。两者再加 TypeSafe 的 RLCD（以参考概率分布为目标）构成三种 reward 来源，对照放在 [[reinforcement-learning]] 与 [[system-one-model]]。

它能成立靠一个不对称：解题难、判题易。写出通过所有测试的代码很难，跑一遍测试几秒钟。只要这个不对称存在，就能让模型在大量题目上反复尝试、按验证结果更新，把"偶尔做对"拉成"稳定做对"。代价也由同一个不对称决定：**只有写得出验证器的任务才有信号**，验证器量化不了的维度，后训练帮不上；验证器本身的偏差（代理指标、仿真近似）会被优化器放大。

## Claims

### Claim: RLVR 的前提是"解题难、判题易"的不对称——reward 来自程序化验证器，不需要 learned reward model；覆盖面因此等于"写得出验证器的任务"
- **ID**：rlvr-c01
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]、[[FinOps系列02：数据飞轮与RSI]]、[[Agent-Lightning系列07：强化学习与VERL入门]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-12-18
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）

> 编程、数学、渲染比对、物理仿真都有自动、便宜、准确的判题器，RL 就能把推理时靠多次采样才找到的好答案在训练时找到并写进权重（与 [[rejection-sampling-finetuning]] 的 pass@k→pass@1 是同一数据哲学，区别只在更新机制）。FinOps 02 把同一条线放到业务上：报税有 accept/reject、数据录入能对源单据，这些"too bad to be useful"栏的任务反而 reward 最充足；"客服回复是否得体"没有验证器，只能退回 [[llm-as-a-judge]]，即 RLHF 的推理时版本。工程上的两个限制（覆盖面、真实信号延迟且稀疏需要近端代理）见 [[process-reward-model]]。

### Claim: 验证器的边界就是能力的边界——CG 建模、PCB、编程、机器人对训练者是同一件事：各有确定、可量化、能自动跑的验证环境；验证器量化不了的，模型就不在那上面变强
- **ID**：rlvr-c02
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 6.3 Astra 进步最明显的四个领域在行业上互不相干，共同点是验证环境：CG 有"渲染结果对参考图"的视觉特征差距，编程有测试，PCB 有设计规则检查，机器人有仿真。由此推出 CG 上"给参考图能精确复刻、从零设计质感一般"——有参考图才有奖励，"设计得好"没有量化定义，模型学到的是"像"不是"好"。这一条是对后训练路线的解释性判断：四领域的划分与"复刻强、从零弱"的观察来自解读视频与作者自己的使用，OpenAI 未公布 6.3 的后训练细节；版本号从 6.2 到 6.3 而非 GPT-7 也只是旁证。

### Claim: 目标本身就能当监督信号——CodingDINO 不需要标准答案代码，reward 只看执行是否成功与渲染是否像目标；硬规则是失败一律 0 分
- **ID**：rlvr-c03
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.8
- **状态**：active
- **证据类型**：实验论文

> 2026-12-18 打开论文 HTML 版核对（[arXiv 2611.40817 v2](https://arxiv.org/html/2611.40817v2) §7.3 与训练设置）：对每对目标图与渲染图，冻结的 DINOv2-L 与 DINOv3-L/16 编码整帧，取最后一层 CLS token 的余弦相似度；Three.js 与 Blender 另用 Depth Anything V2 Small 估相对深度，归一化后比一致性；GRPO 对每个目标比较 8 条 rollout，执行失败的 episode 以 0 分进入组内比较。基座 Qwen3.8-27B，先用 DeepSeek-V4.1-Flash 生成并验证过的轨迹做 SFT，再做多轮 agentic RL。这是 RLVR 在感知型任务上的一个完整公开样本：验证器是"执行器 + 冻结的视觉编码器"，不是规则或单测。

### Claim: 仿真器就是验证器、工作流就是训练任务——OpenAI 把流体、结构、机器人的仿真优化做成训练任务，未见任务上内部模型给更多推理时间后 0.26→0.52，Astra 停在 0.21~0.25
- **ID**：rlvr-c04
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.6
- **状态**：active
- **证据类型**：产品与服务

> 2026-12-18 打开 OpenAI 博客 [How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra) 全文核对：未见任务包括整车降阻、承受多种载荷的自行车车架、能操作物体的机械手，产出用仿真工具按功能目标打分，数字与文章一致。限定条件要一起记：是未发布的内部模型、厂商自报、仿真打分而非实物；它说明的是方向（仿真优化工作流可以直接当 RLVR 环境），不是可复现的基准结果。同一篇博客也给出了反面：用代理模型（surrogate）加速评估后，agent 可能找到钻代理误差而非真正改善气动的设计——验证器的偏差会被优化放大，见 [[reward-design-three-inputs]]。

## 冲突与演进

- 2026-12-18：建页，解除 2026-09-28 HOLD。当时阈值是"第 3 篇独立深入 RLVR 机制的文章"；09-28 计入的两篇是 FinOps 系列 02（第五节 RLHF / RLVR 两栏对照与两个工程限制）与 TypeSafe Jev（第二节 RLHF / RLVR / RLCD 三方对照），Agent Lightning 系列 07 只有一段定义。《GPT-6.3 Astra 升级背后的后训练逻辑》第二~五节整篇讲验证器驱动后训练，且不属于前两篇的系列，满足阈值。已有的 RLHF / RLVR 对照与 GRPO / RLVR 数据流两条 Claim 留在 [[reinforcement-learning]]，工程限制留在 [[process-reward-model]]，本页不重复。

## 关联概念

- [[reinforcement-learning]] — `part-of` LLM RL 按 reward 来源分出的一支（另两支是 RLHF 与 RLCD）
- [[rejection-sampling-finetuning]] — `contrasts` 同一数据哲学（验证器挑出好答案写进权重），RAFT 用 SFT 更新、RLVR 用策略梯度
- [[process-reward-model]] — `uses` 终点信号延迟稀疏时用 PRM 作近端代理
- [[generation-evaluation-separation]] — `implements` 生成由策略做、判定交给独立验证器，是分离原则在训练循环里的落点
- [[model-harness-codesign]] — `grounds` 厂商拿得到验证器的推理端循环会被后训练内化，harness 的价值往评估侧移
- [[llm-as-a-judge]] — `contrasts` 写不出验证器的任务退回 judge 打分，即 RLHF 的推理时版本

## 来源日记

- [[2026-12-16-周三]] — 整理 GPT-6.3 Astra 后训练解读成文
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 解题难判题易、四领域一套验证环境、马自达代理指标反转、CodingDINO 的 reward 与单次保留 85.4%
- [[FinOps系列02：数据飞轮与RSI]] — RLHF 与 RLVR 对应两栏、覆盖面与延迟稀疏两个工程限制
- [[TypeSafe-Jev：可校准的决策原语]] — RLHF / RLVR / RLCD 三种 reward 来源
- [[Agent-Lightning系列07：强化学习与VERL入门]] — RLVR 定义与 VERL 中的可插拔位置
