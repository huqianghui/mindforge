---
title: "Human-AI Collaboration"
created: "2026-12-13"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - human-ai-collaboration
  - cognition
  - reflection
aliases:
  - "人机协作"
  - "人机共生"
  - "与 AI 相处"
  - "Human-AI Symbiosis"
related:
  - "[[ai-skill-formation]]"
  - "[[critical-thinking]]"
  - "[[skillopt]]"
  - "[[generation-evaluation-separation]]"
  - "[[judgment-ledger]]"
---

# Human-AI Collaboration（人机协作）

## 摘要

人机协作讨论的不是"AI 能替人做多少"，而是人和 AI 怎样配合，才能做得比任何一方单独更好，同时人自己的能力不在协作中流失。证据显示这并不会自然发生：人和 AI 组合起来，平均表现反而不如两者中单独更强的一方；人越信任 AI，投入的批判性思考越少。组合是加分还是减分，很大程度取决于人自己的底子和任务类型。

因此评价一套人机协作不能只看任务做得快不快。微软亚洲研究院提出的认知经济学（Cognition Economics）要同时看三项：质量、成本（算力，加上人的时间与认知负担）和人的能力发展。落到个人做法上有两条线：一条是人这边——分清一段工作是在交付还是在训练，让 AI 当教练、不当代练（展开在 [[ai-skill-formation]]）；另一条是 AI 这边——从人的纠错里学会什么时候把决定权交还给人，并把纠错写成能验证的规则。两条线是同一个来回：教会 AI 怎么带自己，也逼着人把自己的判断说清楚。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[human-ai-collaboration-c01]] 人和 AI 组合起来，平均表现不如两者中单独更强的一方——人本来强于 AI 时组合加分，AI 本来强于人时组合减分；做有限选项的决策任务容易减分，做开放的创作任务更可能加分（待验证 · active）
- [[human-ai-collaboration-c02]] 越信任 AI，投入的批判性思考越少；对自己越有把握，批判性思考越多——GenAI 把批判性思考的重心移到核对信息、整合回答和对任务负责上（可用 · active）
- [[human-ai-collaboration-c03]] 评价人机协作要同时看质量、成本和人的能力发展三项（认知经济学）——"人的能力发展"最容易被忽略，要隔一段时间换一道题测：在看 AI 建议之前，人能不能提出合理假设、选出最能分辨原因的验证、证据出来后愿不愿意改判（待验证 · active）
- [[human-ai-collaboration-c04]] 每一段工作先分清是在交付还是在训练——熟悉、容易验收的直接交给 AI 做到能验收；有实质取舍的我先给约束和初判、AI 找反例补证据、最后我拍板；想让自己长出来的那项能力才换成刻意练习（待验证 · active）
- [[human-ai-collaboration-c05]] AI 这一侧的成长是学会两件事——带条件的偏好（在哪个环节把决定权交还给人）和把纠错写成能验证的规则；纠错本身也是人的判断练习，要把"这里不对"说成一条 AI 能执行的规矩，人得先想清楚错在哪里（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[critical-thinking]]：[[human-ai-collaboration-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-13：/extract-knowledge 建伞形页。"与 AI 相处之道"系列一~三、AI Native 团队、FDE 等文章都围绕人机协作展开，wiki 一直没有上层页（structural-gaps 第 1 节只露出体裁类 tag `reflection`，不作为页名）。本页放组合效应、评价框架和双向成长；人这一侧的能力训练放子页 [[ai-skill-formation]]。认知经济学、DPI Eval 目前只有一篇文章引用，作为本页 Claim 收入，不单独建页。

## 关联概念

- [[critical-thinking]] — `uses` 人的判断底子：组合加分还是减分取决于它
- [[skillopt]] — `uses` AI 这一侧把纠错变成能验证的技能改动（候选）
- [[generation-evaluation-separation]] — `contrasts` 那边管人怎么评 AI 的输出，这边管人什么时候自己先出手（候选）

## 关联方法

- [[judgment-ledger]] — `uses` 个人层面计量"人的能力发展"：看结果前写预测、按类型统计命中率

## 来源日记

- [[与AI相处之道系列03：AI时代的健脑房]] — 组合效应与批判性思考两项研究、认知经济学三维与 DPI、交付与训练、教练也在成长
- [[与AI相处之道系列01：从工具到认知伙伴]] — 用 AI 学习还是用 AI 偷懒（相关 Claim 在 [[personal-knowledge-compiler]]）
- [[与AI相处之道系列02：内容工程师]] — 人做 reward model 的角色纪律（相关 Claim 在 [[generation-evaluation-separation]]）

## 修改记录

- 2026-12-25 14:43｜人工（/edge-claims 确认）｜改回候选 human-ai-collaboration `contrasts` generation-evaluation-separation｜—｜改为候选 [[human-ai-collaboration]] `contrasts` [[generation-evaluation-separation]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 7e63d127
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜改回候选 human-ai-collaboration `uses` claude-code-memory-system｜—｜改为候选 [[human-ai-collaboration]] `uses` [[claude-code-memory-system]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d0897d9b
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜批准关系 [[human-ai-collaboration]] `uses` [[judgment-ledger]]｜—｜批准关系 [[human-ai-collaboration]] `uses` [[judgment-ledger]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d0897d9b
- 2026-12-25 14:43｜人工（/edge-claims 确认）｜改回候选 human-ai-collaboration `uses` skillopt｜—｜改为候选 [[human-ai-collaboration]] `uses` [[skillopt]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 a6579438
- 2026-12-28 11:07｜人工（/edge-claims 确认）｜去掉候选 human-ai-collaboration `uses` claude-code-memory-system｜—｜退役 [[human-ai-collaboration]] `uses` [[claude-code-memory-system]]：用户判断层面不同：伞形话题 vs 具体产品机制（2026-12-28 /evolve-wiki 逐条确认）｜校验 85ebd4dd
