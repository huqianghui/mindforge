---
title: "Personal Knowledge Compiler"
created: "2026-04-13"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - knowledge-management
  - obsidian
  - omc
aliases:
  - "Knowledge Management"
  - "知识管理"
  - "个人知识编译器"
  - "PKC"
  - "Personal Knowledge Compiler Workflow"
  - "个人知识编译工作流"
  - "PKC Workflow"
related:
  - "[[llm-wiki]]"
  - "[[notion-as-ai-layer]]"
  - "[[spatial-intelligence]]"
  - "[[graph-engineering]]"
  - "[[graphrag]]"
---

# Personal Knowledge Compiler

## 摘要

个人知识编译器（PKC）是将日记/笔记/文章通过 LLM 编译为结构化知识库的实践。核心洞察：日记按时间线写但按主题消费，存在根本性结构错配。Karpathy 的 LLM Wiki 模型将 LLM 视为知识维护者（像 Wikipedia 编辑）而非问答者——"RAG = search, LLM Wiki = writing a book"。

## 适用条件

- **前置依赖**：Obsidian vault（或同类 Markdown 知识库）、Claude Code + 自定义 Agent、wiki 目录结构和模板
- **适用场景**：长期积累的日记/笔记体量超过手动整理能力时
- **不适用场景**：纯项目管理（任务追踪不是知识编译）；内容量太少（< 30 篇笔记直接手动整理更高效）

## 步骤

### Step 1: 日记写入（每日）

- **输入**：当日工作内容、学习笔记、技术决策
- **操作**：按固定四段结构写日记（任务打卡 → 追踪任务 → 今天主任务 → 其他事项）
- **输出**：时间线结构的日记文件（`daily-work-item/YYYY-MM-DD-周X.md`）
- **判断标准**：日记包含具体的技术判断和决策理由，不仅仅是任务清单

### Step 2: 知识提取（每日或按需）

- **输入**：一段时间的日记和文章
- **操作**：运行 `/extract-knowledge` 命令，Agent 从内容中识别技术概念、工具评价、方法论、决策论断
- **输出**：新建/更新的 wiki 概念页，包含结构化 Claims
- **判断标准**：关键概念和论断被提取到 `wiki/concepts/` 中

### Step 3: 知识演进（每周）

- **输入**：现有 wiki 概念页
- **操作**：运行 `/evolve-wiki` 命令，Agent 更新置信度、标记 stale Claims、生成/更新摘要、刷新关联
- **输出**：更新后的概念页，置信度反映最新证据
- **判断标准**：60+ 天未更新的 Claims 被标记为 stale，多次验证的 Claims 置信度提升

### Step 4: 冲突检测（每周或按需）

- **输入**：所有 wiki 概念页的 Claims
- **操作**：运行 `/detect-conflict` 命令，Agent 扫描语义对立的论断
- **输出**：冲突报告，标记 conflicting Claims
- **判断标准**：互相矛盾的 Claims 被标记并提供裁决建议

### Step 5: 人工裁决（按需）

- **输入**：冲突报告 + 自身判断
- **操作**：人工审查 conflicting Claims，决定保留/更新/废弃
- **输出**：裁决后的 Claims 状态更新
- **判断标准**：所有 conflicting Claims 有明确处置

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 日记量少（< 3 天） | 仅执行 Step 2 | 演进和冲突检测在小样本上意义不大 |
| 首次使用 | 全量提取（Step 2 扫描所有目录） | 建立知识库基线 |
| 常规维护 | Step 2（每日）+ Step 3-4（每周） | 平衡提取频率和维护成本 |
| 差距要跨几天、证据分几种来源才能定 | 在 wiki 之外开一个研究现场（画布或一页 Markdown），结果用研究简报回到 Step 2 | wiki 是长期记忆、要求单写入；研究现场需要能乱摆、能并排放两种解释 |
| 小范围材料加 Markdown 简报已经够用 | 先加"从差距生成研究简报"的入口，不集成画布工具 | 只有经常要重排证据、并排比较分支、跨天恢复现场时，才值得做与画布的往返 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[personal-knowledge-compiler-c01]] 日记存在写入与消费的结构错配（待验证 · active）
- [[personal-knowledge-compiler-c02]] LLM Wiki 模型——LLM 是维护者不是问答者（可用 · active）
- [[personal-knowledge-compiler-c03]] 知识碎片化问题及解法（待验证 · active）
- [[personal-knowledge-compiler-c04]] PKC 四层知识模型——Concept/Method/Decision/Typed Relations（待验证 · active）
- [[personal-knowledge-compiler-c05]] 五项高维度改进构成 PKC 持续演进机制（待验证 · active）
- [[personal-knowledge-compiler-c06]] 知识图谱可视化让 PKC 从文本走向交互式图谱（待验证 · active）
- [[personal-knowledge-compiler-c07]] 一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零（待验证 · outdated）
- [[personal-knowledge-compiler-c08]] PKC 站在全球空白的 gap 中——typed edges + 时间演替都在做，缺的是类型化边 linter 与 typed vs untyped 检索 eval（待验证 · active）
- [[personal-knowledge-compiler-c09]] 获取前端与编译后端分离——Codex 管拿回来、Claude Code 管知识化，交接走落盘协议（待验证 · active）
- [[personal-knowledge-compiler-c10]] Spatial Memory 的数据库式消费与"编译一次、持续查询"同构——知识编译原则的空间域实例（待验证 · active）
- [[personal-knowledge-compiler-c11]] PKC 的风险是让 AI 替我消化——要防三件事：确认偏差（批准了却讲不出来）、只记录不应用、先问 AI 再思考；对策是无参考解释测试、记录知识在哪里被用过、先写下自己的判断再让 AI 补盲区（待验证 · active）
- [[personal-knowledge-compiler-c12]] wiki 图谱的边全部来自自己写过的东西，只能反映"已经想到的联系"——这是编译式知识库的结构性局限，补法是让外部文献共现提示候选边、由自己定关系类型（待验证 · active）
- [[personal-knowledge-compiler-workflow-c03]] wiki 管住了"知道什么"，"正在查什么"没有地方放——研究现场不进 wiki，研究结果用一份可审阅的 Markdown 简报回到 Claim 流程：Agent 提议，我决定，写入只走一条路（已验证 · active）
- [[personal-knowledge-compiler-workflow-c04]] 研究现场借三点——从差距切出一小块图开工（上下文边界清楚胜过多）、证据和结论并排并标出"支持 / 限制适用范围 / 仍待验证"、Agent 查到的东西回到对应位置而不是堆在对话末尾（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[context-engineering-c07]] 把上下文当一条供应链来看——取料、加工、库存、即时检索、最后装配五段，任何一段出问题都会传到输出，最后一段的提示模板补不了前面的过期数据或错误检索（待验证 · active）
- [[feedback-loop-c03]] 知识管理也需要反馈闭环——日记到 wiki 的循环（待验证 · active）

**说明本页关联的 Claim**

- [[graph-engineering]] `grounds` 本页：[[personal-knowledge-compiler-c06]]
- [[graphrag]] `contrasts` 本页：[[personal-knowledge-compiler-c07]]
- 本页 `implements` [[llm-wiki]]：[[personal-knowledge-compiler-c02]]
- 本页 `uses` [[feedback-loop]]：[[feedback-loop-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-06：与新建的 [[graphrag]] 互指 `contrasts`；"边只来自自己写过的东西"一条漂移复核，结论不变。
- 2026-12-02：《Obsidian 里的三种知识图谱》补"边只来自自己写过的东西"这一局限；"知识图谱可视化"Claim 补 12-01 时点数字。
- 2026-11-16：完备性补抽 [[与AI相处之道系列01：从工具到认知伙伴]]，新增 1 条 Claim。
- 2026-08-30：注入获取/编译分工 Claim（Computer Use 系列五 + inbox/codex 协议实际走通）。
- 2026-08-16：Graph Engineering 讨论把 PKC 置入 GraphRAG 坐标系——wikilink vault=80% 图索引、PKC 位于 linter+eval 全球空白 gap 中。4 月的基础 Claims 维持 stale，等 PKC 系列新文复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1、确认 1
- 2026-12-23：同义词合并——原方法节点 Personal Knowledge Compiler Workflow（personal-knowledge-compiler-workflow）讲的是同一件事，并入本节点：别名、章节、Claim 与关联一并迁入

## 实践记录

### Practice: 2026-12-11 — Huabu 研究现场与 Codex 桌面端的文件往返
- **应用场景**：AGC 长 SSE 连接是否会被网关默认超时切断（运行时行为类开放问题），在本地 Huabu 里分别接 GitHub Copilot 与 Codex 搭研究画布，再用 Codex 桌面端把 Space 当普通文件夹读写
- **实际结果**：部分成功——Copilot 按指令搭出五个 Frame、八张 Note、四条带标签连线，17 处改动进审查卡片；Codex 桌面端 25 秒列对 5 个 Frame、9 张 Note、5 条连线，在分支正文末尾加一行，并按原论断、拟议改动、来源、适用条件、仍待验证五项写出研究简报，回到 Huabu 刷新可见，`space.json` 未被改动
- **偏差与调整**：从源码安装时 pnpm 自动切换版本签名校验失败，在项目 `.npmrc` 关掉版本切换才装上；Huabu 里发起的 Codex 会话在桌面端 Recents 不显示，没法跨端接着聊，改为走文件层往返
- **经验教训**：研究现场（画布）和简报写作（桌面端 Agent）通过文件夹就能分工，"从差距生成研究简报"可以先手工跑起来；布局和选区能否少交代上下文、第二天能否更快接上，还没测
- **置信度影响**：研究简报回到 Claim 流程那条有了第一次试跑，保持 0.6，等基线对照后再调
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[llm-wiki]] — `implements` PKC 是 LLM Wiki 的实践方法论
- [[context-engineering]] — `uses` 研究现场按一小块图给 Agent 上下文，边界清楚胜过多
- [[feedback-loop]] — `uses` 日记到 wiki 的循环是知识管理的反馈闭环

## 来源日记

- [[与AI相处之道系列01：从工具到认知伙伴]] — 用 AI 学习还是用 AI 偷懒，以及 PKC 自评
- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践文章
- [[2026-04-13-周一]] — 四层知识模型演进、五项高维度改进实施
- [[Graph-Engineering的三重含义]] — wikilink vault=80% GraphRAG 索引、实体消解从构造上解决、linter+eval 全球空白 gap
- [[Obsidian里的三种知识图谱]] — 与 Graph View、autograph 的分层对比，图谱现状数字与结构性局限
- [[PKC系列03：Huabu与知识库的研究工作台]] — 研究现场与研究简报、三点借鉴、Huabu 与 Codex 桌面端试跑

## 修改记录

- 2026-12-23 14:53｜人工（用户裁决，Claude Code 执行）｜新增关系 personal-knowledge-compiler `uses` context-engineering｜—｜同义词合并：personal-knowledge-compiler-workflow 是 04-13 引入方法类时照着复制出的同一件事，并入 personal-knowledge-compiler；它的 grounds llm-wiki 方向写反，已由 PKC implements llm-wiki 表达，不迁入｜校验 9ec58462
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜新增关系 personal-knowledge-compiler `uses` feedback-loop｜—｜新增关系 [[personal-knowledge-compiler]] `uses` [[feedback-loop]]：替代原反向边；由 feedback-loop-c03 支撑（2026-12-25 第三轮）｜校验 638a47d8
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[personal-knowledge-compiler]] `contrasts` [[notion-as-ai-layer]]｜—｜批准关系 [[personal-knowledge-compiler]] `contrasts` [[notion-as-ai-layer]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 638a47d8
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 personal-knowledge-compiler `contrasts` spatial-intelligence｜—｜退役关系 [[personal-knowledge-compiler]] `contrasts` [[spatial-intelligence]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 fd8f334a
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 personal-knowledge-compiler `contrasts` graphrag；去掉关系 personal-knowledge-compiler `contrasts` notion-as-ai-layer｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 9f9a583f
