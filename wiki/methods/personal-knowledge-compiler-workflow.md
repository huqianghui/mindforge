---
title: "Personal Knowledge Compiler Workflow"
aliases:
  - "个人知识编译工作流"
  - "PKC Workflow"
created: "2026-04-13"
updated: "2026-12-13"
tags:
  - wiki
  - method
  - knowledge-management
  - obsidian
  - llm-wiki
method_type: "workflow"
related_concepts:
  - "[[personal-knowledge-compiler]]"
  - "[[llm-wiki]]"
  - "[[context-engineering]]"
related_methods:
  - "[[judgment-ledger]]"
---

# Personal Knowledge Compiler Workflow（个人知识编译工作流）

## 摘要

个人知识编译工作流（PKC Workflow）将日记/笔记/文章通过 LLM 编译为结构化知识库。核心问题是**日记按时间线写但按主题消费**——线性增长没有网络效应，大多笔记"写后即沉"。工作流的核心是让 LLM 充当知识维护者（像 Wikipedia 编辑），定期从日记中提取概念和论断，编译为可复用的 wiki 概念页。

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

### Claim: 日记存在写入与消费的结构错配
- **ID**：personal-knowledge-compiler-workflow-c01
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 日记按时间线写但按主题消费，线性增长没有网络效应，大多笔记"写后即沉"。

### Claim: LLM Wiki 模型——LLM 是维护者不是问答者
- **ID**：personal-knowledge-compiler-workflow-c02
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 LLM Wiki（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> "RAG = search, LLM Wiki = writing a book"。Karpathy 模型。

### Claim: wiki 管住了"知道什么"，"正在查什么"没有地方放——研究现场不进 wiki，研究结果用一份可审阅的 Markdown 简报回到 Claim 流程：Agent 提议，我决定，写入只走一条路
- **ID**：personal-knowledge-compiler-workflow-c03
- **来源**：[[PKC系列03：Huabu与知识库的研究工作台]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 简单问题（一个事实、一份 README、一次核对）走"发现差距 → 更新 Claim"已经走通，如 12-07 差距报告指出 GraphRAG 仓库进入维护模式，12-09 对照 README 复核写进复核记录。证据分三种（文档写了什么、实验观察到什么、方案里能承诺什么）、要跨几天、会分出几个方向的问题，研究过程需要单独的地方：wiki 的图谱是全局的、位置不表达意思，研究画布围绕一个问题、位置有意思但没有置信度、用完就散，一个负责发现和沉淀，一个负责中间的研究。简报字段：差距主题和原 Claim、要回答的问题、证据（来源、版本或日期、支持 / 限制 / 反例）、候选结论、适用条件、仍待验证；预测与改判两栏单独存（[[judgment-ledger]]）。2026-12-11 试跑时，Codex 桌面端读 Huabu 的 Space 目录后按五项写出了研究简报（见实践记录）。

### Claim: 研究现场借三点——从差距切出一小块图开工（上下文边界清楚胜过多）、证据和结论并排并标出"支持 / 限制适用范围 / 仍待验证"、Agent 查到的东西回到对应位置而不是堆在对话末尾
- **ID**：personal-knowledge-compiler-workflow-c04
- **来源**：[[PKC系列03：Huabu与知识库的研究工作台]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 选一个待验证的 Claim，带上相关的 wiki 节点、原始来源和反例，再给一个明确的问题（"这条结论适用于哪个版本和配置？"）：全图负责发现关联，小范围材料负责让一次核查有边界，这和 Huabu 让 Agent 从所在 Frame 出发理解任务是一个道理（空间上下文见 [[context-engineering]]）。复核时直接看证据和判断之间的连线，几天后接着做也不用从头回忆。

## 实践记录

<!-- 在实际项目中应用此方法后，记录结果反馈 -->

### Practice: 2026-12-11 — Huabu 研究现场与 Codex 桌面端的文件往返

- **应用场景**：AGC 长 SSE 连接是否会被网关默认超时切断（运行时行为类开放问题），在本地 Huabu 里分别接 GitHub Copilot 与 Codex 搭研究画布，再用 Codex 桌面端把 Space 当普通文件夹读写
- **实际结果**：部分成功——Copilot 按指令搭出五个 Frame、八张 Note、四条带标签连线，17 处改动进审查卡片；Codex 桌面端 25 秒列对 5 个 Frame、9 张 Note、5 条连线，在分支正文末尾加一行，并按原论断、拟议改动、来源、适用条件、仍待验证五项写出研究简报，回到 Huabu 刷新可见，`space.json` 未被改动
- **偏差与调整**：从源码安装时 pnpm 自动切换版本签名校验失败，在项目 `.npmrc` 关掉版本切换才装上；Huabu 里发起的 Codex 会话在桌面端 Recents 不显示，没法跨端接着聊，改为走文件层往返
- **经验教训**：研究现场（画布）和简报写作（桌面端 Agent）通过文件夹就能分工，"从差距生成研究简报"可以先手工跑起来；布局和选区能否少交代上下文、第二天能否更快接上，还没测
- **置信度影响**：研究简报回到 Claim 流程那条有了第一次试跑，保持 0.6，等基线对照后再调

- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[personal-knowledge-compiler]] — `implements` 此方法的概念定义页
- [[llm-wiki]] — `grounds` LLM Wiki 是此工作流的理论基础
- [[context-engineering]] — `uses` 研究现场按一小块图给 Agent 上下文，边界清楚胜过多

## 关联方法

- [[judgment-ledger]] — `part-of` 子项：研究阶段单独保存的预测与改判记录

## 来源

- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践文章
- [[PKC系列03：Huabu与知识库的研究工作台]] — 研究现场与研究简报、三点借鉴、Huabu 与 Codex 桌面端试跑
