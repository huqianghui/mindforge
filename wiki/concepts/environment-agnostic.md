---
title: "Environment-Agnostic（环境无关设计）"
created: "2026-07-16"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - agent-training
  - architecture
  - adapter-pattern
aliases:
  - "environment-agnostic"
  - "环境无关"
  - "EnvAdapter 契约"
related:
  - "[[agent-lightning]]"
  - "[[method-agnostic]]"
---

# Environment-Agnostic（环境无关设计）

## 摘要

Environment-agnostic 指训练/优化框架把"任务环境"完全隔离到单一 adapter 接缝之后：trainer 编排全部优化流水线但**不认识任何具体 benchmark**，接新任务不改 trainer、只写一个环境适配层（数据 schema、rollout 执行、打分）。它是 [[method-agnostic]]（换优化算法只换槽位）的**环境侧孪生**——一个解耦"用什么方法优化"，一个解耦"在什么任务上优化"，同一 agnostic 原则在两个正交轴上的实例。

两篇独立来源使其达建页门槛：SkillOpt 源码篇（系列01 §六）给出接口定义——`EnvAdapter` 四个 abstract 方法（`build_train_env`/`build_eval_env`/`rollout`/`get_task_types`），六阶段主循环全部通过回调消费环境；实战篇（系列03）用 video2frames 真实客户任务验证了这个契约的收益与暗面：显式契约可测试可调试，但接口之外的隐式要求会静默退化。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[environment-agnostic-c01]] 接新任务只写 EnvAdapter——trainer 零修改零 fork，所有框架要客户提供的东西本质相同：数据、执行、打分（可用 · active）
- [[environment-agnostic-c02]] 环境契约有隐式/显式两种形状——取舍是上手成本 vs 可排查性，交付客户长期维护选显式（待验证 · active）
- [[environment-agnostic-c03]] 显式契约也有暗面——接口之外的隐式要求会静默退化，"接口实现完"≠"数据流追通过"（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[method-agnostic-c06]] environment-agnostic 是 method-agnostic 的环境侧孪生（待验证 · active）
- [[skillopt-c04]] 代码骨架 = environment-agnostic 的六阶段主循环，接新任务只写 EnvAdapter（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[method-agnostic]]：[[method-agnostic-c06]]
- [[method-agnostic]] `contrasts` 本页：[[method-agnostic-c06]]
- [[skillopt]] `implements` 本页：[[skillopt-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-07-16：建页。候选自 2026-07-02 loop-harvest 提出（源码篇单篇引用挂起），系列03 实战篇提供第二篇深度引用（真实移植实证 + 显式/隐式契约取舍 + 静默 skip 事故）后达 2+ 门槛。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2、确认 1

## 关联概念

- [[method-agnostic]] — `contrasts` 环境侧孪生：method-agnostic 解耦"用什么方法优化"（换算法只换槽位），environment-agnostic 解耦"在什么任务上优化"（接新环境只写 adapter）——同一 agnostic 原则的两个正交轴

## 来源日记

- [[SkillOpt系列01：源码篇]] — EnvAdapter 四个 abstract 方法、六阶段主循环回调消费环境、与 method-agnostic 的同构关系
- [[SkillOpt系列03：提示词调优实战]] — video2frames 移植实证：组合根模式、五文件显式契约取舍、conversation.json 隐式契约静默 skip 事故

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 environment-agnostic `contrasts` agent-lightning｜—｜退役关系 [[environment-agnostic]] `contrasts` [[agent-lightning]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 80cb1225
