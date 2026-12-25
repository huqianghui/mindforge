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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[method-agnostic-c01]] method-agnostic 的定义是「换方法只换槽位，agent 与 reward 不改」（待验证 · active）
- [[method-agnostic-c02]] 接缝是 adapter——同一份 trace，不同算法用不同消费方式（0.x 版本）（可用 · active）
- [[method-agnostic-c03]] store（控制平面）是 method-agnostic 能成立的物理基础（0.x 设计）（可用 · active）
- [[method-agnostic-c04]] 三级阶梯（APO→SFT→RL）共享同一份 reward，只是消费方式不同（待验证 · active）
- [[method-agnostic-c05]] 「让算法替换成为配置问题」是同一原则在 infra 层的表达（待验证 · active）
- [[method-agnostic-c06]] environment-agnostic 是 method-agnostic 的环境侧孪生（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-lightning-c02]] method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）（可用 · active）

**说明本页关联的 Claim**

- [[agent-lightning]] `implements` 本页：[[agent-lightning-c02]]
- [[environment-agnostic]] `contrasts` 本页：[[method-agnostic-c06]]
- 本页 `contrasts` [[environment-agnostic]]：[[method-agnostic-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- **来源更正（2026-11-23 /revalidate）**：1 条修订。「让算法替换成为配置问题」一条的来源原写作"Agent Lightning系列03：推理与训练的分野——VERL架构拆解"，git 历史里没有这个标题，系列 03 的原标题也与此不同，是 07-02 抽取时记错的出处；实际出处是系列 07，内容核对无误，结论不变。11-07 那次复核判"长效"时依据的是这个不存在的来源，当时的判定作废，以本次为准。

- **母概念归口（2026-07-02）**：method-agnostic 此前散落在 7 个 wiki 页（agent-lightning / verl / reinforcement-learning / rejection-sampling-finetuning / automatic-prompt-optimization / skillopt / prompt-optimization-tool-selection）作为论据，但无归口页。本次抽为独立概念页，上述页面通过 `part-of` / `grounds` 关联到此。
- **层次澄清**：method-agnostic（换优化方法）、VERL 的算法可插拔（换 RL 算法）、environment-agnostic（换环境）三者是**同一原则在不同抽象层的实例**，不是同一层的竞争关系。本页作为"agnostic 设计脊柱"的母概念收束三者。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4

## 关联概念

- [[bitter-lesson]] — `implements` method-agnostic 阶梯让优化方法可随算力升级，体现"计算胜过人工设计"（候选）
- [[verl]] — `contrasts` VERL 在 RL 引擎内部实现"算法可插拔"，是同一原则在更低一层的表达（候选）

> 反向入边（在对方页面声明，此处仅备注不重复建边）：[[automatic-prompt-optimization]] 与 [[rejection-sampling-finetuning]] 各以 `part-of` 指向本页（三级阶梯的两档）；[[prompt-optimization-tool-selection]] 以 method-agnostic 是否用得上作为选型关键。

<!-- relation-type: implements / grounds / extends / constrains / contrasts / part-of / uses / produces -->
- [[skillopt]] — `contrasts` environment-agnostic 是 method-agnostic 的环境侧孪生（换环境 vs 换算法）（候选）
- [[environment-agnostic]] — `contrasts` 环境侧孪生：method-agnostic 解耦"用什么方法优化"（换算法只换槽位），environment-agnostic 解耦"在什么任务上优化"（接新环境只写 adapter）——同一 agnostic 原则的两个正交轴

## 来源日记

- 归口自 agent-lightning 系列 02/03/07/08 与 SkillOpt 源码篇，非单篇日记，故不列具体日记条目。

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 method-agnostic `part-of` agent-lightning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 54f6961f
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 method-agnostic `contrasts` skillopt｜—｜改为候选 [[method-agnostic]] `contrasts` [[skillopt]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c16d0919
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 method-agnostic `contrasts` verl｜—｜改为候选 [[method-agnostic]] `contrasts` [[verl]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ad04ac1f
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 method-agnostic `implements` bitter-lesson｜—｜改为候选 [[method-agnostic]] `implements` [[bitter-lesson]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d1da4e38
