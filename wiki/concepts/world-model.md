---
title: "World Model（世界模型）"
created: "2026-09-25"
updated: "2026-12-02"
tags:
  - wiki
  - concept
  - embodied-ai
  - world-model
aliases:
  - "世界模型"
  - "World Foundation Model"
  - "WFM"
related:
  - "[[embodied-ai]]"
  - "[[reinforcement-learning]]"
  - "[[vision-language-action-model]]"
  - "[[diffusion-model]]"
  - "[[spatial-intelligence]]"
  - "[[video-production-route-selection]]"
---

# World Model（世界模型）

## 摘要

世界模型的定义很朴素：**给定当前状态和一个动作，预测接下来世界会变成什么样**——`P(s'|s,a)`，作用是让 Agent 能"在脑子里演一遍"再行动。概念在强化学习中成型（Ha & Schmidhuber 2018《World Models》、Dreamer 系列），核心动机是用学出来的环境模型替代真实环境训练策略，省掉昂贵的真实交互。

最重要的认知修正：**世界模型是一个角色，不是一种架构**——它用"回答什么问题"定义，不用"长什么样"定义（如同"缓存是一个角色"：Redis 或进程内字典都算）。同一个 Diffusion Transformer，输入历史帧+动作、输出未来帧是世界模型；输入当前帧+指令、输出动作块就是策略。扮演这个角色的具体实现分四条路线：**像素/视频**（Genie、Cosmos）、**潜空间**（V-JEPA 2、Dreamer）、**显式 3D**（Marble、数字孪生）、**物理方程**（MuJoCo、Isaac）——且路线可以串联为工序而非互斥阵营（HY-World 2.0 中间用视频、产物是 3D）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[world-model-c01]] 世界模型是角色不是架构——四条实现路线用不同语言描述世界（像素/特征/几何/方程），架构与生成机制只是路线内部的工程选择（待验证 · active）
- [[world-model-c02]] 判别世界模型看三要素——Representation、action-conditioned Prediction、Planning；与 RL 共享 MDP 词汇表但学的函数不同（π(a|s) vs P(s'|s,a)）（待验证 · active）
- [[world-model-c03]] 与策略/评估器/时间序列预测的三条分界线——条件里有没有目标、状态含后果不含评判、条件里有没有"我"（待验证 · active）
- [[world-model-c04]] 与 LLM 的分野不在生成机制而在要回答的问题——动作条件化、空间持久记忆、连续高维模态、被规划器高频调用的中间件角色（待验证 · active）
- [[world-model-c05]] 像素路线与潜空间路线是用途分工不是优劣——像素的产品是"可看的世界"（合成数据/仿真/Sim2Real），潜空间的产品是"可规划的状态"（可用 · active）
- [[world-model-c06]] 显式路线的一致性由表示本身保证，latent 路线的空间一致性是统计能力且无 metric 精度承诺（待验证 · active）
- [[world-model-c07]] 自动驾驶与具身智能两条产业线在世界模型层交汇——L2→L4 数据飞轮的裂缝必须靠 World Model + Simulation + RL 补（待验证 · active）
- [[world-model-c08]] "学出来的动力学模型"之外还有第五种最朴素的沙箱——精确回放已实现的搜索历史（world-model-free dreaming）（待验证 · active）
- [[world-model-c09]] Moravec 悖论说明 LLM 缺的是"动作之后世界怎么变"——进化时间、数据形态、反馈方式三层原因，世界模型补的正是这一块（待验证 · active）
- [[world-model-c10]] 看路线分三层——范式层所有路线一致、表现层分歧在用什么表示世界、用途层决定路线选得对不对；选路线先问"我需要它输出什么"（待验证 · active）
- [[world-model-c11]] 物理世界的幻觉更贵且不会自己暴露——能否进决策回路看真实闭环里的预测误差，评估器与验证器必须与世界模型分开（待验证 · active）
- [[world-model-c12]] 视频的三种生产方式对应世界模型的三条表示路线——Remotion 把世界写在代码里（方程路线，常常连方程都省掉）、Blender 放在真实存在的 3D 场景里（显式 3D 路线）、视频模型放在权重里（像素路线）；三条路线正在靠拢（待验证 · active）
- [[world-model-c13]] 文生、图生视频模型没有动作输入，只能回答"接下来大概会是什么样"，回答不了"如果我这么做世界会怎样"——按三要素标准是像素路线里的生成器，还不是世界模型；Genie 3 接收操作、实时生成下一秒画面，才跨进了世界模型（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[diffusion-model-c04]] 视频世界模型渲染"后果"的机制——片段内部后果是"联合浮现"，跨片段才是自回归；两种"因果"要分清（待验证 · active）
- [[embodied-ai-c05]] 入场点由能力级别决定而非模型新旧——Level 0 传统方案 → L1 模仿学习（ACT，几十条 demo）→ L2 VLA → L3 世界模型，升级触发条件是任务泛化需求与数据量（待验证 · active）
- [[reinforcement-learning-c10]] 世界模型概念在 RL 中成型——model-based/model-free 之分、交叉的三档深度、L2→L4 数据飞轮裂缝（待验证 · active）
- [[spatial-intelligence-c01]] 空间智能分层栈——重建层回答"世界现在什么样"，世界模型层回答"动作之下会怎么变"，两层常被混为一谈（待验证 · active）

**说明本页关联的 Claim**

- [[diffusion-model]] `grounds` 本页：[[diffusion-model-c04]]
- [[reinforcement-learning]] `contrasts` 本页：[[reinforcement-learning-c10]]
- [[spatial-intelligence]] `grounds` 本页：[[spatial-intelligence-c01]]
- [[video-generation-model]] `contrasts` 本页：[[world-model-c12]]、[[world-model-c13]]
- [[vision-language-action-model]] `contrasts` 本页：[[embodied-ai-c05]]
- 本页 `contrasts` [[reinforcement-learning]]：[[reinforcement-learning-c10]]
- 本页 `part-of` [[embodied-ai]]：[[embodied-ai-c05]]、[[world-model-c07]]
- 本页 `uses` [[spatial-intelligence]]：[[spatial-intelligence-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 系列01 初版将四条路线表述为并列选项；空间智能系列04（HY-World 2.0）修正为"路线可串联为工序"——已并入第一条 Claim。
- 特斯拉 FSD 归类与"Cosmos latent 是否有真 3D spatial state"均为开放/推断性结论，注意置信度边界。

## 关联概念

- [[embodied-ai]] — `part-of` 具身智能五条主线的认知层
- [[reinforcement-learning]] — `contrasts` 共享 MDP 词汇表但学不同函数：RL 学 π(a|s)，世界模型学 P(s'|s,a)；交叉有三档深度（MPC/Dreamer/MuZero）
- [[vision-language-action-model]] — `contrasts` 信息流方向相反：VLA 条件里有目标、产生动作；世界模型任务中立、消费动作预测后果
- [[spatial-intelligence]] — `uses` 空间智能分层栈的重建层为世界模型提供状态 s_t，世界模型层管状态转移

## 来源日记

- [[2026-09-17-周四]] — 世界模型概念澄清讨论成文（系列04/05/06 原编号）
- [[2026-09-18-周五]] — 三条分界线、角色=接口扩写
- [[2026-09-19-周六]] — 与 RL 边界（判别三要素、FSD 归类）
- [[2026-09-20-周日]] — 自动驾驶交汇、显式/隐式空间表达
- [[2026-09-21-周一]] — 潜空间（V-JEPA 2）与像素（Cosmos）两极深潜
- [[2026-11-01-周日]] — 世界模型全景导读成文：Moravec 悖论、三层看路线、产业落地与风险
- [[世界模型系列00：读懂具身智能的主线]] — 以世界模型为主线串起具身智能系列
- [[世界模型系列06：视频的三种生产方式]] — 三种视频生产方式对应方程、显式 3D、像素三条路线；文生视频模型不算世界模型

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 world-model `part-of` embodied-ai｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 fb479eb1
