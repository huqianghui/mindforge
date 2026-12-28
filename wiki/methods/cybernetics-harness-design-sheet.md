---
title: "Cybernetics Harness Design Sheet"
aliases:
  - "控制论 Harness Design Sheet"
  - "Harness Design Sheet"
created: "2026-04-17"
updated: "2026-11-24"
tags:
  - wiki
  - method
  - cybernetics
  - harness-engineering
  - agent
  - design-tool
method_type: "quality-gate"
related_concepts:
  - "[[cybernetics-agent-design]]"
  - "[[regulation-first-design]]"
  - "[[harness-quality-gate]]"
related_methods:
  - "[[ai-native-five-layer-pipeline]]"
---

# Cybernetics Harness Design Sheet（控制论 Harness Design Sheet）

## 摘要

基于控制论五层设计维度，每次设计 Agent 时强制填写的检查表。确保设计者在写 prompt 或代码之前，先回答五个控制论核心问题：可能性空间是否定义？共轭变换是否设计？负反馈是否可计算？探索是否有逃逸机制？控制能力是否充分？

## 适用条件

- **前置依赖**：理解控制论五层概念（可能性空间、共轭变换、负反馈、探索、控制能力）
- **适用场景**：设计新的 Agent / Harness 系统时，作为设计前的必填检查表
- **不适用场景**：简单的单步 prompt 调用；已有成熟框架的微调

## 步骤

### Step 1: 定义可能性空间（Problem Framing）

- **输入**：业务需求或任务描述
- **操作**：明确 State（当前状态空间）、Action（可执行动作空间）、Goal（目标状态空间）
- **输出**：三元组定义（State / Action / Goal）
- **判断标准**：能否用一句话描述"Agent 从什么状态出发、能做什么、要达到什么目标"

### Step 2: 设计共轭变换（Representation Layer）

- **输入**：Step 1 的三元组
- **操作**：设计 L（世界→模型的编码方式）和 L⁻¹（模型→世界的解码方式）
- **输出**：编解码方案（text / JSON / embedding / AST 等）
- **判断标准**：变换是否保留了任务所需的关键信息？是否有信息损失导致 Agent "看不到"必要上下文？

### Step 3: 定义负反馈系统（Control Loop）

- **输入**：Step 1 的 Goal 定义
- **操作**：定义 error function（`error = goal - current_state`）、选择反馈粒度（binary / scalar / structured）、设定反馈频率
- **输出**：error 定义 + 反馈频率 + 收敛判断标准
- **判断标准**：error 是否可计算？反馈是否足够频繁以防 drift？

### Step 4: 设计探索机制（Exploration）

- **输入**：Step 3 的反馈系统
- **操作**：定义探索触发条件（连续 N 次失败？error 不再下降？）、探索方式（retry / branch / strategy shift）、逃逸策略
- **输出**：触发条件 + 探索方式 + 逃逸阈值
- **判断标准**：是否至少有一个 escape 机制？Agent 不会在死循环中无限重试？

### Step 5: 评估控制能力（Control Capacity）

- **输入**：Steps 1-4 的全部设计
- **操作**：检查 `控制能力 = 信息 × 工具 × 反馈 × 表示` 四个因子是否充分
- **输出**：四因子评估结果 + 是否可收敛的判断
- **判断标准**：如果任何因子严重不足，系统不可能收敛——需要在启动前补足

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| error 不可计算 | 暂停，重新定义 Goal | 没有 error function 就没有系统 |
| 共轭变换信息损失严重 | 换编码方式或增加信息通道 | 表示错误 > 推理错误 |
| 无逃逸机制 | 增加 strategy shift 触发条件 | 避免死循环 |
| 控制能力四因子某项为零 | 该项补足后再启动 | 任何因子为零则系统不可收敛 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[cybernetics-harness-design-sheet-c01]] 不建模可能性空间，不要写 Agent（待验证 · active）
- [[cybernetics-harness-design-sheet-c02]] 先设计 L（共轭变换），再写 prompt（待验证 · active）

**说明本页关联的 Claim**

- [[conjugate-transformation]] `grounds` 本页：[[cybernetics-harness-design-sheet-c02]]
<!-- CLAIMS:END -->

## 实践记录

<!-- 待首次实践后填写 -->
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2

## 关联概念

- [[cybernetics-agent-design]] — `implements` 本方法是控制论五层的实践落地工具
- [[harness-quality-gate]] — `contrasts` 质量门禁关注运行时检查，Design Sheet 关注设计时检查

## 关联方法


## 来源

- [[控制论与科学方法论]] — 第四节 Harness Design Sheet

## 修改记录

- 2026-12-23 14:51｜人工（用户裁决，Claude Code 执行）｜新增关系 cybernetics-harness-design-sheet `contrasts` harness-quality-gate；去掉关系 cybernetics-harness-design-sheet `contrasts` harness-five-dimension-quality-gate｜—｜同义词合并：harness-five-dimension-quality-gate 是 04-13 引入方法类时照着复制出的同一件事，并入 harness-quality-gate；它的 implements harness-engineering 是被名字带偏的错边，不迁入｜校验 8e4e7dc3
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 cybernetics-harness-design-sheet `contrasts` ai-native-five-layer-pipeline｜—｜改为候选 [[cybernetics-harness-design-sheet]] `contrasts` [[ai-native-five-layer-pipeline]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 6aa92b2c
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 cybernetics-harness-design-sheet `contrasts` regulation-first-design｜—｜改为候选 [[cybernetics-harness-design-sheet]] `contrasts` [[regulation-first-design]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 46d8efcc
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[cybernetics-harness-design-sheet]] `implements` [[cybernetics-agent-design]]｜—｜批准关系 [[cybernetics-harness-design-sheet]] `implements` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 46d8efcc
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 cybernetics-harness-design-sheet `contrasts` ai-native-five-layer-pipeline；去掉候选 cybernetics-harness-design-sheet `contrasts` regulation-first-design｜—｜退役 [[cybernetics-harness-design-sheet]] `contrasts` [[ai-native-five-layer-pipeline]]：不是二选一，用户判断层面不同：一个是软件交付流程分阶段，一个是单个 agent 设计检查表（2026-12-28 /evolve-wiki 逐条确认）；退役 [[cybernetics-harness-design-sheet]] `contrasts` [[regulation-first-design]]：不是二选一，用户判断层面不同：单个 agent vs 整个项目，可以叠用（2026-12-28 /evolve-wiki 逐条确认）｜校验 a581810e
