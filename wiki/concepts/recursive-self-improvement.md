---
title: "Recursive Self-Improvement"
created: "2026-10-24"
updated: "2026-11-04"
tags:
  - wiki
  - concept
  - ai-research
  - self-improving
  - rsi
  - agent-harness
aliases:
  - "递归自我改进"
  - "RSI"
  - "Recursive Self-Improvement"
  - "RRSI"
related:
  - "[[continual-self-improving-ai]]"
  - "[[skillopt]]"
  - "[[automatic-prompt-optimization]]"
  - "[[data-flywheel]]"
  - "[[generation-evaluation-separation]]"
  - "[[harness-engineering]]"
---

# Recursive Self-Improvement（递归自我改进）

## 摘要

RSI 指系统把经验和反馈变成**对自身的持久修改**，并且这些修改会影响**之后的改进怎么产生、怎么评估、怎么被选中**。可以把 agent 写成状态 $S_t = (M_t, H_t, D_t, T_t)$——模型、harness、数据系统、训练系统四个可改进对象——再加一个改进机制 $I_t$：$S_{t+1} = I_t(S_t, \text{经验与反馈})$。$I_t$ 由人写定、保持不变时，系统是在固定机制里持续优化；只有 $I_t$ 本身被持久修改、且修改后的机制实际支配后续轮次，递归才发生在改进机制上。

由此两条推论：权重更新不是 agent 自我改进的唯一途径（skill、工具、工作流、记忆都能承载学习结果）；权重更新也不自动意味着递归（按人定配方一直训练，改进机制可能从未变化）。读任何 self-improving 工作都先问五件事：改的是什么、凭什么改、改动存在哪里、下一轮继承什么、用什么实验能推翻它的提升主张。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[recursive-self-improvement-c01]] 三种"变好"要分开——任务内修正、持久状态改进、改进机制本身被改进，只有第三种才是递归（待验证 · active）
- [[recursive-self-improvement-c02]] 两套五级分级编号含义不同——阿里综述按"能否提出/实施/验证/改写机制/跨领域"，Last AI 按"接管了生命周期里哪些决策"（待验证 · active）
- [[recursive-self-improvement-c03]] APO、SkillOpt、RRSI 主体大多落在 L3——改进机制由人设计，方法名带 self-improvement 不能代替"运行时是否持久修改了改进机制"的检查（待验证 · active）
- [[recursive-self-improvement-c04]] RRSI 把 harness 自我改进的过拟合拆成三种耦合行为，用正则化约束搜索——优化集提升能否带到陌生任务才是核心问题（待验证 · active）
- [[recursive-self-improvement-c05]] 判断 RSI 主张的五个验证问题——反馈真不真、是否偶然高分、验证集是否已参与搜索、收益来自能力还是更多计算、有没有损害旧能力（待验证 · active）
- [[recursive-self-improvement-c06]] 价值越来越多来自"怎样挑选改进"而非"怎样生成改进"——同时设计执行路径与改进路径，先检验外部能力层再决定是否训权重（待验证 · active）
- [[recursive-self-improvement-c07]] RSI 不必动权重——三层学习位置 × 三层搜索位置的正交坐标，Dream-RSI 是"在搜索的第三层上做学习的第三层"（待验证 · active）
- [[recursive-self-improvement-c08]] RSI = Recursive Self-Improvement（用改进后的能力再改进自己），不是 recurrent 也不指"递归超级智能"；它是数据飞轮去掉人之后的样子，进内圈的判据是"写得出验证器"（待验证 · active）
- [[recursive-self-improvement-c09]] 同一个产品的记忆系统会横跨 L1~L3——用户明示是 L1、AI 开 PR 人审是 L2、自写自验自淘汰是 L3，改进机制固定所以到不了 L4（待验证 · active）
- [[recursive-self-improvement-c10]] 同在 L3，研究方法与产品的分界是门控位置——研究方法上线前先在同批任务上与旧版本比较，产品先上线、靠使用中的投票评估（待验证 · active）
- [[recursive-self-improvement-c11]] RSI 里只有在运行中改模型权重的那一支属于在线学习——不改权重的自我改进落在 harness 层，按配方分轮离线训练也不算（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cost-per-task-c03]] ROI 必须站在接收方算——"成功"的判定归接收方，验收口径与优化口径分开（待验证 · active）
- [[data-flywheel-c01]] 数据飞轮与 RSI 不是并列概念而是同一循环的两个视角，用三个维度拉开——人在不在环里、积累的是什么、时间常数（待验证 · active）
- [[data-flywheel-c02]] 三层嵌套循环——外圈经济飞轮 / 中圈工程数据飞轮 / 内圈 RSI；关系是供给不是替代（待验证 · active）
- [[prompt-optimization-maturity-ladder-c05]] 阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从"人改人看"退到"人定评估集、算法闭合回路"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知（待验证 · active）
- [[reinforcement-learning-c11]] exploration 的三个搜索空间与"采样太贵→离线复用"母题——Dream-RSI 是 off-policy evaluation 的退化特例（待验证 · active）
- [[skillopt-c08]] SkillOpt × Dream-RSI 同构分工——procedural knowledge vs search behavior，真实 rollout vs 离线 replay（待验证 · active）
- [[skillopt-c09]] best_skill.md 是 RSI"积累能力本身"这类资产的具体形态；bad-case 挖掘循环同构于 Jev 企业侧校准回流——优化对象从 skill 文本换成决策模型 + confidence + workflow 策略（待验证 · active）

**说明本页关联的 Claim**

- [[data-flywheel]] `contrasts` 本页：[[data-flywheel-c01]]、[[data-flywheel-c02]]、[[recursive-self-improvement-c08]]
- 本页 `constrains` [[generation-evaluation-separation]]：[[cost-per-task-c03]]
- 本页 `contrasts` [[data-flywheel]]：[[data-flywheel-c01]]、[[data-flywheel-c02]]、[[recursive-self-improvement-c08]]
- 本页 `uses` [[automatic-prompt-optimization]]：[[recursive-self-improvement-c03]]
- 本页 `uses` [[skillopt]]：[[recursive-self-improvement-c03]]、[[skillopt-c08]]、[[skillopt-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-10-24：建页（用户 AskUserQuestion 裁决**解除 09-23 / 09-28 "RSI 作 continual-self-improving-ai 别名、不独立建页" HOLD**）。触发：RSI 系列 00 整篇专论（形式化、两套五级、APO/SkillOpt/RRSI 地图、五个验证问题），后续 01~04 将持续挂入。RSI / Recursive Self-Improvement / 递归自我改进三个别名从 [[continual-self-improving-ai]] 移到本页；该页原有的两条 RSI Claim（Dream-RSI 三层正交坐标、FinOps 02 术语澄清与飞轮对照）原样迁入本页，元数据不变。
- 与既有 Claim 的关系：Dream-RSI 一条说"能改自己的探索策略代码且能可靠评价改动即成立"，按本页分级它描述的是机制层被改写的**结构条件**；RSI 00 要求另行验证**效果证据**（相同预算、独立任务上后继系统更强），两者互补不冲突。

## 关联概念

- [[continual-self-improving-ai]] — `extends` RSI 在持续学习之上再加一层：被持续改进的不只是模型或 skill，还有改进机制本身
- [[skillopt]] — `uses` SkillOpt 是 skill 层固定机制自我改进（L3）的代表，其门控与有界步长是改进路径的训练纪律
- [[automatic-prompt-optimization]] — `uses` APO 是 prompt 层固定机制自我改进（L3）的代表
- [[data-flywheel]] — `contrasts` 飞轮默认人在环、积累数据与资本、季度级；RSI 目标人不在环、积累能力本身、小时到天级
- [[generation-evaluation-separation]] — `constrains` 评估门控必须独立于优化目标，否则系统可以通过改变计分方式制造提升

## 来源日记

- [[2026-10-21-周三]] — 学习 RSI 并关联 APO 与 SkillOpt，成文 RSI 系列 00
- [[RSI系列00：递归自我改进总览]] — 三种变好、$S_t$ 形式化、两套五级、APO/SkillOpt/RRSI 地图、五个验证问题、教学实验、三个方向判断（2026-10-21）
- [[2026-09-22-Dream-RSI]] — 三层学习位置 × 三层搜索位置（2026-09-22，从 continual-self-improving-ai 迁入）
- [[FinOps系列02：数据飞轮与RSI]] — RSI 术语澄清、飞轮对照、进内圈判据（2026-09-26，从 continual-self-improving-ai 迁入）
- [[2026-11-03-周二]] — GitHub Copilot 系列 02 成文：Memory 与 Dreaming 放进 RSI 框架拆解
- [[GitHub-Copilot系列02：Memory、Dreaming与自我改进]] — L1~L3 定位、门控对照表、两种 dreaming、五问检验

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 recursive-self-improvement `extends` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a28c61ab
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 recursive-self-improvement `extends` continual-self-improving-ai｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 a28c61ab
