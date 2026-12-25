---
title: "数据飞轮（Data Flywheel）"
created: "2026-09-28"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - finops
  - self-improvement
  - reward-design
aliases:
  - "data flywheel"
  - "工程数据飞轮"
  - "三层嵌套循环"
  - "飞轮效应"
related:
  - "[[cost-per-task]]"
  - "[[recursive-self-improvement]]"
  - "[[prompt-optimization-maturity-ladder]]"
  - "[[reinforcement-learning]]"
  - "[[bitter-lesson]]"
  - "[[skillopt]]"
  - "[[generation-evaluation-separation]]"
  - "[[reward-design-three-inputs]]"
---

# 数据飞轮（Data Flywheel）

## 摘要

数据飞轮的经典画法是一个圈：使用产生数据，数据改进模型，模型改进带来更多使用。它回答的是**"为什么会越转越快"**——经济学与组织层面的描述，主语是产品或公司，默认人在环里（标注、评估、决定投资），积累的是数据与资本，时间常数以季度计。与它形状相同但主语不同的是 RSI（递归自我改进，见 [[recursive-self-improvement]]）：回答"谁在推轮子、能不能把人拿掉"，主语是一个 agent 系统。一句话骨架："**数据飞轮是 RSI 的宏观影子，RSI 是数据飞轮去掉人之后的样子**"。

本页把两者放回同一张图：**三层嵌套循环**——外圈经济飞轮（OpenAI《Building abundant intelligence》：成本下降→更多工作值得开展→采用带来收入与反馈→再投资）、中圈工程数据飞轮（使用洞见/遥测 → 评估 → 优化 → 部署，人还在环中，优化手段沿 [[prompt-optimization-maturity-ladder]] L0→L2 升级）、内圈 RSI（中圈的自动化版本，agent 对自身历史 replay 与策略选择）。三层之所以能嵌套不脱节，是因为 [[cost-per-task]] 在每层都能读：外圈读作单位经济学、中圈读作评估目标（reward = 成功率 / 成本）、内圈读作 RSI 的优化对象。而三层循环全部运行在"任务已选定"的前提下——金字塔底层 doing the right task 的杠杆大于飞轮与 RSI 本身。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[data-flywheel-c01]] 数据飞轮与 RSI 不是并列概念而是同一循环的两个视角，用三个维度拉开——人在不在环里、积累的是什么、时间常数（待验证 · active）
- [[data-flywheel-c02]] 三层嵌套循环——外圈经济飞轮 / 中圈工程数据飞轮 / 内圈 RSI；关系是供给不是替代（待验证 · active）
- [[data-flywheel-c03]] 反直觉接口——可验证 reward 最充足的恰是"Too bad to be useful"栏；飞轮路线是先让人在右栏当验证器，成功率越过阈值后任务迁栏（待验证 · active）
- [[data-flywheel-c04]] 安全阀——评估门控独立于优化目标；两本账分家；先把 reward 做稳再让轮子转快（待验证 · active）
- [[data-flywheel-c05]] 金字塔底层——三层循环都压在"做对的任务"上；中圈资产按可能被清零折旧，评估集与验收标准最抗归零（待验证 · active）
- [[data-flywheel-c06]] 证明"越用越准"要固定查询、只让知识状态变——冻结一批查询按时间回放到不同阶段的知识库，学习曲线才能干净归因；模型基准与学习曲线基准分开，并同时堵住时间泄漏与"查询自己进库"两种泄漏（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[confidence-calibration-c05]] 验证 → 校准 → 后训练顺序不能反；bad-case 挖掘而非全量塞数据；企业自己的"决策 + 结果"标签可构造比前沿共识更好的 RLCD 信号（待验证 · active）
- [[prompt-optimization-maturity-ladder-c05]] 阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从"人改人看"退到"人定评估集、算法闭合回路"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知（待验证 · active）
- [[recursive-self-improvement-c08]] RSI = Recursive Self-Improvement（用改进后的能力再改进自己），不是 recurrent 也不指"递归超级智能"；它是数据飞轮去掉人之后的样子，进内圈的判据是"写得出验证器"（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[recursive-self-improvement]]：[[data-flywheel-c01]]、[[data-flywheel-c02]]、[[recursive-self-improvement-c08]]
- 本页 `uses` [[prompt-optimization-maturity-ladder]]：[[prompt-optimization-maturity-ladder-c05]]
- [[recursive-self-improvement]] `contrasts` 本页：[[data-flywheel-c01]]、[[data-flywheel-c02]]、[[recursive-self-improvement-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-16：完备性补抽 [[摄像头ReID：越用越准的评估设计]]，新增 1 条 Claim。
- 2026-09-28：建页。前身是 2026-09-20 harvest 裁决"不建页"（通用商业术语 + 引用均在具身系列内部，L2→L4 飞轮裂缝素材归 [[world-model]] 与 [[reinforcement-learning]]），复核阈值"非具身系列独立深入引用"被 FinOps 系列 02 整篇专论命中，解除 HOLD 建页。具身域"L2→L4 数据飞轮裂缝"（L2 数据学的是 human driving distribution 而非"我该怎么开"，须插入 World Model+Simulation+RL 环节）已作 Claim 收入 [[reinforcement-learning]]，本页不重复，视为本页"飞轮不能纠正任务/分布选错"论断在自驾域的先例。
- RSI 本身不独立建页（维持 2026-09-23 裁决），作 [[continual-self-improving-ai]] 的别名与 Claims；本页只收"飞轮 vs RSI"的对照关系与三层循环框架。
- 2026-10-24：RSI 已独立建页 [[recursive-self-improvement]]（解除上条裁决），本页 RSI 指向与 `contrasts` 关联改到新页。
- 待深入（系列 02 自列）：中圈到内圈的迁移阈值（L1→L2 有 30~50/100+ 条数据阈值，L2→RSI 是否有类似阈值或取决于 replay coverage）；人从环里退出的顺序（标注/评估/决策三角色哪个先退）；RSI 在 coding agent 之外右栏任务的 replay 可用性；三层之间的预算传递。

## 关联概念

- [[cost-per-task]] — `uses` 任务完成花费是贯穿三层循环的同一把刻度（单位经济学 / 评估目标 / RSI 优化对象），也是迁栏阈值的来源（候选）
- [[recursive-self-improvement]] — `contrasts` RSI 是飞轮去掉人之后的样子：同一循环形状，主语从产品/公司换成 agent 系统，积累从数据资本换成能力本身，时间常数差两到三个量级
- [[reinforcement-learning]] — `uses` 内圈 RSI 几乎只能建立在 RLVR 式可验证信号之上；RLHF 式主观分对应左栏、在离线回放中无法重新获得
- [[skillopt]] — `uses` `best_skill.md` 是 RSI 积累"能力本身"这类资产的具体形态；bad-case mining 是中圈到内圈的同一循环（候选）
- [[generation-evaluation-separation]] — `uses` 内圈加速的刹车：判分的评估器不能与被优化策略共享目标函数

## 关联方法

- [[prompt-optimization-maturity-ladder]] — `uses` 中圈优化手段沿 L0→L2 逐级上升，人的参与逐级后退；L1 用 RLHF 式主观分、L2 才有机会接 RLVR 式客观分
- [[reward-design-three-inputs]] — `uses` 两本账分家与"确定性规则分白送零噪声信号"是内圈安全阀的具体做法

## 来源日记

- [[摄像头ReID：越用越准的评估设计]] — "越用越准"怎么证明：两类基准、冻结查询回放、两种泄漏
- [[2026-09-25-周五]] — 主任务讨论：RSI 与数据飞轮重叠的处理（同一循环两视角、三维度、三层嵌套、贯穿指标、Goodhart 警告）
- [[2026-09-26-周六]] — 追加：右栏迁左栏路线、RLHF/RLVR 两栏对应、金字塔底层与 FLAN lesson；系列 02 成文
- [[FinOps系列02：数据飞轮与RSI]] — 全部五条 Claims 的来源专论
- [[2026-09-22-Dream-RSI]] — 内圈 RSI 三阶段循环（探索 / replay simulator / dreaming）的机制参照

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 data-flywheel `extends` bitter-lesson｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d7a8ec04
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 data-flywheel `uses` cost-per-task｜—｜改为候选 [[data-flywheel]] `uses` [[cost-per-task]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef6e49c6
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[data-flywheel]] `uses` [[generation-evaluation-separation]]｜—｜批准关系 [[data-flywheel]] `uses` [[generation-evaluation-separation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef6e49c6
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[data-flywheel]] `uses` [[reinforcement-learning]]｜—｜批准关系 [[data-flywheel]] `uses` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef6e49c6
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[data-flywheel]] `uses` [[reward-design-three-inputs]]｜—｜批准关系 [[data-flywheel]] `uses` [[reward-design-three-inputs]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ef6e49c6
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 data-flywheel `uses` skillopt｜—｜改为候选 [[data-flywheel]] `uses` [[skillopt]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 367df682
