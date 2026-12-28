---
title: "过程奖励模型（PRM, Process Reward Model）"
created: "2026-08-04"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - reinforcement-learning
  - reward
  - evaluation
aliases:
  - "PRM"
  - "Process Reward Model"
  - "过程奖励"
  - "ORM vs PRM"
related:
  - "[[advantage-function]]"
  - "[[generation-evaluation-separation]]"
  - "[[reinforcement-learning]]"
  - "[[rejection-sampling-finetuning]]"
  - "[[reward-design-three-inputs]]"
---

# 过程奖励模型（PRM, Process Reward Model）

## 摘要

Reward 设计的一个基础分野：**ORM（Outcome Reward Model）给最终结果打分，PRM（Process Reward Model）给推理轨迹的每一步打分**。ORM 数据便宜（偏好对即可）但有"碰运气"风险——结果对了中间过程可能不可靠；PRM 泛化和可信度更好但步骤级标注昂贵。代表工作：OpenAI《Let's Verify Step by Step》（步骤级人工标注）与 Math-Shepherd（用"这一步之后能否走到正确答案"自动生成步骤标签，把标注成本降下来）。在专家知识编译的语境下，PRM 恰是领域专家（如内容工程师）不可替代性的所在：普通标注员只能判断最终结果好坏，专家能标出"这一步想歪了"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[process-reward-model-c01]] ORM vs PRM——打分对象、数据成本与风险的三重权衡（待验证 · active）
- [[process-reward-model-c02]] PRM 的标注瓶颈定义了领域专家的不可替代性——"这一步想歪了"只有专家能标（待验证 · active）
- [[process-reward-model-c03]] RLVR 信号在真实业务里延迟且稀疏（税务结论几个月后才回来、只在终点给分），PRM 与规则校验、抽样人工复核是三种近端代理——决定哪些右栏任务能靠飞轮迁栏（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[reward-design-three-inputs-c07]] FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理（待验证 · active）

**说明本页关联的 Claim**

- [[rlvr]] `uses` 本页：[[process-reward-model-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：建页。1 篇深入展开 + 2 处浅引（reward-design-three-inputs、内容工程师文），接近但未满 2+ 深引门槛，经人工裁决建页——PRM/ORM 是 RL reward 侧基础概念，RL cluster 后续文章大概率持续引用。
- 2026-09-28：注入 FinOps 系列 02 Claim——PRM 从训练侧步骤级信号扩展为业务侧"延迟稀疏 RLVR 信号的近端代理"，与规则校验、抽样复核并列。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[reinforcement-learning]] — `part-of` PRM/ORM 是 RL reward 信号设计的基础分类
- [[rejection-sampling-finetuning]] — `uses` 拒绝采样按 reward 筛轨迹，用 ORM 筛结果、用 PRM 可同时筛过程（"过程和结果都好的轨迹才进训练集"）（候选）
- [[generation-evaluation-separation]] — `implements` PRM 把评估从"终点验收"细化到"逐步评估"，是评估侧的粒度升级

## 关联方法


## 来源日记

- [[与AI相处之道系列02：内容工程师]] — ORM vs PRM 对比表、Let's Verify Step by Step / Math-Shepherd、专家标注价值（2026-07-28）
- [[FinOps系列02：数据飞轮与RSI]] — RLVR 两个工程限制（覆盖面 / 延迟与稀疏）与近端代理三件（2026-09-26）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 process-reward-model `part-of` reward-design-three-inputs｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 86f1b005
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 process-reward-model `part-of` reinforcement-learning｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 86f1b005
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 process-reward-model `contrasts` advantage-function｜—｜改为候选 [[process-reward-model]] `contrasts` [[advantage-function]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 600632fc
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[process-reward-model]] `implements` [[generation-evaluation-separation]]｜—｜批准关系 [[process-reward-model]] `implements` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 600632fc
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 process-reward-model `uses` rejection-sampling-finetuning｜—｜改为候选 [[process-reward-model]] `uses` [[rejection-sampling-finetuning]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0592826e
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 process-reward-model `contrasts` advantage-function｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 3280f76a
