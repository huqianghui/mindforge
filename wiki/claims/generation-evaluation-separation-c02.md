---
title: "Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的\"proposer 生成、评估集打分\"是同一分离"
id: generation-evaluation-separation-c02
tags:
  - wiki
  - claim
---

### Claim: Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的"proposer 生成、评估集打分"是同一分离
- **ID**：generation-evaluation-separation-c02
- **关于**：[[generation-evaluation-separation]]、[[agent-harness]]、[[meta-harness]]
- **关于关系**：[[meta-harness]] `implements` [[generation-evaluation-separation]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 第三方文章｜2026-11-24｜支持｜[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)
  - 实验论文｜2026-11-24｜支持｜[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)｜论文原文；阅读笔记见来源
  - 推断｜2026-04-16｜支持｜[[2026-04-16-Meta-Harness]]
- **复核**：2026-11-24 降级——依据：[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)（Böckeler：Guides 是前馈控制、行动前引导，Sensors 是反馈控制、行动后观察并帮 agent 自我纠正，分 computational 与 inferential 两类）；[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) 全文（无 Guides / Sensors 分类，正文没有 sensor 一词；方法是 agentic proposer 读历史候选的代码、分数与轨迹后提出新 harness，再在评估任务上打分）。原 Claim 把出处写成了论文，论文笔记 [[2026-04-16-Meta-Harness]] 本身的署名是对的

> Guides / Sensors 这套分法出自 Martin Fowler 网站上 Böckeler 的 harness engineering 文章，不是 Meta-Harness 论文：Guides 是前馈控制（AGENTS.md、Skills、初始化脚本，在 agent 行动前提高一次做对的概率），Sensors 是反馈控制（lint、结构测试、LLM-as-judge 审查，在行动后检测并让 agent 自我纠正）。和分离原则对得上的只有 Sensors 一侧——它是独立于生成的检测，其中 computational sensors（测试、linter）完全不依赖生成模型的判断；Guides 管的是生成本身，不是评估。Meta-Harness 论文自己体现分离的地方在外循环：proposer（Claude Code）提出候选 harness，打分来自在评估任务上的实际运行，不是 proposer 的自评。（2026-11-24 降级：原记录写作"Meta-Harness 论文将 Harness 组件分为 Guides 和 Sensors，两者独立作用于模型——这是生成-评估分离的精确工程表述"，出处与"两者都是分离"两点都不准确。）

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 第三方文章/支持、实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b3f97b6d
