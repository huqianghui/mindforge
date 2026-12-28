---
title: "Agent Lightning"
created: "2026-06-29"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - agent-lightning
  - framework
  - rollout
  - reward
  - method-agnostic
aliases:
  - "Agent Lightning"
  - "agent-lightning"
  - "method-agnostic 训练框架"
related:
  - "[[bitter-lesson]]"
  - "[[generation-evaluation-separation]]"
  - "[[sft-rejection-sampling-hands-on]]"
  - "[[skillopt]]"
  - "[[slime-rl-framework]]"
  - "[[verl]]"
  - "[[environment-agnostic]]"
---

# Agent Lightning

## 摘要

Agent Lightning（`microsoft/agent-lightning`）是一个 **method-agnostic 的 agent 优化训练框架**：你提供「领域零件」（agent 逻辑 + reward grader + 数据集），框架提供「基础设施 + 算法」（执行/追踪/存储/优化），通过一条单向数据流脊柱把"什么算好"变成"可迭代的优化循环"。其核心设计价值在于——**换优化方法（APO↔SFT↔RL）只换 algorithm 槽位，agent 代码与 reward 一行不改**，从而支撑「APO → SFT → RL」由轻到重的三级优化阶梯。

[[automatic-prompt-optimization]]（APO）和 [[rejection-sampling-finetuning]]（SFT/RAFT）是它 `algorithm/` 槽位里的两个具体算法；[[prompt-optimization-tool-selection]] 与 [[hybrid-inference-framework-selection]] 等决策也以它为评估对象。本页是这些算法页/决策页的母概念。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-lightning-c01]] 框架是一条 9 模块数据流脊柱 + 控制反转（0.3.1 源码；v1.0 简化为 Trainer / API Gateway / Rollout Controller）（可用 · active）
- [[agent-lightning-c02]] method-agnostic 的接缝是 adapter——换算法不动 agent（0.x 架构）（可用 · active）
- [[agent-lightning-c03]] @rollout 包函数不包实例；prompt 必须抽成注入资源（可用 · active）
- [[agent-lightning-c04]] store 是训练的控制平面，不只是 trace 存储（0.2~0.3 的 LightningStore 设计）（可用 · active）
- [[agent-lightning-c05]] 三级优化阶梯 APO → SFT → RL，SFT 是微调权重最便宜稳的入口（待验证 · active）
- [[agent-lightning-c06]] 0.3.1 内置算法只有 APO + VERL，SFT 走自定义算法扩展点（可用 · active）
- [[agent-lightning-c07]] store 居中解耦——算法与执行靠 5 个 store 动作做生产者消费者（可用 · active）
- [[agent-lightning-c08]] 算法本质 = LLM 调用 + sorted，"多 agent 协作"是虚拟角色（可用 · active）
- [[agent-lightning-c09]] 对 VERL 是架构锁定而非简单依赖——Agent RL 是系统问题（可用 · active）
- [[agent-lightning-c10]] 数据流飞轮在哲学上与 Slime 同构，反比所绑的 VERL 更近（可用 · active）
- [[agent-lightning-c11]] dsh session log（单一事实源 + trajectory 视图）是真实工作负载轨迹采集的候选前端——APO→SFT→RL 阶梯最缺的一环（可用 · active）
- [[agent-lightning-c12]] 用户写的是"什么算好"的静态零件，框架拥有的是把它们变成可迭代优化循环的算法与基础设施；一次性调 prompt 手写两百行就够，要换优化方法或上规模才值得用（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[prompt-optimization-tool-selection-c01]] 纯 prompt 调优首选 DSPy（MIPROv2 / GEPA）；agent-lightning v1.0 已移除 APO、只做基于 verl 的 RL 训练，"一套 reward 同时走 prompt 优化和 RL"只在 0.x 分支成立（可用 · active）
- [[rl-infra-framework-selection-c04]] agent-lightning 与 rllm 在同为 verl 后端时训练内核一致，收敛稳定性的差异在算法配方层而非基础设施（可用 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[prompt-optimization-tool-selection]]：[[prompt-optimization-tool-selection-c01]]
- 本页 `contrasts` [[slime-rl-framework]]：[[agent-lightning-c10]]
- 本页 `implements` [[method-agnostic]]：[[agent-lightning-c02]]
- 本页 `uses` [[verl]]：[[agent-lightning-c06]]、[[agent-lightning-c09]]
- [[automatic-prompt-optimization]] `part-of` 本页：[[agent-lightning-c05]]、[[agent-lightning-c06]]
- [[rl-infra-framework-selection]] `produces` 本页：[[rl-infra-framework-selection-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：c05 三级阶梯加 v0.x 版本限定
- 2026-11-24：/extract-knowledge 厚度补抽系列 01，新增"框架与手写脚本的分工和取舍"一条。

- 2026-06-25：系列02 纠正系列01——SFT 不是内置算法类，而是走自定义算法扩展点（继承 `Algorithm` + `run()`）。
- 2026-06-29：从系列07 与 Slime vs VERL 对比补充——对 VERL 是架构锁定（Agent RL=系统问题）、数据流飞轮与 Slime 同构但不同层，接入 verl/slime-rl-framework 概念页。
- 2026-07-03：从系列08 实战篇细化架构锁定 Claim——加入版本窗口证据（0.3.1↔verl≤0.7.0，verl 0.8.0 删 fsdp_workers），置信度 0.8→0.85。
- 2026-09-04：注入 dsh session log 轨迹采集前端 Claim（五平台横评 + 日记 DSH 深挖场景 3）——框架首次获得"真实工作负载轨迹来源"的候选拼图，置信度 0.5 待 DSH 前置验证（headless/事件钩子）后调整。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 4、长效 2、确认 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 3、待定 1
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（APO 算法本质，对照 `archive/agl` 分支 0.3.1 apo.py；v1.0 main 已移除 APO）

## 关联概念

- [[bitter-lesson]] — `implements` 三级优化阶梯（APO→SFT→RL）由轻到重正是算力换能力的工程落地（候选）
- [[generation-evaluation-separation]] — `uses` litagent（生成）与 reward grader（评估）分离正是生成-评估分离原则的框架级实例
- [[sft-rejection-sampling-hands-on]] — `produces` 三级阶梯第二级（SFT）的动手实战流程页
- [[verl]] — `uses` VERL 是 agent-lightning RL 级唯一内置后端，二者是架构锁定关系
- [[slime-rl-framework]] — `contrasts` Slime 的 Data Buffer 数据流与 agent-lightning 的 store 飞轮同构，比所绑的 VERL 更近（但不同层）
- [[environment-agnostic]] — `implements` 
- [[prompt-optimization-tool-selection]] — `constrains` 差异化价值（method-agnostic + RL rollout）决定了它只在「将走向权重微调」时才该选
- [[method-agnostic]] — `implements` 控制平面解耦、算法槽位可替换，落实 method-agnostic 设计原则
- [[reinforcement-learning]] — `uses` 三级阶梯的最高级：RL（经 VERL），需 SFT warmup
- [[rejection-sampling-finetuning]] — `uses` 三级阶梯的第二级：SFT / RAFT 走自定义算法扩展点

## 来源日记

- [[Agent-Lightning系列02：框架全景]] — 9 模块脊柱、控制反转、method-agnostic 接缝、store 选型、三级阶梯、客户接入 playbook
- [[Agent-Lightning系列01：用APO做Prompt-Tuning]] — APO 单点接线与 beam search 内核
- [[Agent-Lightning系列03：自定义算法与Trainer集成]] — 5 个 store 动作、algo/runner 生产者消费者分工
- [[Agent-Lightning系列04：APO源码剖析]] — 算法=LLM调用+sorted、虚拟多 agent 真相
- [[Agent-Lightning系列05：SFT路线剖析]] — SFT 内核：拒绝采样造标签、自蒸馏
- [[Agent-Lightning系列06：SFT实战]] — SFT 实战：Azure GPU VM + unsloth 跑通
- [[Agent-Lightning系列07：强化学习与VERL入门]] — RL 这一级绑定 VERL 的选型逻辑与架构锁定本质
- [[Slime与VERL架构对比]] — agent-lightning 飞轮与 Slime 数据流同构、不同层的殊途同归
- [[Agent-Lightning系列08：RL实战]] — calc_x 首跑暴露架构锁定的版本窗口（0.3.1↔verl≤0.7.0）

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 agent-lightning `constrains` prompt-optimization-tool-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 3811bd78
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 agent-lightning `implements` method-agnostic；新增关系 agent-lightning `uses` reinforcement-learning；新增关系 agent-lightning `uses` rejection-sampling-finetuning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 05fb9383
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜新增关系 agent-lightning `implements` environment-agnostic；去掉关系 agent-lightning `contrasts` environment-agnostic｜—｜改类型 contrasts → implements，新增关系 [[agent-lightning]] `implements` [[environment-agnostic]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4214b305
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-lightning]] `implements` [[environment-agnostic]]｜—｜批准关系 [[agent-lightning]] `implements` [[environment-agnostic]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4214b305
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-lightning]] `contrasts` [[skillopt]]｜—｜批准关系 [[agent-lightning]] `contrasts` [[skillopt]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 4214b305
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-lightning `implements` bitter-lesson｜—｜改为候选 [[agent-lightning]] `implements` [[bitter-lesson]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 59375aa7
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-lightning]] `produces` [[sft-rejection-sampling-hands-on]]｜—｜批准关系 [[agent-lightning]] `produces` [[sft-rejection-sampling-hands-on]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 59375aa7
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-lightning]] `uses` [[generation-evaluation-separation]]｜—｜批准关系 [[agent-lightning]] `uses` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 59375aa7
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-lightning `contrasts` skillopt｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 2459c889
