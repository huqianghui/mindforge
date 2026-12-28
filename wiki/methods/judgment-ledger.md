---
title: "Judgment Ledger"
aliases:
  - "判断账本"
  - "预测与改判记录"
created: "2026-12-13"
updated: "2026-12-13"
tags:
  - wiki
  - method
  - pkc
  - human-ai-collaboration
  - calibration
method_type: "workflow"
related_concepts:
  - "[[ai-skill-formation]]"
  - "[[human-ai-collaboration]]"
  - "[[confidence-calibration]]"
  - "[[critical-thinking]]"
related_methods:
  - "[[personal-knowledge-compiler]]"
---

# Judgment Ledger（判断账本）

## 摘要

wiki 里的 Claim 衡量的是知识库对不对，衡量不了另一件事：用 Agent 久了，我自己的判断有没有变好。判断账本给重要问题记两条——看 Agent 结果之前的预测（答案、几成把握、打算先查哪里、为什么），和最后改判或确认的证据（是哪一条、靠文档和 Agent 定下来的，还是必须亲自部署运行才定得下来）——再按问题类型攒一个季度，看三个数：预测命中率、首查命中率、下场比例。

它要回答的是一句话：**我的判断在哪类问题上变准了，又在哪类问题上仍然需要亲自下到实现和运行现场。** 前者可以更多交给 Agent、只审结论；后者不能因为 Agent 给了流畅的答案就跳过实测。账本记的是"我怎么判断"，不进 wiki 的 Claim（Claim 记的是世界是什么样），回看时按类型汇总。

## 适用条件

- **前置依赖**：有一个固定放预测的位置（研究画布上的一块 Frame、研究简报里单独的两栏），保证预测能在看结果之前写下
- **适用场景**：值得深究、会跨几天、答案不显然的技术问题，尤其是架构取舍和运行时行为
- **不适用场景**：查一个事实就能定的小问题；纯交付、不打算借它练判断的工作（见 [[human-ai-collaboration]]"先分清交付还是训练"）

## 步骤

### Step 1: 看结果前写预测

- **输入**：一个值得深究的问题
- **操作**：在让 Agent 动手之前写下：我认为答案是什么、有几成把握、打算先查哪里、为什么先查那里
- **输出**：一条带时间的预测
- **判断标准**：写在看到任何 Agent 结果之前；事后补的不算

### Step 2: 打问题类型标签

- **输入**：预测
- **操作**：按证据从哪里来分五类——文档能回答的事实、版本与配置的适用边界、运行时行为（超时、重连、限流）、性能数字、架构取舍
- **输出**：带类型的预测
- **判断标准**：一个问题只打一个主类型

### Step 3: 记改判

- **输入**：研究结束时的结论
- **操作**：记下是哪条证据改变或确认了看法；第一步选的验证是不是最后起决定作用的那条；这个问题是靠文档和 Agent 的结果定的，还是必须亲自部署运行才定得下来
- **输出**：一条改判记录
- **判断标准**：能回答"如果当时我判断错了，最早是哪条证据该让我看出来"

### Step 4: 按类型季度汇总

- **输入**：一个季度的预测与改判
- **操作**：每类算三个数——预测命中率（预测方向与最终结论一致的比例）、首查命中率（第一步选的验证就是决定性证据的比例）、下场比例（必须亲自部署运行才定得下来的比例）
- **输出**：各类型的三项指标与变化方向
- **判断标准**：一个季度不到五条的类型只看方向、不下结论

### Step 5: 换场景复测

- **输入**：某类问题的指标
- **操作**：隔一段时间，同一类问题换一个入口、换一套约束再考一次（如从一个网关的超时换到另一个网关的长连接），看首查命中率还在不在
- **输出**：迁移后的命中率
- **判断标准**：只在原题上准，测到的是记忆，不是能力

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 某类问题两个命中率在升、下场比例在降 | 这类问题更多交给 Agent，我只审结论 | 判断在这类问题上已经立得住 |
| 某类问题下场比例一直高（如运行时行为） | 不因 Agent 答案流畅就跳过实测 | 文档和 Agent 定不下来的就是要下场的 |
| 一个季度不到五条 | 只看方向 | 样本太少，比例没有意义 |
| 只在原题上命中、换场景就掉 | 不算能力提升，继续在这类问题上练 | 测到的是记忆 |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[judgment-ledger-c01]] 判断账本用三个数衡量人的判断——预测命中率看直觉靠不靠得住，首查命中率看知不知道先查哪里（最接近架构能力），下场比例看哪类问题还不能交给文档和 Agent（待验证 · active）
- [[judgment-ledger-c02]] 账本要防自我安慰，靠三条规矩——预测必须在看结果之前写下，样本少只看方向，隔一段时间换场景再考一次（待验证 · active）
- [[judgment-ledger-c03]] 账本记的是"我怎么判断"，不进 wiki 的 Claim——Claim 记世界是什么样，两者分开存、分开回看（待验证 · active）
<!-- CLAIMS:END -->

## 实践记录

### Practice: 2026-12-11 — AGC 长 SSE 连接问题的研究画布

- **应用场景**：在 Huabu 里让 GitHub Copilot 按指令搭 AGC SSE 研究画布，五个 Frame 从左到右是问题、看结果前的预测、已有证据、待验证分支、候选结论
- **实际结果**：部分成功——预测栏的位置搭起来了，问题类型为"运行时行为"；结论还没出，改判记录与汇总尚无数据
- **偏差与调整**：这次只搭了结构，预测栏的内容与"是否先于结果"文章没有记录
- **经验教训**：账本的位置可以直接放在研究画布里，和证据、分支并排
- **置信度影响**：暂不调整，等第一条改判记录

## 关联概念

- [[personal-knowledge-compiler]] — `part-of` 研究阶段的一部分：预测与改判两栏随研究简报单独保存
- [[confidence-calibration]] — `uses` 记几成把握、按类型看命中率，是把校准的思路用在自己的判断上
- [[critical-thinking]] — `uses` 预测—取证—改判对应六层思考里的推演与反思


## 来源

- [[PKC系列03：Huabu与知识库的研究工作台]] — 判断账本的设计：两条记录、五类问题、三个指标、三条规矩
- [[与AI相处之道系列03：AI时代的健脑房]] — 作为健脑房"能计量"一条的器械

## 修改记录

- 2026-12-23 14:53｜人工（用户裁决，Claude Code 执行）｜新增关系 judgment-ledger `part-of` personal-knowledge-compiler；去掉关系 judgment-ledger `part-of` personal-knowledge-compiler-workflow｜—｜同义词合并：personal-knowledge-compiler-workflow 是 04-13 引入方法类时照着复制出的同一件事，并入 personal-knowledge-compiler；它的 grounds llm-wiki 方向写反，已由 PKC implements llm-wiki 表达，不迁入｜校验 946b65bd
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 judgment-ledger `part-of` personal-knowledge-compiler｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 946b65bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[judgment-ledger]] `addresses` [[ai-skill-formation]]｜—｜批准关系 [[judgment-ledger]] `addresses` [[ai-skill-formation]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 946b65bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[judgment-ledger]] `uses` [[confidence-calibration]]｜—｜批准关系 [[judgment-ledger]] `uses` [[confidence-calibration]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 946b65bd
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[judgment-ledger]] `uses` [[critical-thinking]]｜—｜批准关系 [[judgment-ledger]] `uses` [[critical-thinking]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 946b65bd
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 judgment-ledger `addresses` ai-skill-formation｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 cecbdb33
