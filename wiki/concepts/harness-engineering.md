---
title: "Harness Engineering"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - ai-engineering
  - harness
  - agent
aliases:
  - "驾驭工程"
  - "Harness Engineering"
related:
  - "[[agent-harness]]"
  - "[[bitter-lesson]]"
  - "[[cybernetics-harness-design-sheet]]"
  - "[[harness-quality-gate]]"
  - "[[one-person-team]]"
  - "[[online-learning]]"
  - "[[reinforcement-learning]]"
  - "[[rtk-token-compression]]"
  - "[[skill-runtime]]"
  - "[[ai-skill-formation]]"
  - "[[regulation-first-design]]"
  - "[[agent-infra-three-layers]]"
---

# Harness Engineering

## 摘要

Harness 本身是什么、归谁、和 framework / runtime 的边界，见 [[agent-harness]]；本页讲把它做好的工程方法。

Harness Engineering（驾驭工程）是 Prompt Engineering 和 Context Engineering 的超集，三者构成同心圆包含关系。核心主张是：Agent 的"智能"来自 model，但"可靠性"来自 harness——外部系统代码（Tools + Knowledge + Observation + Action Interfaces + Permissions）。这一范式在 2026 年初由 OpenAI、Anthropic、Google DeepMind 独立演化趋同，标志着行业共识。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[harness-engineering-c01]] Harness Engineering 是 Prompt Engineering 和 Context Engineering 的超集（待验证 · active）
- [[harness-engineering-c02]] 三家公司独立演化出同一套 Harness 设计范式（待验证 · active）
- [[harness-engineering-c03]] Agent 的两种典型失败模式是系统设计问题而非模型能力问题（待验证 · active）
- [[harness-engineering-c04]] 级联失败是 Harness Engineering 出现的核心驱动力（待验证 · active）
- [[harness-engineering-c05]] OpenAI 的 Harness Engineering 五大支柱（可用 · active）
- [[harness-engineering-c06]] Agent 的智能来自 model，可靠性来自 harness（待验证 · active）
- [[harness-engineering-c07]] "Agent = Model, Not Framework" 是一个工程立场（待验证 · active）
- [[harness-engineering-c10]] 控制论是 Harness Engineering 的理论根基——三层控制模型（待验证 · active）
- [[harness-engineering-c11]] Claude Code 的 98.4% 代码是运行基础设施，决策逻辑只占约 1.6%（待验证 · active）
- [[harness-engineering-c12]] 多模型 harness 必须自建三层评测体系——离线 benchmark → PR 门禁 → 生产 A/B（可用 · active）
- [[harness-engineering-c13]] Agent 行为回归是传统 CI 测不出的新回归类别——今天的门禁靠作者自我申报触发（待验证 · active）
- [[harness-engineering-c14]] InkOS 在 AI 小说创作领域独立发现了 Harness Engineering 的核心范式——跨领域验证（待验证 · active）
- [[harness-engineering-c15]] AI Agent 创作存在三种范式——纯多 Agent / Agent+微调 / Harness 驱动（可用 · active）
- [[harness-engineering-c16]] V-Model 双轨把"凡可确定性计算的绝不交给 LLM"应用到合规领域（待验证 · active）
- [[harness-engineering-c17]] 选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制"离模型越近越可移植"（待验证 · active）
- [[harness-engineering-c18]] 外层 Harness 框架 Skill 化收敛——复杂度没有消失，而是沉到宿主与模型两端（可用 · active）
- [[harness-engineering-c19]] Agentic Engineering 是学科，Harness Engineering 是其中"怎么控制 agent"的技术方法；harness 不是 agent、prompt 或 workflow，而是持续回答五个问题的系统（待验证 · active）
- [[harness-engineering-c20]] 人和 agent 的分工按 Delegate → Review → Own 三档划——可行性分析、脚手架、测试、文档委派出去，架构对齐与安全合规人来审，优先级、新抽象和生产签核人来拥有；开发流程各阶段按这三档配模型和工具（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[meta-harness-c01]] Meta-Harness 给出了比业界主流更精确的 Harness 定义（可用 · active）
- [[meta-harness-c04]] Harness 优化本质上是一个搜索问题（可用 · active）

**说明本页关联的 Claim**

- [[agent-harness]] `grounds` 本页：[[harness-engineering-c02]]、[[harness-engineering-c06]]、[[harness-engineering-c17]]、[[harness-engineering-c19]]
- [[cascaded-pipeline]] `grounds` 本页：[[harness-engineering-c04]]
- [[context-engineering]] `part-of` 本页：[[harness-engineering-c01]]
- [[cybernetics-agent-design]] `grounds` 本页：[[harness-engineering-c10]]
- 本页 `uses` [[skill-pattern]]：[[harness-engineering-c18]]
- [[meta-harness]] `extends` 本页：[[meta-harness-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）：3 条修订——Claude Code 代码占比改为社区估算的 98.4% / 1.6%（0.9 → 0.8）；Copilot Studio harness 组成更新为 Microsoft Copilot / Customer Conversation / standard；InkOS 例子更新为 2.0 的单一 harness 加 19 个 skill。

- 2026-11-24：/extract-knowledge 厚度补抽 Agentic Engineering：新增"学科与方法的关系、harness 的五个问题"和"Delegate → Review → Own 分工"两条。
- 2026-04-16：Meta-Harness 论文对 Harness 给出了比 LangChain 主流定义更窄、更精确的操作性定义，两者并不矛盾但侧重点不同——前者聚焦信息管道，后者泛指"模型之外的一切"。
- 2026-04-17：控制论视角引入，将 Harness Engineering 从工程方法论上溯到控制论理论根基。三套框架（控制论五层 / 六层架构 / 三层控制模型）互补：搭系统用六层，调系统用三层，设计决策回控制论。
- 2026-04-23：InkOS 分析证实 Harness Engineering 范式具有跨领域普适性（从 Coding 扩展到小说创作），核心公式 Agent = Model + Harness 在文学领域同样成立。
- 2026-07-14：VS Code Copilot 博客解读补充两条工程证据：三层评测体系（VSC-Bench→PR 门禁→生产 A/B）与"agent 行为回归"这一传统 CI 盲区。harness 的产品战略层议题（第一方绑定 vs 多模型适配）另建 [[model-harness-codesign]] 页。
- 2026-07-20：SDD/V-Model 提供合规域延伸证据：确定性脚本验证追溯 + 模板门禁，Harness 范式从 Agent 系统扩展到软件开发方法论本身。
- 2026-09-12：evolve-wiki 例行复核——"OpenForge 给出 harness 的正式学术定义"Claim 有 arXiv 论文原文支撑，按官方文档/论文置信度下限规则 0.75→0.8。
- 2026-08-04：从 Foundry Toolbox/Skills 篇补充 OpenForge 正式定义（Model+Harness+Environment 三元）、Copilot Studio 三 harness 产品证据与"离模型越近越可移植"分层——harness 定义谱系现有三档：泛指（LangChain）> 编排脚手架（OpenForge）> 信息管道（Meta-Harness）。
- 2026-08-10：补充 harness 与 Agent Runtime 的正交辨析——harness 面向 model（同心圆内），runtime 面向 infra（承载同心圆的外侧层），给出换模型/谁在焦虑两个边界测试；与 OpenForge 三元结构兼容：runtime 大致对应托管化的 Environment + 部分平台 harness。
- 2026-08-10：Copilot Studio 三 harness GA（2026-08-03，Copilot Chat/Standard/GitHub Copilot）提供"选 harness 即选 runtime"的产品证据，替代此前 preview 期的"经典/生成式/Copilot 运行时"三分——托管平台把 harness 与 runtime 打包出售，依赖管理被 MCP/connector/skill 扩展点取代；skill scripts 的执行环境断层另见 [[skill-runtime]]。
- 2026-08-30：注入系列14 Skill 化收敛 Claim（三层分工格局/四个收敛原因/竞争维度迁移）；"离模型越近越可移植"分层判据升格独立页 [[harness-portability-spectrum]]（原始 Claim 保留本页，判据归口新页）。
- 2026-08-10：补充 framework/harness/runtime 三层链条辨析——framework 是 dev-time 的"造 harness 工具包"，运行期消融在 harness 里；"Agent = Model, Not Framework" Claim（2026-04-13）由此获得新解读：它是 harness 路线对重 framework 封装路线的立场表态。
- 2026-09-04：注入五平台横评的编排接入镜像两式（dsh loop 内挂 / OpenHands loop 外包）与"控制权在哪一层"选型判据；绑定×可分解十字定位归口 [[model-harness-codesign]]，搬家工具市场实证归口 [[harness-portability-spectrum]]。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 7、确认 1、长效 13
- 2026-11-16：harness 作为实体的 7 条 Claim（OpenForge 定义、与 framework / runtime 的边界、三类归属、托管平台打包、编排接入两式、职责边界）搬到新页 [[agent-harness]]，本页只留"怎么把 harness 做好"的工程方法。
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 2
- 2026-12-13：/loop-revalidate（Loop⑥）——确认 1（`~requires-eval-assessment` 9 个 PR 中 8 个作者自打，GitHub API 实查）
- 2026-12-21：[[harness-engineering-c17]] 按冲突 #4 修订："同一 agent 配置换 harness"改为"同一需求换 harness 要重建 agent"（建后不能互转）；[[harness-portability-spectrum-c01]] 与 harness-portability-spectrum 页摘要同步

## 关联概念

- [[one-person-team]] — `grounds` Harness Engineering 是实现一人团队的技术基础
- [[rtk-token-compression]] — `uses` Token 压缩是 Harness 工程的一个环节（候选）
- [[cybernetics-harness-design-sheet]] — `uses` 控制论 Design Sheet 是 Harness 设计流程的前置检查工具
- [[online-learning]] — `contrasts` Harness 是外部控制器不改参数，在线学习把控制器写进模型内部改参数；伪在线学习（memory/RAG/reflection）本质仍是 harness
- [[reinforcement-learning]] — `contrasts` Harness 是 LLM Agent 对 RL 学习能力缺失的工程补偿
- [[skill-runtime]] — `constrains` harness + runtime 共同决定 skill 声明的依赖是否被满足，scripts 层可移植性受 runtime 约束
- [[skill-pattern]] — `uses` 外层 harness 框架正在 Skill 化收敛

## 来源日记

- [[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]] — Harness Engineering 概念首次系统阐述
- [[Vibe-Coding系列02：架构师视角的Harness实践|Vibe Coding系列02]] — OpenAI 五大支柱详解
- [[Claude-Code系列02：learn-claude-code|learn-claude-code]] — 从 Claude Code 源码理解 Harness 实践
- [[2026-04-16-周四]] — Meta-Harness 论文解读，补充精确 Harness 定义和自动化优化
- [[2026-04-17-周五]] — 控制论视角引入，三层控制模型、Claude Code 绝大部分代码是 harness（数字 2026-11-24 更正为 98.4% 运行基础设施）
- [[2026-04-23-周四]] — InkOS 跨领域验证：AI 小说创作中的 Harness Engineering 范式、三种 AI 创作范式总结
- [[Agent=Model+Harness]] — VS Code 三层评测体系、agent 行为回归门禁、`~requires-eval-assessment` 自我申报实证、L1/L2/L3 分层约束
- [[Spec-Kit系列00：SDD、TDD与V-Model融合]] — V-Model 确定性脚本验证（Harness 范式的合规域延伸）
- [[Foundry-Toolbox与Skills解析]] — OpenForge 正式定义、Copilot Studio 三 harness、可移植性分层（2026-07-30）
- [[2026-08-10-周一]] — Harness vs Agent Runtime 正交辨析（面向 model / 面向 infra、两个边界测试）；Copilot Studio 三 harness GA 与"选 harness 即选 runtime"（2026-08-10）
- [[Agent基础设施系列04：Framework层与三层串联]] — harness 归属三类、何时选 framework / harness、harness 用法与选型表（2026-11-02）
- [[Agentic-Engineering：质量与成本一体化]] — 学科与方法的关系、五个问题、Delegate → Review → Own

## 修改记录

- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 harness-engineering `uses` skill-pattern｜—｜新增关系 [[harness-engineering]] `uses` [[skill-pattern]]：由 harness-engineering-c18 支撑｜校验 32453c67
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `constrains` [[skill-runtime]]｜—｜批准关系 [[harness-engineering]] `constrains` [[skill-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 32453c67
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 harness-engineering `contrasts` agent-infra-three-layers｜—｜改为候选 [[harness-engineering]] `contrasts` [[agent-infra-three-layers]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 bdfef7bb
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `contrasts` [[bitter-lesson]]｜—｜批准关系 [[harness-engineering]] `contrasts` [[bitter-lesson]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 bdfef7bb
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜去掉关系 harness-engineering `contrasts` harness-quality-gate｜—｜退役关系 [[harness-engineering]] `contrasts` [[harness-quality-gate]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 31cf987e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `contrasts` [[online-learning]]｜—｜批准关系 [[harness-engineering]] `contrasts` [[online-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 31cf987e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `contrasts` [[reinforcement-learning]]｜—｜批准关系 [[harness-engineering]] `contrasts` [[reinforcement-learning]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 31cf987e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `produces` [[cybernetics-harness-design-sheet]]｜—｜批准关系 [[harness-engineering]] `produces` [[cybernetics-harness-design-sheet]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 31cf987e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[harness-engineering]] `produces` [[one-person-team]]｜—｜批准关系 [[harness-engineering]] `produces` [[one-person-team]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 31cf987e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 harness-engineering `uses` rtk-token-compression｜—｜改为候选 [[harness-engineering]] `uses` [[rtk-token-compression]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1d110190
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜新增关系 harness-engineering `grounds` one-person-team；新增关系 harness-engineering `uses` cybernetics-harness-design-sheet；去掉候选 harness-engineering `contrasts` agent-infra-three-layers；去掉关系 harness-engineering `contrasts` bitter-lesson；去掉关系 harness-engineering `produces` cybernetics-harness-design-sheet；去掉关系 harness-engineering `produces` one-person-team｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 0424edc0
