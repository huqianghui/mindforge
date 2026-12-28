---
title: "System One 模型（Typed Decision 决策原语）"
created: "2026-09-28"
updated: "2026-09-28"
tags:
  - wiki
  - concept
  - decision-model
  - agent-harness
  - model-routing
aliases:
  - "System One Model"
  - "typed decision"
  - "决策模型"
  - "Jev"
  - "TypeSafe Jev"
  - "决策原语"
related:
  - "[[confidence-calibration]]"
  - "[[generation-evaluation-separation]]"
  - "[[llm-as-a-judge]]"
  - "[[model-routing]]"
  - "[[computer-use]]"
  - "[[harness-quality-gate]]"
  - "[[decision-policy-executor-split]]"
  - "[[cost-per-task]]"
---

# System One 模型（Typed Decision 决策原语）

## 摘要

System One 模型是一类**不生成文本、只对调用方运行时声明的问题返回类型化决策**的模型：输出的基本单位从 token 换成 typed decision——目前三种原语 Choice（从固定选项中选）、Score（打分）、Noul（是或否），每个问题直接给出一个概率分布和一个 confidence，多个问题在同一次前向里并行给出。名字借自 Kahneman 的 System 1/2：现有 LLM（长思维链、多秒级、面向人的文字）全部落在 System 2 一侧，而软件里绝大多数决策（这条消息是不是垃圾、下一步调哪个工具、这个请求属哪类）要的是一个快速的 System 1 答案。它不是"不思考、智力低"，也不是"更小的 LLM"，改变的是计算形式。

该类别目前由 TypeSafe AI 定义，首款产品 Jev（2026-09-15 发布，取自经济学家 Jevons，训练目标 RLCD，见 [[confidence-calibration]]），"System One Model"尚未成为社区共识，架构细节未公开；但"把不确定性变成软件可消费的一等公民"这个方向对 agent 与 harness 的意义是实在的——传统 agent 最大的问题不是不知道答案，而是不知道自己不知道却继续执行。它与 reasoning 模型是**组合而非替代**：System One 做快速的分类、打分、路由、门控层，少量困难或开放式 case 交给 reasoning 模型，让这次交接干净的正是 confidence 阈值——这是 [[generation-evaluation-separation]]"生成归 LLM、判断该不该执行归专门决策层"的模型级形态。vault 内两处实践（Computer Use 动作判断、Codex 模型与 effort 路由）的共同分工见方法页 [[decision-policy-executor-split]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[system-one-model-c01]] 准确的说法不是"把 decoding 并行化"，而是输出原语从 token 换成 typed decision——由此几个性质是构造上成立的（待验证 · active）
- [[system-one-model-c02]] 与 reasoning 模型八维对照——关系是组合而非替代，confidence 阈值是交接点（待验证 · active）
- [[system-one-model-c03]] 为什么不是"LLM 换一个分类头"——四件事：运行时答案空间、原生并行多问题、校准拿不到、去自回归即去测试时算力（待验证 · active）
- [[system-one-model-c04]] 企业今天就能搭简版验证"决策层单独拆出来"是否成立——LLM 约束单步解码读选项 logit + 自有标签 temperature scaling，固定任务可直接微调 encoder（待验证 · active）
- [[system-one-model-c05]] 实践位置——UI 动作判断与模型/effort 路由；Jev 只判断不执行、不看图、不授权，确定性代码守边界（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[computer-use-c16]] Jev skill 是"条件默认"不是"优先选择"——DOM 可观察/目标明确/有程序化验收/动作可逆的网页任务默认 jev-browser；纯视觉、跨 App、有 stakes 动作与用户点名各有归口；桌面 Computer Use 尚无有效数据（可用 · active）
- [[confidence-calibration-c02]] RLCD 当前的参照物是前沿模型的概率分布而非真实结果——数学上接近软标签蒸馏，Jev 精确继承 teacher 的校准或偏差（待验证 · active）
- [[cost-per-task-c06]] 实践对照——Jev 判断层压低的是第一项与时间，成功率与错误成本那一项要靠验收器、置信度门控与人工确认守住（待验证 · active）
- [[llm-as-a-judge-c07]] 左栏开放式生成没有 ground truth 只能靠 LLM judge——它是 RLHF 的推理时版本；右栏任务优先接程序化验证器，judge 退为兜底；typed 决策模型是同一判断层的另一种实现（待验证 · active）
- [[model-routing-c05]] 路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是"是否值得打破绑定"（待验证 · active）
- [[model-routing-c06]] 路由判断层三选一：规则匹配做筛子、轻量 LLM 可推理可解释、typed 决策模型给校准过的分布——三者可叠不是二选一（待验证 · active）

**说明本页关联的 Claim**

- [[computer-use]] `uses` 本页：[[computer-use-c16]]
- [[decision-policy-executor-split]] `implements` 本页：[[model-routing-c05]]
- [[llm-as-a-judge]] `contrasts` 本页：[[llm-as-a-judge-c07]]
- [[model-routing]] `uses` 本页：[[model-routing-c06]]
- 本页 `addresses` [[cost-per-task]]：[[cost-per-task-c06]]
- 本页 `uses` [[confidence-calibration]]：[[confidence-calibration-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-09-28：建页。"产品名不建页"先例（orca/cmux/Blender/Astra）不变——本页主语是 System One 模型这一类别及其 typed decision 原语，Jev / TypeSafe / RLCD 作别名；三篇（product 概念篇 + Computer Use 系列八 + Codex 系列07）跨三目录深度展开且互引。保留项（Jev 文自列）：架构未公开、输入仅文本、benchmark 自报且参考模型偏向两家厂商、定价可能含补贴——不妨碍理解概念，但妨碍现在就在高 stakes 决策上依赖它。
- 与 [[llm-as-a-judge]] 的关系是对照而非替代：judge 通过 LLM 生成文字（可给 rationale、可思维链、RLHF 校准差）做评估，System One 模型通过 typed decision（无理由、单次前向、校准是训练目标）做判断——同一"判断层"的两种实现。

## 关联概念

- [[confidence-calibration]] — `uses` System One 模型的可用性建立在校准之上：RLCD 是模型层校准，应用层校准由使用方补
- [[harness-quality-gate]] — `grounds` 为门控提供可读的不确定性信号（confidence + 候选概率），使"该不该执行"从布尔开关变成带阈值的策略（候选）
- [[cost-per-task]] — `addresses` 判断层压低成本里的第一项和时间；成功率与错误成本仍靠验收器、门控与人工确认

## 关联方法


## 来源日记

- [[2026-09-26-周六]] — FinOps 系列 02 确认 TypeSafe 演讲出处，注明其为 Jev 预热与讲者立场
- [[2026-09-27-周日]] — 主任务"熟悉和使用 Jev 模型"：概念篇 + 两篇实践篇成文，jev-router 代码随文提交
- [[TypeSafe-Jev：可校准的决策原语]] — 第一节 System One 与 reasoning 模型分界、1.5 为什么不是换分类头、第五节判断与保留
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — API/skill/执行器三层分清、两种接法
- [[Codex-Desktop系列07：用Jev做模型与推理强度路由]] — Jev 只判断的角色边界、四个 typed 问题

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 system-one-model `extends` generation-evaluation-separation｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 b2aac0eb
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 system-one-model `grounds` harness-quality-gate｜—｜改为候选 [[system-one-model]] `grounds` [[harness-quality-gate]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 997f8222
- 2026-12-28 10:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 system-one-model `produces` decision-policy-executor-split｜—｜冲突检测边层面问题裁决（2026-12-28）：produces 不合定义，删去；反方向 decision-policy-executor-split implements 本节点已表达｜校验 effc26d8
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 system-one-model `contrasts` llm-as-a-judge｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 525dddf4
