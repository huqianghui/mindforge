---
title: "任务完成花费（Cost per Task）"
created: "2026-09-28"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - finops
  - agent-evaluation
  - roi
aliases:
  - "cost per task"
  - "每任务成本"
  - "每成功任务成本"
  - "cost-per-successful-task"
  - "AI FinOps 任务口径"
related:
  - "[[llm-serving]]"
  - "[[data-flywheel]]"
  - "[[confidence-calibration]]"
  - "[[generation-evaluation-separation]]"
  - "[[model-routing]]"
  - "[[hybrid-inference-framework-selection]]"
  - "[[azure-copilot-ecosystem]]"
  - "[[reward-design-three-inputs]]"
  - "[[three-layer-token-optimization]]"
  - "[[bitter-lesson]]"
---

# 任务完成花费（Cost per Task）

## 摘要

任务完成花费是 AI FinOps 的度量刻度从 **token 价格**转向**"完成一项任务花多少钱"**之后的核心对象。它把一项由 AI 完成的任务的真实成本拆成三项——`模型调用成本 + 人工验证成本 + (1 − 成功率) × 错误成本`——其中只有第一项随 token 降价而下降。供给方（OpenAI《Building abundant intelligence》）已把度量口径改成"让多少有用工作成为可能"，使用方需要一个对应的刻度来判断"哪些工作值得开展"，这就是任务完成花费。

它同时是一个**分类工具**：AI 好用与不好用的分界不是行业而是两个变量——验证成本（人能否当场判对错）× 错误成本（可逆还是不可逆）。至少一个变量便宜的任务落在"Too good to be true"栏（第一项主导，token 便宜即真便宜）；两个都贵的任务落在"Too bad to be useful"栏（第三项主导，token 降价十倍总成本几乎不动）。迁栏阈值 `(1 − 成功率) × 错误成本 < 人工复核成本` 决定何时去掉人在环里的复核才划算。这一刻度贯穿 [[data-flywheel]] 的三层嵌套循环，并在 [[confidence-calibration]] 进入后把"人工验证"这一项再拆一层（复核 100% → 复核被标记部分）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[cost-per-task-c01]] 任务完成花费 = 模型调用 + 人工验证 + (1 − 成功率) × 错误成本；token 价格只影响第一项（可用 · active）
- [[cost-per-task-c02]] AI 好用与不好用的分界不是行业而是两个变量——验证成本 × 错误成本；"无人在环"与"要求可靠性"是同一件事（待验证 · active）
- [[cost-per-task-c03]] ROI 必须站在接收方算——"成功"的判定归接收方，验收口径与优化口径分开（待验证 · active）
- [[cost-per-task-c04]] 度量最小单位是任务不是调用；使用洞见只给第一项；分桶后策略分叉；任务选择杠杆大于任何优化手段（可用 · active）
- [[cost-per-task-c06]] 实践对照——Jev 判断层压低的是第一项与时间，成功率与错误成本那一项要靠验收器、置信度门控与人工确认守住（待验证 · active）
- [[cost-per-task-c07]] AI 成本治理要从个人技巧变成组织能力——按 Inform → Optimize → Operate 循环运营：先有会话级可见性与归因，再部署压缩、路由、MCP 裁剪，最后定预算与强制策略；最便宜的模型调用是不发起的那一次（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[azure-copilot-ecosystem-c09]] Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档——席位价留在辅助档，Cowork 起按 Copilot Credits 计任务四项输入，但按量 ≠ 按结果；新版 Copilot 统一入口是"借 C 端 agent 形态提升企业渗透"（可用 · active）
- [[confidence-calibration-c04]] 企业落地是两层校准加一层业务策略——模型层校准（RLCD）不能替代应用层校准；阈值从可靠性表反推并带上错误成本（待验证 · active）
- [[harness-quality-gate-c04]] 质量门禁延伸到运行时决策门控——"该不该执行"从布尔开关变成带校准 confidence 的阈值策略，策略函数至少三个输入：校准后概率、错误成本、人工复核成本（待验证 · active）
- [[hybrid-inference-framework-selection-c04]] 六层降本归因拆分——架构定长期价格下限、推理系统定可售吞吐、限时折扣定短期市场价；选型口径应升级为"每成功任务成本"（可用 · active）
- [[llm-serving-c04]] 引擎选型要带日期、带负载形态——按部署规模分档，Hybrid 与 agent 这类前缀复用重的负载 SGLang 先发；读 benchmark 先辨工作点和分母，最后落到每成功任务成本（待验证 · active）
- [[reinforcement-learning-c12]] RLHF 与 RLVR 的区别恰是 AI"好用/不好用"两栏的区别——左栏是 RLHF 训练目标的投影（we optimized for assistance），右栏靠 RLVR 把人工验证换成程序验证；RLCD 是第三条训练目标（待验证 · active）
- [[reward-design-three-inputs-c07]] FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理（待验证 · active）

**说明本页关联的 Claim**

- [[confidence-calibration]] `grounds` 本页：[[confidence-calibration-c04]]、[[harness-quality-gate-c04]]
- 本页 `grounds` [[azure-copilot-ecosystem]]：[[azure-copilot-ecosystem-c09]]
- 本页 `grounds` [[hybrid-inference-framework-selection]]：[[hybrid-inference-framework-selection-c04]]
- 本页 `grounds` [[llm-serving]]：[[llm-serving-c04]]
- 本页 `uses` [[reward-design-three-inputs]]：[[reward-design-three-inputs-c07]]
- [[generation-evaluation-separation]] `grounds` 本页：[[cost-per-task-c03]]
- [[system-one-model]] `addresses` 本页：[[cost-per-task-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——c02 结案：自己的分析框架，演讲只作引子（用户裁决）
- 2026-12-28：/revalidate——复核 6 条：确认 3（c01 c03 c06）、待定 1（c02）、修订 2（c04 c07）
- 2026-11-16：完备性补抽 [[Agentic-Engineering：质量与成本一体化]]，新增 1 条 Claim。
- 2026-09-28：建页。前身是 2026-09-04 HOLD 的 `cost-per-successful-task`（当时单篇六层降本文口径，Claim 并入 [[hybrid-inference-framework-selection]]），复核阈值"第 2 次实践落地"被 FinOps 系列 01~03（独立系列专论）+ Computer Use 系列八费用账 + Codex 系列07 缓存账三处命中，解除 HOLD 升格建页。两变量分界（验证成本 × 错误成本）与 Copilot/Cowork/Super App 阶段模型按"避免碎片化"作页内 Claims 收入，不独立建页。
- 与 [[three-layer-token-optimization]] / [[model-routing]] 的关系：那两页是"左栏第一项"的优化手段，本页给出它们的适用边界（右栏任务 token 层手段几乎无效）。

## 关联概念

- [[llm-serving]] — `grounds` 推理服务的选型与成本归因，最终要比到每成功任务成本
- [[model-routing]] — `constrains` 路由只优化第一项、只对左栏任务有效；切换模型须算缓存总账而非比单价
- [[three-layer-token-optimization]] — `constrains` token 压缩手段的适用边界：右栏任务第三项主导，压第一项过头会让第三项涨回来
- [[hybrid-inference-framework-selection]] — `grounds` 该决策页"选型口径升级为每成功任务成本"Claim 的理论展开（三项公式 + 分桶）
- [[azure-copilot-ecosystem]] — `grounds` Copilot → Cowork → Super App 分档定价（席位 vs Copilot Credits）的解释框架：人在环位置后移

## 关联方法

- [[reward-design-three-inputs]] — `uses` 两本账分家（验收分不动、优化 reward 单设）是防 cost per task 被 Goodhart 的手段

## 来源日记

- [[Agentic-Engineering：质量与成本一体化]] — Agentic Engineering 与 Harness Engineering 的关系、AI FinOps 的组织化
- [[2026-09-25-周五]] — 主任务"FinOps 新指标 ROI——不是 token 价格而是任务完成花费"讨论起点（OpenAI 博文、三类使用洞见、RSI 与飞轮重叠）
- [[2026-09-26-周六]] — 追加讨论：slide 两栏与两变量分界、成本公式、ROI 站接收方；FinOps 系列三篇成文 + 微软定价分档补充
- [[FinOps系列01：从token价格到任务花费]] — 公式、两变量分界、四条度量推论、Copilot→Cowork→Super App 映射与微软定价
- [[FinOps系列03：落地提纲]] — 三类数据源能给/缺什么、七字段、推进顺序、开放问题（活文档，多为待核实）
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — 费用账按模型归属、"条件默认"结论与公式一致
- [[Codex-Desktop系列07：用Jev做模型与推理强度路由]] — 任务级绑定、缓存切换总账、价格为空禁止成本降档

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 cost-per-task `extends` bitter-lesson；去掉关系 cost-per-task `extends` generation-evaluation-separation｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 bbf3cff3
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[cost-per-task]] `constrains` [[model-routing]]｜—｜批准关系 [[cost-per-task]] `constrains` [[model-routing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 bbf3cff3
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[cost-per-task]] `constrains` [[three-layer-token-optimization]]｜—｜批准关系 [[cost-per-task]] `constrains` [[three-layer-token-optimization]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 bbf3cff3
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜新增关系 cost-per-task `grounds` llm-serving；去掉关系 cost-per-task `uses` llm-serving｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 74a820a5
