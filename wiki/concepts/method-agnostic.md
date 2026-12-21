---
title: "method-agnostic（方法无关设计）"
created: "2026-07-02"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent-training
  - architecture
aliases:
  - "方法无关"
  - "换算法只换槽位"
  - "method-agnostic 设计"
related:
  - "[[agent-lightning]]"
  - "[[verl]]"
  - "[[bitter-lesson]]"
  - "[[skillopt]]"
  - "[[environment-agnostic]]"
---

# method-agnostic（方法无关设计）

## 摘要

**method-agnostic** 是一种优化框架的设计原则：把「优化方法」从「被优化对象」中彻底剥离，使得更换方法（如 APO↔SFT↔RL）退化为**更换一个槽位**，而非重写整个框架。它的兑现处不在算法本身，而在一条居中的**控制平面（store / buffer）**——生产者（rollout/runner）与消费者（algorithm）通过它解耦通信，各自只认接口不认对方实现。

这个原则最完整的落地是 [[agent-lightning]]：你提供「领域零件」（agent 逻辑 + reward grader + 数据集），框架提供「基础设施 + 算法」，换优化方法时 **agent 代码与 reward 一行不改**，只换 `algorithm/` 出口槽位。它支撑起「APO → SFT → RL」由轻到重的三级优化阶梯，也是它区别于纯 prompt 工具（如 DSPy）的差异化价值。同一形状在不同层反复出现：[[verl]] 让「算法替换成为配置问题」（PPO/GRPO/RLHF 可插拔），[[skillopt]] 让「换 environment 不换 algorithm」——共同构成一条 "agnostic 设计脊柱"。

## Claims

### Claim: method-agnostic 的定义是「换方法只换槽位，agent 与 reward 不改」
- **ID**：method-agnostic-c01
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06
- **最近更新**：2026-07-02
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：method-agnostic

> Agent Lightning 是一个 method-agnostic 的 agent 优化训练框架：换优化方法（APO↔SFT↔RL）只换 `algorithm` 槽位，agent 代码与 reward grader 一行不改。这把「升级优化能力」从"换框架/重写"降级为"换槽位"，是 method-agnostic 的核心承诺。

### Claim: 接缝是 adapter——同一份 trace，不同算法用不同消费方式（0.x 版本）
- **ID**：method-agnostic-c02
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：Agent Lightning v1.0 README 以 API Gateway 取代 adapter 叙述：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 降级）**：限定为 0.x 版本的 adapter 接缝
>
> 以下为原记录：
> 同一份 trace，APO 走 `TraceToMessages`（看对话），RL/SFT 走 `TraceToTriplet`（取训练样本）。algorithm 是「消费者」，只通过 store 与 runner（生产者）解耦通信——换优化方法 = 换 algorithm 出口槽位，rollout / reward / store 一行不改。这是 method-agnostic 从"口号"变成"接缝"的具体位置。

### Claim: store（控制平面）是 method-agnostic 能成立的物理基础（0.x 设计）
- **ID**：method-agnostic-c03
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 降级——依据：依据：v1.0 README 架构不再列 Store：https://github.com/microsoft/agent-lightning（v1.0 README 架构：Trainer 跑 verl+vLLM / API Gateway / Rollout Controller）

> **现行结论（2026-11-07 降级）**：限定为 0.x 的 store 设计；method-agnostic 原则本身不变
>
> 以下为原记录：
> 自定义算法不依赖内置 `APO`/`VERL` 类，自己写优化循环，核心接入契约就是一组 store 动作（`enqueue_rollout` 等 5 个）。store 不是被动存储，而是 runner↔algorithm 之间的协调中枢——正因为有这个居中的控制平面，生产者与消费者才能各自替换而互不影响。没有 store，method-agnostic 只是愿望；有了 store，它才有物理支点。

### Claim: 三级阶梯（APO→SFT→RL）共享同一份 reward，只是消费方式不同
- **ID**：method-agnostic-c04
- **来源**：[[automatic-prompt-optimization]]、[[rejection-sampling-finetuning]]
- **首次出现**：2026-06
- **最近更新**：2026-07-02
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：APO SFT RL 共享 reward

> method-agnostic 阶梯由轻到重：APO（不动权重，`sorted()[:beam_width]` 用 reward 排序选 prompt）→ SFT/RAFT（用 reward 筛轨迹做微调，改权重）→ RL（用 reward 当梯度信号）。三者共享同一份 grader/reward，差异只在"如何消费 reward"。这证明 method-agnostic 不是三个独立系统的拼接，而是一份 reward 的三种读法。

### Claim: 「让算法替换成为配置问题」是同一原则在 infra 层的表达
- **ID**：method-agnostic-c05
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06
- **最近更新**：2026-11-23
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-23 修订（来源更正）——依据：[[Agent-Lightning系列07：强化学习与VERL入门]] §2.1「VERL 的三个核心特征」原文"VERL 把算法与执行引擎解耦——PPO、GRPO、RLHF、RLVR 都是可插拔的配置项，其设计哲学是'让算法替换成为一个配置问题'。这与 agent-lightning 在更上层追求的 method-agnostic 一脉相承"，与本 Claim 逐句对得上；原来源标题在 git 历史中从未存在

> VERL 的算法与执行引擎解耦——PPO/GRPO/RLHF/RLVR 皆为可插拔配置项，"让算法替换成为一个配置问题"，与 agent-lightning 上层的 method-agnostic 一脉相承。区别是层次：agent-lightning 在 RL infra 之上做"换优化方法"，VERL 在 RL 引擎内部做"换 RL 算法"。同一个"解耦+插槽"形状在不同抽象层各出现一次。

### Claim: environment-agnostic 是 method-agnostic 的环境侧孪生
- **ID**：method-agnostic-c06
- **来源**：[[skillopt]]
- **首次出现**：2026-07
- **最近更新**：2026-07-02
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：environment-agnostic SkillOpt

> SkillOpt 的 `ReflACTTrainer.train()` 编排六阶段流水线，但不认识任何 benchmark——所有 rollout/数据加载通过 `EnvAdapter` 接口回调。接新任务不改 trainer，只写一个 adapter。这与 agent-lightning "换算法只换槽位"同构，区别是这里换的是 **environment** 不是 algorithm。两者共同揭示：把"什么会变"隔离进一个契约层，是让框架长期可扩展的通用手法。

## 冲突与演进

- **来源更正（2026-11-23 /revalidate）**：1 条修订。「让算法替换成为配置问题」一条的来源原写作"Agent Lightning系列03：推理与训练的分野——VERL架构拆解"，git 历史里没有这个标题，系列 03 的原标题也与此不同，是 07-02 抽取时记错的出处；实际出处是系列 07，内容核对无误，结论不变。11-07 那次复核判"长效"时依据的是这个不存在的来源，当时的判定作废，以本次为准。

- **母概念归口（2026-07-02）**：method-agnostic 此前散落在 7 个 wiki 页（agent-lightning / verl / reinforcement-learning / rejection-sampling-finetuning / automatic-prompt-optimization / skillopt / prompt-optimization-tool-selection）作为论据，但无归口页。本次抽为独立概念页，上述页面通过 `part-of` / `grounds` 关联到此。
- **层次澄清**：method-agnostic（换优化方法）、VERL 的算法可插拔（换 RL 算法）、environment-agnostic（换环境）三者是**同一原则在不同抽象层的实例**，不是同一层的竞争关系。本页作为"agnostic 设计脊柱"的母概念收束三者。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4

## 关联概念

- [[bitter-lesson]] — `implements` method-agnostic 阶梯让优化方法可随算力升级，体现"计算胜过人工设计"
- [[agent-lightning]] — `part-of` method-agnostic 是 agent-lightning 的核心设计原则，本页是该原则的归口
- [[verl]] — `contrasts` VERL 在 RL 引擎内部实现"算法可插拔"，是同一原则在更低一层的表达

> 反向入边（在对方页面声明，此处仅备注不重复建边）：[[automatic-prompt-optimization]] 与 [[rejection-sampling-finetuning]] 各以 `part-of` 指向本页（三级阶梯的两档）；[[prompt-optimization-tool-selection]] 以 method-agnostic 是否用得上作为选型关键。

<!-- relation-type: implements / grounds / extends / constrains / contrasts / part-of / uses / produces -->
- [[skillopt]] — `contrasts` environment-agnostic 是 method-agnostic 的环境侧孪生（换环境 vs 换算法）
- [[environment-agnostic]] — `contrasts` 环境侧孪生：method-agnostic 解耦"用什么方法优化"（换算法只换槽位），environment-agnostic 解耦"在什么任务上优化"（接新环境只写 adapter）——同一 agnostic 原则的两个正交轴

## 来源日记

- 归口自 agent-lightning 系列 02/03/07/08 与 SkillOpt 源码篇，非单篇日记，故不列具体日记条目。
