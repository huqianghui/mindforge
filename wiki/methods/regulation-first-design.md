---
title: "Regulation-First Design"
aliases:
  - "Regulation-First 设计"
  - "调节优先设计"
  - "Regulation Design Document"
created: "2026-11-24"
updated: "2026-11-24"
tags:
  - wiki
  - method
  - cybernetics
  - harness-engineering
  - vibe-coding
method_type: "workflow"
related_concepts:
  - "[[cybernetics-agent-design]]"
  - "[[requisite-variety]]"
  - "[[harness-engineering]]"
related_methods:
  - "[[cybernetics-harness-design-sheet]]"
---

# Regulation-First Design（调节优先设计）

## 摘要

用控制论的顺序设计 harness：先定义要维持稳定的被调节量（Regulated Variables），再识别把它拉偏的扰动、设计观测偏差的反馈通道、实现纠偏的调节器，最后才把这四步封装成 harness。传统做法是直接跳到"用什么框架、加什么 lint"，等于在没定义目标的情况下堆手段。

在 Vibe Coding 里，真正的被调节量只有两个：**需求对齐度**（系统做的就是用户要的）和**功能可见性**（用户能在界面上看到功能正确工作）。架构、模块划分、单元测试、端到端测试、CI 都是服务这两个目标的调节器。与 [[cybernetics-harness-design-sheet]] 的关系：那张表按控制论五层（可能性空间、共轭变换、负反馈、探索、控制能力）逐项检查一个 agent 的设计；本方法按调节回路的顺序组织一个项目的 harness，两者可以先后使用。

## 适用条件

- **前置依赖**：知道项目要交付的功能和关键界面
- **适用场景**：用 coding agent 推进的长期项目，尤其是"越改越乱""做出来不是我要的"已经出现时
- **不适用场景**：一次性脚本、没有用户可见行为的小任务

## 步骤

### Step 1: 定义被调节量

- **输入**：需求与关键界面
- **操作**：列出 3~5 个必须对齐的功能目标、关键 UI/UX 验收点
- **输出**：Regulated Variables 清单
- **判断标准**：清单里是用户能感知的结果，没有"代码质量""覆盖率"这类手段

### Step 2: 识别扰动

- **输入**：被调节量
- **操作**：列出模型理解偏差、技术复杂度、需求模糊区域等会把目标拉偏的来源
- **输出**：Disturbances 清单
- **判断标准**：每一项都说得出它会让哪个被调节量偏离

### Step 3: 设计反馈通道

- **输入**：扰动清单
- **操作**：自动化反馈（测试、lint、类型检查）与人工反馈（评审节点、验收时机）分开设计
- **输出**：Feedback Channels
- **判断标准**：每个被调节量至少有一条能发现偏差的通道

### Step 4: 实现调节器

- **输入**：反馈通道
- **操作**：按层放调节器——需求层（Spec、验收标准）、设计层（UI 稿、截图基线）、架构层（模块边界、API 契约）、实现层（测试集、CI）
- **输出**：Regulators
- **判断标准**：每类扰动都有一个专门对付它的调节器

### Step 5: 封装成 harness，按调节回路迭代

- **输入**：以上四步
- **操作**：每次迭代走一遍"设定目标 → agent 执行 → 观测反馈 → 计算偏差 → 改 prompt、补约束或人工介入"，直到偏差可接受；定期回顾并更新调节机制本身
- **输出**：可持续运转的 harness
- **判断标准**：失控时能按下面的诊断表定位是哪一环缺失

## 决策点

| 症状 | 可能的调节失败 | 修复方向 |
|------|---------------|---------|
| Agent 做的不是我要的 | 被调节量没有明确定义 | 补 Spec 与验收标准 |
| 功能做对了但 UI 不对 | 缺少视觉层反馈 | 加 UI 设计稿、截图对比 |
| 改一个地方坏了别处 | 缺少结构性调节器 | 加模块边界与回归测试 |
| 越改越乱 | 调节器多样性不足 | 增加调节机制的种类 |
| 约束本身过时了 | 缺少二阶调节 | 定期回顾、更新 harness |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[regulation-first-design-c01]] 代码质量不是被调节量而是调节器——把手段当目标，是工程里最常见的调节失败（待验证 · active）
- [[regulation-first-design-c02]] 很多"多智能体架构"本质上是多层调节层级——需求澄清和 UI 设计两层定义目标，架构、实现、运行时三层只是保护目标（待验证 · active）
- [[regulation-first-design-c03]] Agent 在某方面反复出错时，先问 harness 里有没有一个调节器专门对付这类扰动——没有就加一个，有但不够就增加它的多样性（待验证 · active）
- [[regulation-first-design-c04]] 长期项目里不只在调节代码，也在调节调节机制本身——Spec、测试策略、CLAUDE.md、架构约束都要随项目迭代，这是二阶调节（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[requisite-variety]]：[[regulation-first-design-c03]]
<!-- CLAIMS:END -->

## 实践记录

（来源文章是对多个 Claude Code 项目实践的归纳，未按本页步骤做过一次完整的从零应用记录。）

## 关联概念

- [[cybernetics-agent-design]] — `implements` 控制论 agent 设计在项目层面的操作方法
- [[requisite-variety]] — `uses` 第 4 步"每类扰动都有专门调节器"的定律依据
- [[harness-engineering]] — `implements` 用调节回路的顺序搭 harness：先定被调节量，再按回路搭

## 关联方法


## 来源

- [[Vibe-Coding系列13：控制论指导Harness-Engineering]] — Regulation-First 五步、两个被调节量、调节层级、扰动与调节器对照、二阶调节、启动清单与诊断表

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 regulation-first-design `implements` cybernetics-agent-design；去掉关系 regulation-first-design `part-of` cybernetics-agent-design｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 1e7a2f26
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 regulation-first-design `contrasts` cybernetics-harness-design-sheet｜—｜改为候选 [[regulation-first-design]] `contrasts` [[cybernetics-harness-design-sheet]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dc221ccc
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[regulation-first-design]] `implements` [[harness-engineering]]｜—｜批准关系 [[regulation-first-design]] `implements` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 dc221ccc
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 regulation-first-design `contrasts` cybernetics-harness-design-sheet｜—｜退役 [[regulation-first-design]] `contrasts` [[cybernetics-harness-design-sheet]]：不是二选一，用户判断层面不同：单个 agent vs 整个项目，可以叠用（2026-12-28 /evolve-wiki 逐条确认）｜校验 9f0f5711
