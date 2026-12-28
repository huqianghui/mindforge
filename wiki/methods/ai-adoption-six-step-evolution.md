---
title: "AI Adoption Six-Step Evolution"
aliases:
  - "AI 工具采纳六步进化"
  - "AI Tool Adoption Ladder"
created: "2026-04-15"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - ai-adoption
  - workflow
  - developer-practice
method_type: "pipeline"
related_concepts:
  - "[[harness-engineering]]"
  - "[[one-person-team]]"
  - "[[ai-native-five-layer-pipeline]]"
related_methods:
  - "[[gsd-five-step-workflow]]"
---

# AI Adoption Six-Step Evolution（AI 工具采纳六步进化）

## 摘要

Mitchell Hashimoto（HashiCorp 联合创始人）从 AI 怀疑论者到重度用户的六步进化模型。核心洞见：AI 工具的价值不在于它能做什么，而在于你是否愿意投入足够时间去发现它的边界，然后在边界内让它为你工作。这是一个渐进式的认知迭代过程，每一步都建立在前一步的经验之上。

## 适用条件

- **前置依赖**：有一定编程经验，已接触过 AI coding 工具（如 Claude Code、GitHub Copilot）
- **适用场景**：希望系统性提升 AI 工具使用效率的开发者
- **不适用场景**：完全不编程的角色；纯研究/学术场景

## 步骤

### Step 1: 放弃聊天机器人，Agent 是关键

- **输入**：对 AI 工具的初步认知
- **操作**：从 ChatGPT 式问答切换到 Agent 式工作流（如 Claude Code、Cursor Agent）
- **输出**：理解 Agent 与聊天机器人的本质区别
- **判断标准**：能够让 Agent 自主完成一个完整的小任务（而非逐句提问）

### Step 2: 复现自己的工作（理解边界）

- **输入**：一个你已经完成的任务
- **操作**：让 Agent 重做你刚完成的工作，对比结果差异
- **输出**：对 Agent 能力边界的直觉认知
- **判断标准**：能清晰说出"这类任务 Agent 能做 / 这类不能"

### Step 3: 下班前启动 Agent（夜间推进）

- **输入**：明天要做的低风险任务
- **操作**：下班前给 Agent 布置任务，第二天早上 review 结果
- **输出**：异步 Agent 工作流
- **判断标准**：Agent 的夜间产出能直接用或只需少量修改

### Step 4: 把稳赢的任务外包出去（主动取舍）

- **输入**：任务列表中已知 Agent 能胜任的部分
- **操作**：主动将这些任务分配给 Agent，自己专注于 Agent 不擅长的高价值工作
- **输出**：人机分工明确的工作模式
- **判断标准**：个人时间更多花在创造性工作上

### Step 5: 工程化你的约束系统（一次纠错）

- **输入**：Agent 反复犯的错误模式
- **操作**：将纠正写入 CLAUDE.md / 规则文件，让 Agent 一次纠错永久生效
- **输出**：持续改善的 Agent 行为
- **判断标准**：同类错误不再重复出现

### Step 6: 让 Agent 永远在运行（持续优化）

- **输入**：成熟的约束系统 + 任务分类体系
- **操作**：Agent 作为持续运行的工作伙伴，不断扩展其任务范围
- **输出**：AI-augmented 开发者工作模式
- **判断标准**：Agent 使用已成为开发流程的自然组成部分

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| Step 4 与个人习惯冲突 | 可跳过或调整 | 部分开发者偏好亲力亲为，Step 4 的"外包"思路不一定适合所有人 |
| Agent 频繁出错 | 回到 Step 2 重新评估边界 | 可能高估了 Agent 能力，需要收窄任务范围 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-adoption-six-step-evolution-c01]] AI 工具采纳是渐进认知迭代，非一步到位（待验证 · active）
- [[ai-adoption-six-step-evolution-c02]] Step 4（稳赢任务外包）不一定适合所有人（待验证 · active）
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-04-15 — 个人 AI 工作流重构

- **应用场景**：根据 6 步模型审视自身 AI 工具使用现状
- **实际结果**：部分成功
- **偏差与调整**：Step 4 与个人习惯冲突（偏好亲力亲为），其余 5 步已基本实践
- **经验教训**：6 步模型是好的参考框架，但需要根据个人风格做取舍
- **置信度影响**：整体模型置信度维持 0.8，Step 4 单独降至 0.7
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[harness-engineering]] — `implements` 约束系统（Step 5）正是 Harness Engineering 的实践（候选）
- [[one-person-team]] — `produces` 走完六步进化后的工作形态就是 One Person Team

## 关联方法


## 来源

- [[2026-04-15-周三]] — 根据 Mitchell Hashimoto 文章重构日常工作模式
- [Mitchell Hashimoto: My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey) — 原文
- [从AI怀疑论者到重度用户：一位资深工程师的六步进化之路](https://news.qq.com/rain/a/20260206A04LU500) — 中文解读

## 修改记录

- 2026-12-23 14:50｜人工（用户裁决，Claude Code 执行）｜新增关系 ai-adoption-six-step-evolution `extends` ai-native-five-layer-pipeline；去掉关系 ai-adoption-six-step-evolution `extends` ai-native-pipeline｜—｜同义词合并：ai-native-pipeline 是 04-13 引入方法类时照着复制出的同一件事，并入方法节点 ai-native-five-layer-pipeline｜校验 c828e225
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 ai-adoption-six-step-evolution `extends` ai-native-five-layer-pipeline｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c012af0a
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-adoption-six-step-evolution `contrasts` gsd-five-step-workflow｜—｜改为候选 [[ai-adoption-six-step-evolution]] `contrasts` [[gsd-five-step-workflow]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 758c0c9b
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-adoption-six-step-evolution `grounds` one-person-team｜—｜改为候选 [[ai-adoption-six-step-evolution]] `grounds` [[one-person-team]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7549d6a3
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-adoption-six-step-evolution `implements` harness-engineering｜—｜改为候选 [[ai-adoption-six-step-evolution]] `implements` [[harness-engineering]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 45cb7acf
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜新增关系 ai-adoption-six-step-evolution `produces` one-person-team；去掉候选 ai-adoption-six-step-evolution `contrasts` gsd-five-step-workflow；去掉候选 ai-adoption-six-step-evolution `grounds` one-person-team｜—｜改类型 [[ai-adoption-six-step-evolution]] `grounds`→`produces` [[one-person-team]]；批准关系 [[ai-adoption-six-step-evolution]] `produces` [[one-person-team]]：用户裁决：路径与终点不是理论根基，改为 produces（2026-12-28 /evolve-wiki 逐条确认）；退役 [[ai-adoption-six-step-evolution]] `contrasts` [[gsd-five-step-workflow]]：不是二选一，用户判断层面不同：项目操作流程 vs 个人成长阶段，只是都叫 N 步（2026-12-28 /evolve-wiki 逐条确认）｜校验 a8acdaaf
