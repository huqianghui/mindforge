---
title: "拒绝采样微调（Rejection Sampling Fine-tuning / RAFT / STaR）"
created: "2026-06-29"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - llm-training
  - sft
  - rejection-sampling
  - raft
  - star
  - self-distillation
  - alignment
aliases:
  - "拒绝采样微调"
  - "Rejection Sampling Fine-tuning"
  - "RAFT"
  - "STaR"
  - "RFT"
  - "ReST"
related:
  - "[[advantage-function]]"
  - "[[agent-lightning]]"
  - "[[automatic-prompt-optimization]]"
  - "[[bitter-lesson]]"
  - "[[continual-self-improving-ai]]"
  - "[[generation-evaluation-separation]]"
  - "[[method-agnostic]]"
  - "[[prompt-optimization-tool-selection]]"
  - "[[reinforcement-learning]]"
  - "[[skillopt]]"
  - "[[diffusion-model]]"
  - "[[rlvr]]"
---

# 拒绝采样微调（Rejection Sampling Fine-tuning / RAFT / STaR）

## 摘要

拒绝采样微调是一种"用 SFT 的机制做 RL 的事"的对齐/自提升方法：模型自己生成一批 rollout → 用 reward 过滤排序留高分轨迹 → 把这批"被验证正确的自产轨迹"当模仿标签做 SFT → 迭代。它的本质区别于教科书 SFT——教科书 SFT 需要现成的"标准输出序列"当 label 直接模仿；拒绝采样微调**没有现成 label，而是用 reward 当裁判，无中生有地造出原本缺失的训练标签**。理论出处是 RAFT（Reward rAnked FineTuning, 2023）与更早的推理域版本 STaR（Self-Taught Reasoner, 2022）。它消费和 RL 同样的三元组 `(prompt, response, reward)`，但 reward 只在门口"检票"（选哪些样本进训练集），不进梯度——这是它区别于 PPO 的本质。在 agent-lightning 里它是 method-agnostic 阶梯的中间档（[[automatic-prompt-optimization]] → 本方法 → [[reinforcement-learning]]）。社区里它以"rejection sampling fine-tuning（RFT）"之名成了 DeepSeek-R1 / Llama / Qwen 后训练 pipeline 的标准一档。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rejection-sampling-finetuning-c01]] 不是"喂标准答案"，是"用 reward 造标签"——target 是评分键不是模仿 label（待验证 · active）
- [[rejection-sampling-finetuning-c02]] "算法"内核还是一行 sorted——与 APO 对称，区别只在下游消费（待验证 · active）
- [[rejection-sampling-finetuning-c04]] 答对了为什么还训练——把 pass@k 压成 pass@1，把搜索成本内化进权重（待验证 · active）
- [[rejection-sampling-finetuning-c05]] 自蒸馏 vs 强→弱蒸馏——区别只在 runner 配哪个模型跑 rollout（待验证 · active）
- [[rejection-sampling-finetuning-c06]] RAFT = RL 的数据哲学 + SFT 的更新机制，reward 只"检票"不进梯度（可用 · active）
- [[rejection-sampling-finetuning-c07]] demo 把 RAFT 退化成 K=1 greedy 二值 reward 非累积版，丢了"K 大→收敛快"红利（可用 · active）
- [[rejection-sampling-finetuning-c08]] 对已后训练的强模型仍适用，但受自蒸馏天花板约束（pass@k）（待验证 · active）
- [[rejection-sampling-finetuning-c09]] 专家示范轨迹当 SFT 数据——犹豫、否决、改写过程本身是标签，且只留"过程和结果都好"的轨迹（待验证 · active）
- [[rejection-sampling-finetuning-c10]] "把搜索成本内化进权重"在多轮 agent 上有了量化实证——CodingDINO 同一份权重推理时不看渲染、只生成一次，平均保留多轮版 85.4% 的质量；仍需多轮的是会动的元素与要精确对齐的轮廓（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[sft-rejection-sampling-hands-on-c03]] 当前 demo 用阈值过滤 reward>0，不是固定切 50%（待验证 · outdated）
- [[skillopt-c03]] 分数当"筛子"不当"梯度"——这才是 SkillOpt 与 RL 的真正分野（可用 · active）

**说明本页关联的 Claim**

- [[automatic-prompt-optimization]] `contrasts` 本页：[[rejection-sampling-finetuning-c02]]
- 本页 `contrasts` [[automatic-prompt-optimization]]：[[rejection-sampling-finetuning-c02]]
- 本页 `contrasts` [[skillopt]]：[[skillopt-c03]]
- [[sft-rejection-sampling-hands-on]] `implements` 本页：[[sft-rejection-sampling-hands-on-c03]]
- [[skillopt]] `contrasts` 本页：[[skillopt-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-06-26：从 agent-lightning 源码逐行剖析 SFT 路线，确立"用 reward 造标签"、自蒸馏 vs 强→弱蒸馏、与 RL 的场景边界。
- 2026-06-28：回到 RAFT/STaR 原始 paper，确认代码骨架的理论出处，定位 reward"只检票不进梯度"是区别 PPO 的本质，诊断 demo 退化成 K=1 greedy 是慢爬根因。
- 2026-08-04：从内容工程师篇补充主观领域延伸——专家示范轨迹（含犹豫/否决/改写）当 SFT 数据，筛选标准从 ORM 级升级为 PRM 级。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 7、确认 1、待定 1
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（RAFT 收敛轮数与 0.3.1 demo 的 K=1 / greedy / 二值 / 非累积）
- 2026-12-18：注入 CodingDINO 单次保留 85.4% 一条，为"pass@k→pass@1、搜索成本内化进权重"补多轮 agent 场景的量化证据（论文全文核对）。

## 关联概念

- [[automatic-prompt-optimization]] — `contrasts` 同属 agent-lightning method-agnostic 阶梯，APO 用 reward 排序选 prompt（不动权重）、本方法用 reward 筛轨迹做微调（改权重），sorted 内核对称
- [[reinforcement-learning]] — `contrasts` RAFT 是"RL 的数据哲学 + SFT 的更新机制"，reward 只过滤不进梯度；SFT 飞轮到顶/要压榨负例/reward 有程度/难题 0 正样本时该升级到 RL
- [[continual-self-improving-ai]] — `implements` 自蒸馏/ReST 是模型自举式持续自我提升的具体训练机制
- [[generation-evaluation-separation]] — `uses` grader（评分）与 model（生成）分离，reward 作为独立裁判筛选自产轨迹
- [[bitter-lesson]] — `implements` 用采样+算力换训练数据、自动 reward 替代人工标注，呼应算力终将胜出（候选）
- [[skillopt]] — `contrasts` 同属拒绝采样谱系"打分筛选、只留改进"，RAFT 筛样本、SkillOpt 筛编辑
- [[prompt-optimization-tool-selection]] — `contrasts` "是否走向权重微调（SFT/RL）"是该决策的关键前提（候选）
- [[rlvr]] — `contrasts` 同一数据哲学，RLVR 用策略梯度更新、RAFT 用 SFT 更新；CodingDINO 的单次保留率是两者共同的"内化"证据

## 来源日记

- [[Agent-Lightning系列05：SFT路线剖析]] — reward 造标签、target 是评分键、自蒸馏 vs 蒸馏、SFT vs RL 场景边界、工具调用 SFT、单轮 vs 多轮记录
- [[2026-06-28-RAFT拒绝采样微调]] — RAFT 三步框架、reward 只检票、RAFT vs STaR、demo 退化诊断、社区现状
- [[Agent-Lightning系列06：SFT实战]] — 实战跑通、动态飞轮实验、K=1 慢爬复盘
- [[与AI相处之道系列02：内容工程师]] — 专家示范轨迹当 SFT 数据、"过程和结果都好"的 PRM 级筛选（2026-07-28）
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — CodingDINO-Single 保留多轮质量 85.4%、仍需多轮的动画与边缘、token 成本低 5~7 倍

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 rejection-sampling-finetuning `part-of` agent-lightning；去掉关系 rejection-sampling-finetuning `part-of` method-agnostic｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 44683a1c
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜改回候选 rejection-sampling-finetuning `implements` bitter-lesson｜—｜改为候选 [[rejection-sampling-finetuning]] `implements` [[bitter-lesson]]：关系弱，bitter-lesson-c06 不说明它（2026-12-25 第三轮）｜校验 8c5482af
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 rejection-sampling-finetuning `contrasts` advantage-function｜—｜退役关系 [[rejection-sampling-finetuning]] `contrasts` [[advantage-function]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 998cd4bb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 rejection-sampling-finetuning `contrasts` diffusion-model｜—｜退役关系 [[rejection-sampling-finetuning]] `contrasts` [[diffusion-model]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 95a897d7
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 rejection-sampling-finetuning `contrasts` prompt-optimization-tool-selection｜—｜改为候选 [[rejection-sampling-finetuning]] `contrasts` [[prompt-optimization-tool-selection]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c4ffe2d1
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rejection-sampling-finetuning]] `contrasts` [[reinforcement-learning]]｜—｜批准关系 [[rejection-sampling-finetuning]] `contrasts` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c4ffe2d1
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rejection-sampling-finetuning]] `contrasts` [[rlvr]]｜—｜批准关系 [[rejection-sampling-finetuning]] `contrasts` [[rlvr]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c4ffe2d1
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rejection-sampling-finetuning]] `implements` [[continual-self-improving-ai]]｜—｜批准关系 [[rejection-sampling-finetuning]] `implements` [[continual-self-improving-ai]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c4ffe2d1
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rejection-sampling-finetuning]] `uses` [[generation-evaluation-separation]]｜—｜批准关系 [[rejection-sampling-finetuning]] `uses` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c4ffe2d1
