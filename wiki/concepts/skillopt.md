---
title: "SkillOpt（文本空间 skill 优化器）"
created: "2026-07-01"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - skill-optimization
  - text-space-optimization
  - agent-skill
  - prompt-optimization
aliases:
  - "SkillOpt"
  - "文本空间优化器"
  - "Text-Space Optimizer"
  - "skill 训练"
related:
  - "[[advantage-function]]"
  - "[[agent-lightning]]"
  - "[[automatic-prompt-optimization]]"
  - "[[environment-agnostic]]"
  - "[[method-agnostic]]"
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[skill-runtime]]"
---

# SkillOpt（文本空间 skill 优化器）

## 摘要

SkillOpt 把 **agent skill 当作 frozen agent 的可训练外部状态 `s`**（类比权重 θ），用"像训权重一样训 skill"的循环把一份 `best_skill.md`（300~2000 tokens）优化出来，部署时零额外模型调用。它的核心贡献不是发明文本优化，而是**第一次把 weight-space SGD 的可复现纪律完整搬进文本空间**：有界学习率（edit budget）、拒绝记忆（rejected-edit buffer）、慢权重（slow-update field）、learning-to-optimize（meta_skill）、validation 门控（严格改进才接受）。适用现实约束是——闭源前沿模型改不了权重、开源模型训练又贵，于是把"可训练性"转移到一段文本上。整个优化**冻结模型、纯 API 调用、不用 GPU**，两类模型分工：optimizer_model（贵、低频、写编辑）vs target_model（便宜、高频、跑 rollout）。它与 [[automatic-prompt-optimization]]（TextGrad/GEPA 家族）的分野在于：APO 优化的是一次性 prompt，SkillOpt 优化的是持久可复用的 skill artifact 且带整套优化器纪律。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[skillopt-c01]] SkillOpt 把 SGD 四大机件搬进文本空间——有界 LR / 拒绝记忆 / 慢权重 / meta-learning（可用 · active）
- [[skillopt-c02]] 快慢两层循环 + 三个 split——step 级接受门用 D_sel，epoch 末诊断用 D_tr（可用 · active）
- [[skillopt-c03]] 分数当"筛子"不当"梯度"——这才是 SkillOpt 与 RL 的真正分野（可用 · active）
- [[skillopt-c04]] 代码骨架 = environment-agnostic 的六阶段主循环，接新任务只写 EnvAdapter（可用 · active）
- [[skillopt-c05]] 冒烟配置只验证"管路通"不验证"效果"——sel 太小时真帮到也显示打平被拒（已验证 · active）
- [[skillopt-c06]] APO 摆动 vs SkillOpt 稳定源自三层机制叠加——门控只是最后一道闸，且门控不消灭噪声只换其表现形式（已验证 · active）
- [[skillopt-c07]] 机制稳 ≠ 效果赢——100 任务无污染配对对决：SkillOpt 增益未泛化（gate 过拟合 val）、APO 边缘胜出、任务天花板 soft ≤ +0.02（已验证 · active）
- [[skillopt-c08]] SkillOpt × Dream-RSI 同构分工——procedural knowledge vs search behavior，真实 rollout vs 离线 replay（待验证 · active）
- [[skillopt-c09]] best_skill.md 是 RSI"积累能力本身"这类资产的具体形态；bad-case 挖掘循环同构于 Jev 企业侧校准回流——优化对象从 skill 文本换成决策模型 + confidence + workflow 策略（待验证 · active）
- [[skillopt-c10]] 三种记忆在代码里落点不同——拒绝编辑缓冲只活在变量里、每个 epoch 清空，慢更新字段写进 skill 文档本身，meta skill 存在优化器侧的独立文件；force-accept 模式下慢更新只改当前 skill，不一定进最终成品（可用 · active）
- [[skillopt-c11]] 优化模型与目标模型是两条独立的后端通道——目标模型每条 rollout 都调、高频且便宜，优化模型每步只调几次但推理重，决定编辑质量；所以优化模型的档位要不低于目标模型（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[automatic-prompt-optimization-c06]] APO 与 SkillOpt 结构性互补——先探索后精修的两段式管道，衔接接口就是一个文本文件（待验证 · active）
- [[prompt-optimization-tool-selection-c03]] APO vs SkillOpt 场景选型有六行决策表——含"都不跑"判据 δ_remain ≤ δ_min（待验证 · active）
- [[recursive-self-improvement-c03]] APO、SkillOpt、RRSI 主体大多落在 L3——改进机制由人设计，方法名带 self-improvement 不能代替"运行时是否持久修改了改进机制"的检查（待验证 · active）

**说明本页关联的 Claim**

- [[automatic-prompt-optimization]] `contrasts` 本页：[[automatic-prompt-optimization-c06]]、[[skillopt-c06]]、[[skillopt-c07]]
- [[prompt-optimization-tool-selection]] `uses` 本页：[[prompt-optimization-tool-selection-c03]]
- [[recursive-self-improvement]] `uses` 本页：[[recursive-self-improvement-c03]]、[[skillopt-c08]]、[[skillopt-c09]]
- [[rejection-sampling-finetuning]] `contrasts` 本页：[[skillopt-c03]]
- 本页 `contrasts` [[automatic-prompt-optimization]]：[[automatic-prompt-optimization-c06]]、[[skillopt-c06]]、[[skillopt-c07]]
- 本页 `contrasts` [[rejection-sampling-finetuning]]：[[skillopt-c03]]
- 本页 `implements` [[environment-agnostic]]：[[skillopt-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽第二批：SkillOpt 系列 01 +2（三种记忆的代码落点与 force-accept 下慢层不一定进成品、优化与目标模型的分工）。
- 2026-07-01：从 SkillOpt 论文精读 + 源码拆解 + AML 实战三条线首次建页。论文提供机制原理（四大机件/三 split/快慢循环），源码篇提供 environment-agnostic 骨架与 memory 代码落点，实战篇提供"冒烟只测管路不测效果"的关键经验教训。
- 2026-07-16：从系列03 实战篇补充第一个真实客户任务（video2frames）的移植与实测证据——三层机制对比取代"门控唯一论"，100 任务无污染配对对决给出"机制稳 ≠ 效果赢"的一手辩证：SkillOpt 增益未泛化（gate 过拟合 val），保守机制在低天花板任务上探索不足。
- 2026-09-28：注入 FinOps 系列 02 + Jev 文 Claim——SkillOpt 资产在飞轮/RSI 坐标中的定位（能力资产、轻、可折旧）与 bad-case 循环的跨对象同构（skill 文本 ↔ 决策模型校准）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、待定 1、确认 3
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（六阶段主循环与 EnvAdapter，上游 microsoft/SkillOpt 实查，0.85→0.9）

## 关联概念

- [[automatic-prompt-optimization]] — `contrasts` TextGrad/GEPA（APO 家族）优化一次性 prompt、无优化器纪律；SkillOpt 优化持久 skill artifact 且凑齐 validation gate/bounded LR/rejected buffer/slow-meta 四块无短板
- [[rejection-sampling-finetuning]] — `contrasts` 同属拒绝采样谱系"打分筛选、只留改进"，RAFT 筛**样本**、SkillOpt 筛**编辑**；validation-gated 接受 ≈ 选择族而非梯度族
- [[reinforcement-learning]] — `contrasts` SkillOpt 把分数当选择/门控信号（accept/reject 改文本），RL 把 reward 当梯度信号（advantage 更新权重）——离散筛选 vs 连续参数更新
- [[skill-runtime]] — `uses` skill 是"执行前塞进 agent context 的自然语言"，SkillOpt 优化的正是这层可复用外部状态（候选）
- [[agent-lightning]] — `contrasts` 权重级（policy/θ，需 GPU/可训练模型）vs 文本级（context/外部状态，冻结/可迁移）的互补层，可叠加（先 RL 练强原生能力，再用 SkillOpt 配可迁移 playbook）
- [[method-agnostic]] — `contrasts` environment-agnostic 是 method-agnostic 的环境侧孪生（换环境 vs 换算法）（候选）
- [[environment-agnostic]] — `implements` SkillOpt 的 EnvAdapter 契约（build_train_env/build_eval_env/rollout/get_task_types）是该设计原则的实现——trainer 不认识任何 benchmark，接新任务只写 adapter

## 来源日记

- [[2026-07-01-SkillOpt]] — 论文精读：四大机件、三 split、快慢两层循环、选择门 vs 梯度、与竞品"缺哪块"式对比
- [[SkillOpt系列01：源码篇]] — 8 包职责、六阶段代码映射、EnvAdapter 契约、三 memory 代码落点、optimizer/target 双通道
- [[SkillOpt系列02：快速上手]] — AML CPU + Azure OpenAI runbook、`--limit N --train_size N` 成对踩坑、冒烟只测管路的深挖
- [[SkillOpt系列03：提示词调优实战]] — 三层机制对比、真实客户任务移植、reward 双指标分工、静默 skip 事故、100 任务配对对决
- [[SkillOpt系列04：APO与SkillOpt联合展望]] — 探索/精修互补性、两段式管道、三个数算账判断式、reward v2 改良方案
- [[FinOps系列02：数据飞轮与RSI]] — best_skill.md 作 RSI 能力资产形态、资产折旧（2026-09-26）
- [[TypeSafe-Jev：可校准的决策原语]] — bad-case 挖掘循环与 SkillOpt/APO 同构（2026-09-27）

## 修改记录

- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 skillopt `contrasts` advantage-function｜—｜退役关系 [[skillopt]] `contrasts` [[advantage-function]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c0f34bbf
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[skillopt]] `contrasts` [[agent-lightning]]｜—｜批准关系 [[skillopt]] `contrasts` [[agent-lightning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c0f34bbf
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 skillopt `contrasts` method-agnostic｜—｜改为候选 [[skillopt]] `contrasts` [[method-agnostic]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c5063691
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[skillopt]] `contrasts` [[reinforcement-learning]]｜—｜批准关系 [[skillopt]] `contrasts` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c5063691
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 skillopt `uses` skill-runtime｜—｜改为候选 [[skillopt]] `uses` [[skill-runtime]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1201358e
