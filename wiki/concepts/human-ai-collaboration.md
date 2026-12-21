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

### Claim: 人和 AI 组合起来，平均表现不如两者中单独更强的一方——人本来强于 AI 时组合加分，AI 本来强于人时组合减分；做有限选项的决策任务容易减分，做开放的创作任务更可能加分
- **ID**：human-ai-collaboration-c01
- **来源**：[[与AI相处之道三：AI时代的健脑房]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-13 核对一致——依据：Vaccaro 等，Nature Human Behaviour 2024《When combinations of humans and AI are useful: A systematic review and meta-analysis》摘要与结果节：组合平均 Hedges' g = −0.23（95% CI −0.39 ~ −0.07）；决策任务 g = −0.27（显著），创作任务 g = 0.19（未达显著）；"when humans outperformed AI alone, we found performance gains in the combination, but when AI outperformed humans alone, we found losses"；作者自述局限为可能的发表偏倚与研究设计差异 https://www.nature.com/articles/s41562-024-02024-1

> 这是元分析（系统综述），不是单个实验。对个人的含义：人和 AI 合作得好不好，很大程度上取决于人自己的底子；健脑房要练的就是这份底子（[[ai-skill-formation]]）。创作任务的增益方向为正但统计上不显著，不宜说成"创作任务一定加分"。

### Claim: 越信任 AI，投入的批判性思考越少；对自己越有把握，批判性思考越多——GenAI 把批判性思考的重心移到核对信息、整合回答和对任务负责上
- **ID**：human-ai-collaboration-c02
- **来源**：[[与AI相处之道三：AI时代的健脑房]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：实验论文
- **复核**：2026-12-13 核对一致——依据：Lee 等，CHI 2025《The Impact of Generative AI on Critical Thinking》摘要：调查 319 名知识工作者、936 个一手案例；"higher confidence in GenAI is associated with less critical thinking, while higher self-confidence is associated with more critical thinking" https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/ 。仅摘要，未读全文

> 自评调查，测的是相关不是因果。和上一条放在一起读：有底子的人才会去核对 AI，而"核对"恰恰是 GenAI 时代批判性思考的主要形态。

### Claim: 评价人机协作要同时看质量、成本和人的能力发展三项（认知经济学）——"人的能力发展"最容易被忽略，要隔一段时间换一道题测：在看 AI 建议之前，人能不能提出合理假设、选出最能分辨原因的验证、证据出来后愿不愿意改判
- **ID**：human-ai-collaboration-c03
- **来源**：[[与AI相处之道三：AI时代的健脑房]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论
- **复核**：2026-12-13 核对一致——依据：罗翀《AI 能力越强，人越不能退场》（微软亚洲研究院，2026-12-11）全文（Playwright 抓取，至参考文献结束）："评估这样的系统，需要同时关注三个维度：质量……成本……人的能力发展……这三个维度共同构成了认知经济学（Cognition Economics）的核心框架"；DPI Eval（Dynamic、Personalized、Interactive）"以'人 + AI + 任务'的完整系统为评估对象" https://mp.weixin.qq.com/s/e3-TWdjVNqkYgO1M1ZYp1w 。原文是研究方向的立场文章，不是实验结果

> 成本里人的那一半是时间和认知负担：读材料、纠错、返工。能力发展的关键是"延迟 + 换题"：能复述刚看过的报告测到的是记忆，换一个入口、换一套约束还能判断先查哪里才是能力。DPI 三维借过来：动态——任务做到一半证据变了，谁先发现、多快改方向；个性化——同样的工具，对赶交付的人和练归因的人分别带来了什么；交互——人的那次介入实际改变了哪个决定，而不是数聊了几轮。个人层面的计量办法见 [[judgment-ledger]]。

### Claim: 每一段工作先分清是在交付还是在训练——熟悉、容易验收的直接交给 AI 做到能验收；有实质取舍的我先给约束和初判、AI 找反例补证据、最后我拍板；想让自己长出来的那项能力才换成刻意练习
- **ID**：human-ai-collaboration-c04
- **来源**：[[与AI相处之道三：AI时代的健脑房]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 选哪种按四个量：对这个领域熟不熟、出错代价多大、结果好不好验证、这次想不想借它学会一件事。同一个项目里三种方式来回切换，例子分别是整理来源和写测试脚本、比较两个 Azure 架构、在陌生系统里做故障归因。与 [[generation-evaluation-separation]] 里"人做 reward model"的角色纪律是同一个问题的两面：那边管人怎么评，这边管人什么时候自己出手。

### Claim: AI 这一侧的成长是学会两件事——带条件的偏好（在哪个环节把决定权交还给人）和把纠错写成能验证的规则；纠错本身也是人的判断练习，要把"这里不对"说成一条 AI 能执行的规矩，人得先想清楚错在哪里
- **ID**：human-ai-collaboration-c05
- **来源**：[[与AI相处之道三：AI时代的健脑房]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **置信度**：0.5
- **状态**：active
- **证据类型**：实测经验

> 实例来自作者自己的 Claude Code 规则文件：比"我喜欢简洁"更有用的是"写文章之前先给配图初判、讨论后再做"这类带条件的规矩；很多条规则后面标着日期和当时的原话，因为都来自一次具体纠错（例如 AI 把立场文章转引的数字当成原始发现，于是有了"要下结论的论文必须读全文"）；放在按需读取的 Memory 里还被违反的，就提到每次都加载的 CLAUDE.md 里（层级与强制力见 [[claude-code-memory-system]]）。验证方式是看同类错误还会不会再犯，换模型后用真实任务再检验。研究侧的对应物：罗翀文中的 APTI 用日常场景识别协作偏好，以 Skill 和 Hook 在输入端改写每轮指令；[[skillopt]] 把技能当可训练的说明书，修改必须过独立验证集才采纳。

## 冲突与演进

- 2026-12-13：/extract-knowledge 建伞形页。"与 AI 相处之道"系列一~三、AI Native 团队、FDE 等文章都围绕人机协作展开，wiki 一直没有上层页（structural-gaps 第 1 节只露出体裁类 tag `reflection`，不作为页名）。本页放组合效应、评价框架和双向成长；人这一侧的能力训练放子页 [[ai-skill-formation]]。认知经济学、DPI Eval 目前只有一篇文章引用，作为本页 Claim 收入，不单独建页。

## 关联概念

- [[ai-skill-formation]] — `part-of` 子项：人这一侧的能力会不会在协作中流失、怎么练
- [[critical-thinking]] — `uses` 人的判断底子：组合加分还是减分取决于它
- [[skillopt]] — `uses` AI 这一侧把纠错变成能验证的技能改动
- [[claude-code-memory-system]] — `uses` 偏好与规则放在哪一层、强制力多大
- [[generation-evaluation-separation]] — `contrasts` 那边管人怎么评 AI 的输出，这边管人什么时候自己先出手

## 关联方法

- [[judgment-ledger]] — `uses` 个人层面计量"人的能力发展"：看结果前写预测、按类型统计命中率

## 来源日记

- [[与AI相处之道三：AI时代的健脑房]] — 组合效应与批判性思考两项研究、认知经济学三维与 DPI、交付与训练、教练也在成长
- [[与AI相处之道：从工具到认知伙伴]] — 用 AI 学习还是用 AI 偷懒（相关 Claim 在 [[personal-knowledge-compiler]]）
- [[与AI相处之道二：内容工程师]] — 人做 reward model 的角色纪律（相关 Claim 在 [[generation-evaluation-separation]]）
