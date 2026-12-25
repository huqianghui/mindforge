---
title: "在线学习（Online Learning）"
created: "2026-06-29"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - online-learning
  - control-theory
  - reinforcement-learning
  - harness-engineering
  - adaptive-control
aliases:
  - "在线学习"
  - "Online Learning"
  - "自适应控制"
  - "Adaptive Control"
related:
  - "[[cybernetics-agent-design]]"
  - "[[harness-engineering]]"
  - "[[negative-feedback]]"
  - "[[reinforcement-learning]]"
  - "[[compute-locus-spectrum]]"
  - "[[agent-harness]]"
---

# 在线学习（Online Learning）

## 摘要

在线学习（Online Learning）是 AI Agent 概念辨析里最容易和「控制论 / 强化学习 / 训练优化」混为一谈的一个——它的独特之处在于**同时跑两个反馈回路**：快回路改行为（控制论范畴，不动参数）、慢回路改参数（学习范畴，延迟生效）。换句话说它把外部控制器写进了模型内部，因此**不能归为 Harness**——Harness 的定义就是「外部控制器，不改模型参数」。在控制论里它有一个精确的对应概念：**自适应控制（Adaptive Control）**——系统在运行中调整自身参数。区分一个操作是 Harness 还是在线学习只需一条硬标准：**有没有改模型参数**？prompt 改写 / tool retry / memory / RAG / self-reflection 全是「不改参数 → Harness（伪在线学习）」；LoRA 热更新 / 在线 policy gradient / weight editing 才是「改参数 → 真在线学习」。当前 LLM Agent 生态绝大多数是「纯 Harness」，这不是技术落后而是工程务实——在线学习的三个致命问题（不稳定、不可控、灾难性遗忘）让行业普遍选择 `Harness-First > Offline Training > Online Learning > RL` 的优先级。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[online-learning-c01]] 在线学习是双回路混合系统，不能归为 Harness（待验证 · active）
- [[online-learning-c02]] 区分 Harness 与学习的硬标准——有没有改模型参数（待验证 · active）
- [[online-learning-c03]] 行业选择 Harness-First，因为在线学习有三个致命问题（待验证 · active）
- [[online-learning-c04]] 真正前沿的问题是用 Harness 模拟 learning（待验证 · active）
- [[online-learning-c05]] 「改没改参数」硬标准只判「结果存哪」，不否认 RL 计算在发生（可用 · active）
- [[online-learning-c06]] 更细的判据是「学到的知识存在哪」——存储位面（可用 · active）
- [[online-learning-c07]] LifeSkill「理论在线、工程离线」——真在线学习的部署形态是异步/延迟（可用 · active）
- [[online-learning-c08]] 真机遥操作纠正的持续学习对应 RLHF，但反馈信号来自物理世界、采集成本差量级（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cybernetics-agent-design-c10]] 判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后（待验证 · active）
- [[recursive-self-improvement-c11]] RSI 里只有在运行中改模型权重的那一支属于在线学习——不改权重的自我改进落在 harness 层，按配方分轮离线训练也不算（待验证 · active）
- [[reinforcement-learning-c08]] 经典 RL 把「策略改进」与「参数更新」焊死，JitRL 证明二者可拆开（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[agent-harness]]：[[online-learning-c01]]、[[online-learning-c02]]、[[online-learning-c03]]、[[online-learning-c04]]
- 本页 `contrasts` [[reinforcement-learning]]：[[online-learning-c05]]、[[reinforcement-learning-c08]]
- 本页 `part-of` [[cybernetics-agent-design]]：[[cybernetics-agent-design-c10]]
- [[reinforcement-learning]] `contrasts` 本页：[[online-learning-c05]]、[[reinforcement-learning-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-04-17：从控制论词源辨析角度首次厘清在线学习 = 双回路混合系统 = 自适应控制，与 Harness/RL/训练的边界。
- 2026-07-07：从 JitRL / LifeSkill 两篇论文解读补充三条 Claim——硬标准只判"结果存哪"、更细的"存储位面"判据、LifeSkill"理论在线工程离线"与"适应延迟"判据。硬标准被 stress-test 后校准为"粗糙但有用的投影"，不再是唯一判据。
- 2026-09-06：镜像边类型矛盾修复——本页原声明 `[[continual-self-improving-ai]] — contrasts`，对方页同时声明 `[[online-learning]] — extends`，两侧描述文字一致但类型矛盾。采纳检测方建议：删除本页 contrasts 行，保留对方页 extends 单侧声明（有向关系只在 source 侧声明一次）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 7

## 关联概念

- [[reinforcement-learning]] — `contrasts` RL 只改参数（慢回路），在线学习同时改行为+参数（双回路）；在线学习的慢回路可以是在线 policy gradient
- [[cybernetics-agent-design]] — `part-of` 在线学习是控制论四概念辨析（控制论/RL/优化/在线学习）的一档，对应控制论中的自适应控制
- [[negative-feedback]] — `uses` 在线学习的快回路就是负反馈控制（error → correction，不改参数）
- [[harness-engineering]] — `contrasts` Harness 是外部控制器不改参数，在线学习把控制器写进模型内部改参数；伪在线学习（memory/RAG/reflection）本质仍是 harness
- [[agent-harness]] — `contrasts` 学习改模型参数、harness 不改；分界看学到的结果存在哪里

## 来源日记

- [[控制论相关概念澄清]] — 在线学习双回路、自适应控制、硬判断标准、伪在线学习、三个致命问题、Harness-First 优先级
- [[控制论与科学方法论]] — 控制论五层框架，在线学习作为运行时改参数层的定位
- [[2026-03-21-The-Bitter-Lesson]] — RL 背景下的 learning vs harness 边界

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 online-learning `part-of` cybernetics-agent-design｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 093a93c4
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 online-learning `contrasts` compute-locus-spectrum｜—｜退役关系 [[online-learning]] `contrasts` [[compute-locus-spectrum]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0982f9ad
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[online-learning]] `contrasts` [[harness-engineering]]｜—｜批准关系 [[online-learning]] `contrasts` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0982f9ad
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[online-learning]] `uses` [[negative-feedback]]｜—｜批准关系 [[online-learning]] `uses` [[negative-feedback]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0982f9ad
