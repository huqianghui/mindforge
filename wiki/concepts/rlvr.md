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
  - "[[prompt-optimization-maturity-ladder]]"
---

# RLVR（可验证奖励强化学习）

## 摘要

RLVR 是 LLM 强化学习里 reward 由**程序化验证器**直接给出的那一类：数学答案对不对、代码过不过测试、渲染图像不像目标图、仿真里阻力降没降。它和 RLHF 的区别在 reward 的来源——RLHF 用人对两条回复的偏好训练出一个 learned reward model，给主观分；RLVR 不需要 reward model，验证器给客观信号。两者再加 TypeSafe 的 RLCD（以参考概率分布为目标）构成三种 reward 来源，对照放在 [[reinforcement-learning]] 与 [[system-one-model]]。

它能成立靠一个不对称：解题难、判题易。写出通过所有测试的代码很难，跑一遍测试几秒钟。只要这个不对称存在，就能让模型在大量题目上反复尝试、按验证结果更新，把"偶尔做对"拉成"稳定做对"。代价也由同一个不对称决定：**只有写得出验证器的任务才有信号**，验证器量化不了的维度，后训练帮不上；验证器本身的偏差（代理指标、仿真近似）会被优化器放大。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rlvr-c01]] RLVR 的前提是"解题难、判题易"的不对称——reward 来自程序化验证器，不需要 learned reward model；覆盖面因此等于"写得出验证器的任务"（待验证 · active）
- [[rlvr-c02]] 验证器的边界就是能力的边界——CG 建模、PCB、编程、机器人对训练者是同一件事：各有确定、可量化、能自动跑的验证环境；验证器量化不了的，模型就不在那上面变强（待验证 · active）
- [[rlvr-c03]] 目标本身就能当监督信号——CodingDINO 不需要标准答案代码，reward 只看执行是否成功与渲染是否像目标；硬规则是失败一律 0 分（待验证 · active）
- [[rlvr-c04]] 仿真器就是验证器、工作流就是训练任务——OpenAI 把流体、结构、机器人的仿真优化做成训练任务，未见任务上内部模型给更多推理时间后 0.26→0.52，Astra 停在 0.21~0.25（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[process-reward-model-c03]] RLVR 信号在真实业务里延迟且稀疏（税务结论几个月后才回来、只在终点给分），PRM 与规则校验、抽样人工复核是三种近端代理——决定哪些右栏任务能靠飞轮迁栏（待验证 · active）
- [[prompt-optimization-maturity-ladder-c05]] 阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从"人改人看"退到"人定评估集、算法闭合回路"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知（待验证 · active）
- [[reinforcement-learning-c04]] LLM RL 的四种形态——PPO/GRPO/RLHF/RLVR，最终都收敛到 rollout↔training 交替（待验证 · active）
- [[reinforcement-learning-c09]] GRPO/RLVR 数据流不变量——一条样本两个消费方，prompt 进 rollout、ground truth 只活在 reward 函数（待验证 · active）
- [[reinforcement-learning-c12]] RLHF 与 RLVR 的区别恰是 AI"好用/不好用"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标（待验证 · active）
- [[reward-design-three-inputs-c07]] FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理（待验证 · active）

**说明本页关联的 Claim**

- [[reward-design-three-inputs]] `constrains` 本页：[[reward-design-three-inputs-c07]]
- 本页 `constrains` [[prompt-optimization-maturity-ladder]]：[[prompt-optimization-maturity-ladder-c05]]
- 本页 `is-a` [[reinforcement-learning]]：[[reinforcement-learning-c04]]、[[reinforcement-learning-c12]]
- 本页 `uses` [[process-reward-model]]：[[process-reward-model-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-18：建页，解除 2026-09-28 HOLD。当时阈值是"第 3 篇独立深入 RLVR 机制的文章"；09-28 计入的两篇是 FinOps 系列 02（第五节 RLHF / RLVR 两栏对照与两个工程限制）与 TypeSafe Jev（第二节 RLHF / RLVR / RLCD 三方对照），Agent Lightning 系列 07 只有一段定义。《GPT-6.3 Astra 升级背后的后训练逻辑》第二~五节整篇讲验证器驱动后训练，且不属于前两篇的系列，满足阈值。已有的 RLHF / RLVR 对照与 GRPO / RLVR 数据流两条 Claim 留在 [[reinforcement-learning]]，工程限制留在 [[process-reward-model]]，本页不重复。

## 关联概念

- [[reinforcement-learning]] — `is-a` 一种按 reward 来源划分的 LLM 强化学习（另两支是 RLHF 与 RLCD）
- [[process-reward-model]] — `uses` 终点信号延迟稀疏时用 PRM 作近端代理
- [[generation-evaluation-separation]] — `implements` 生成由策略做、判定交给独立验证器，是分离原则在训练循环里的落点
- [[model-harness-codesign]] — `grounds` 厂商拿得到验证器的推理端循环会被后训练内化，harness 的价值往评估侧移（候选）
- [[llm-as-a-judge]] — `contrasts` 写不出验证器的任务退回 judge 打分，即 RLHF 的推理时版本

## 关联方法

- [[prompt-optimization-maturity-ladder]] — `constrains` 有没有可验证的奖励，决定提示词优化能不能从 L1（LLM 评委主观分）升到 L2（客观分、算法闭合回路）

## 来源日记

- [[2026-12-16-周三]] — 整理 GPT-6.3 Astra 后训练解读成文
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 解题难判题易、四领域一套验证环境、马自达代理指标反转、CodingDINO 的 reward 与单次保留 85.4%
- [[FinOps系列02：数据飞轮与RSI]] — RLHF 与 RLVR 对应两栏、覆盖面与延迟稀疏两个工程限制
- [[TypeSafe-Jev：可校准的决策原语]] — RLHF / RLVR / RLCD 三种 reward 来源
- [[Agent-Lightning系列07：强化学习与VERL入门]] — RLVR 定义与 VERL 中的可插拔位置

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 rlvr `is-a` reinforcement-learning；去掉关系 rlvr `part-of` reinforcement-learning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f14dfcfc
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rlvr]] `contrasts` [[llm-as-a-judge]]｜—｜批准关系 [[rlvr]] `contrasts` [[llm-as-a-judge]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f14dfcfc
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rlvr]] `contrasts` [[rejection-sampling-finetuning]]｜—｜批准关系 [[rlvr]] `contrasts` [[rejection-sampling-finetuning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f14dfcfc
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 rlvr `grounds` model-harness-codesign｜—｜改为候选 [[rlvr]] `grounds` [[model-harness-codesign]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6d2ef87a
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rlvr]] `implements` [[generation-evaluation-separation]]｜—｜批准关系 [[rlvr]] `implements` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6d2ef87a
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 rlvr `contrasts` rejection-sampling-finetuning｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 6bf9389e
