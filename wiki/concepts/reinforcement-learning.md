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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[reinforcement-learning-c01]] RL 的核心贡献是 Search + Learning 的统一（可用 · active）
- [[reinforcement-learning-c02]] RL Agent 与 LLM Agent 是"同一个词，两种实体"（可用 · active）
- [[reinforcement-learning-c03]] Bitter Lesson 不是 RL 论文而是 AI 方法论论文（可用 · active）
- [[reinforcement-learning-c04]] LLM RL 的四种形态——PPO/GRPO/RLHF/RLVR，最终都收敛到 rollout↔training 交替（待验证 · active）
- [[reinforcement-learning-c05]] Rollout 与 Epoch 是两个维度——数据采集 vs 优化，不是层级关系（待验证 · active）
- [[reinforcement-learning-c06]] Agent 时代 RL 是分布式系统问题而非算法问题——单轮→多步轨迹的分水岭（待验证 · active）
- [[reinforcement-learning-c07]] 广义策略迭代（GPI）是 RL 的中轴——策略评估 + 策略改进交替迭代（可用 · active）
- [[reinforcement-learning-c08]] 经典 RL 把「策略改进」与「参数更新」焊死，JitRL 证明二者可拆开（可用 · active）
- [[reinforcement-learning-c09]] GRPO/RLVR 数据流不变量——一条样本两个消费方，prompt 进 rollout、ground truth 只活在 reward 函数（待验证 · active）
- [[reinforcement-learning-c10]] 世界模型概念在 RL 中成型——model-based/model-free 之分、交叉的三档深度、L2→L4 数据飞轮裂缝（待验证 · active）
- [[reinforcement-learning-c11]] exploration 的三个搜索空间与"采样太贵→离线复用"母题——Dream-RSI 是 off-policy evaluation 的退化特例（待验证 · active）
- [[reinforcement-learning-c12]] RLHF 与 RLVR 的区别恰是 AI"好用/不好用"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[online-learning-c05]] 「改没改参数」硬标准只判「结果存哪」，不否认 RL 计算在发生（可用 · active）

**说明本页关联的 Claim**

- [[bitter-lesson]] `grounds` 本页：[[reinforcement-learning-c03]]
- [[online-learning]] `contrasts` 本页：[[online-learning-c05]]、[[reinforcement-learning-c08]]
- 本页 `contrasts` [[online-learning]]：[[online-learning-c05]]、[[reinforcement-learning-c08]]
- 本页 `contrasts` [[world-model]]：[[reinforcement-learning-c10]]
- [[rlvr]] `is-a` 本页：[[reinforcement-learning-c04]]、[[reinforcement-learning-c12]]
- [[world-model]] `contrasts` 本页：[[reinforcement-learning-c10]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-03-21：从 Bitter Lesson 角度首次系统对比 RL Agent 与 LLM Agent。
- 2026-06-29：从 agent-lightning 系列 07 补充 LLM RL 四形态、Rollout vs Epoch 维度辨析、Agent RL=系统问题的分水岭，并关联 VERL/Slime 两大 RL infra 框架。
- 2026-07-07：从 JitRL 论文解读补充 GPI（RL 中轴）与"策略改进 vs 参数更新可拆开"两条 Claim，接入 [[advantage-function]] 基础构造页与 [[online-learning]] 存储位面判据。
- 2026-07-14：从 ms-swift 全景文补 GRPO/RLVR 数据流不变量 Claim——一条样本两个消费方（prompt→rollout、ground truth→reward 函数），行式对齐配对是静默错配的高危点。
- 2026-09-06：镜像冗余边清理——删除本页指向 [[advantage-function]] 的 `uses` 行（对方页已声明 `part-of`，有向关系单侧保留）。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——RLHF/RLVR 从训练方法对照升到"决定 AI 在哪些任务上好用"的解释框架，并补 RLCD 为第三条训练目标；07-14 GRPO/RLVR 数据流 Claim 获应用侧续证。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 9
- 2026-12-18：新建子页 [[rlvr]]（解除 09-28 HOLD）；本页 RLHF / RLVR 对照与 GRPO / RLVR 数据流两条 Claim 保留，子页收验证器边界、目标即监督、仿真器即验证器三条。
- 2026-12-21：按冲突 #6 修订指向 agent-lightning 的关联描述：补上"内置 APO + VERL 是 0.3.1 口径"；撤销误挂在 [[reinforcement-learning-c06]] 上的限定关系（该 Claim 并未提 agent-lightning，旧说法在关联描述里）

## 关联概念

- [[harness-engineering]] — `contrasts` Harness 是 LLM Agent 对 RL 学习能力缺失的工程补偿
- [[rejection-sampling-finetuning]] — `contrasts` RAFT 用 reward 只过滤不进梯度，是"RL 的数据哲学 + SFT 的更新机制"，SFT 到顶后升级到 RL
- [[automatic-prompt-optimization]] — `contrasts` APO 把 reward 用于离线 prompt 搜索，RL 把 reward 当梯度信号；同属 method-agnostic 阶梯
- [[online-learning]] — `contrasts` RL 只改参数，在线学习同时改行为+参数（双回路）；在线学习的慢回路可以是在线 policy gradient
- [[skillopt]] — `contrasts` SkillOpt 把分数当选择/门控信号（离散筛选），RL 把 reward 当梯度信号（连续参数更新）
- [[world-model]] — `contrasts` 共享 MDP 词汇表但学不同函数：RL 学 π(a|s)，世界模型学 P(s'|s,a)；交叉有三档深度（MPC/Dreamer/MuZero）
- [[rl-infra-framework-selection]] — `grounds` Agent RL 是系统问题而非算法问题，这是 RL 基建选型的理论根基

## 来源日记

- [[2026-03-21-The-Bitter-Lesson]] — Section 二-三 RL 的核心贡献与 RL/LLM Agent 对比
- [[ms-swift全景|ms-swift全景：魔搭一站式微调推理框架的命令体系、数据格式与同类框架对比]] — GRPO 数据格式、solution 列 kwargs 透传、行式对齐 reward 配对
- [[FinOps系列02：数据飞轮与RSI]] — RLHF vs RLVR 五维对照表、演讲四句逐句对齐、RLVR 两个工程限制（2026-09-26）
- [[TypeSafe-Jev：可校准的决策原语]] — RLHF / RLVR / RLCD 三目标对照、RLCD 参考分布来源（2026-09-27）

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 reinforcement-learning `grounds` rl-infra-framework-selection；去掉关系 reinforcement-learning `part-of` rl-infra-framework-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 b4f9adbc
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 reinforcement-learning `extends` continual-self-improving-ai；去掉关系 reinforcement-learning `part-of` agent-lightning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 6c7db8bd
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜去掉关系 reinforcement-learning `grounds` bitter-lesson｜—｜退役关系 [[reinforcement-learning]] `grounds` [[bitter-lesson]]：reinforcement-learning-c03 否定这个方向（Bitter Lesson 不是 RL 论文），改为 bitter-lesson grounds reinforcement-learning｜校验 ef247583
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reinforcement-learning]] `contrasts` [[automatic-prompt-optimization]]｜—｜批准关系 [[reinforcement-learning]] `contrasts` [[automatic-prompt-optimization]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef247583
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reinforcement-learning]] `contrasts` [[harness-engineering]]｜—｜批准关系 [[reinforcement-learning]] `contrasts` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef247583
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reinforcement-learning]] `contrasts` [[rejection-sampling-finetuning]]｜—｜批准关系 [[reinforcement-learning]] `contrasts` [[rejection-sampling-finetuning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef247583
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[reinforcement-learning]] `contrasts` [[skillopt]]｜—｜批准关系 [[reinforcement-learning]] `contrasts` [[skillopt]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef247583
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 reinforcement-learning `grounds` agent-paradigms｜—｜改为候选 [[reinforcement-learning]] `grounds` [[agent-paradigms]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 98549bd3
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 reinforcement-learning `grounds` agent-paradigms｜—｜退役 [[reinforcement-learning]] `grounds` [[agent-paradigms]]：RL 的 agent 会改参数，ReAct 类范式是推理时的循环结构，两个 agent 不是一回事（2026-12-28 /evolve-wiki 逐条确认）｜校验 4307a725
