---
title: "三家公司独立演化出同一个分离原则"
id: generation-evaluation-separation-c01
tags:
  - wiki
  - claim
---

### Claim: 三家公司独立演化出同一个分离原则
- **ID**：generation-evaluation-separation-c01
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]]
- **首次出现**：2026-04-02
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)｜厂商官方
  - 官方文档｜2026-11-24｜支持｜[Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)｜厂商官方
  - 实验论文｜2026-11-24｜支持｜[Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177)｜待确认是否读过全文
  - 推断｜2026-04-02｜支持｜[[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]]
- **复核**：2026-11-24 确认——依据：[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)（"Separating the agent doing the work from the agent judging it proves to be a strong lever"，generator 与 evaluator 两个 agent）；[Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)（PR 由其他 agent 评审、循环到所有 agent reviewer 满意，评审几乎全部 agent-to-agent）；[Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177)（DeepMind Aletheia：Generator、Verifier、Reviser 三个子 agent，直到 Verifier 通过）。三家原文都核到；"独立演化"是根据时间线与各自叙述做的推断，没有一手证据证明互不参考，置信度不升

> OpenAI、Anthropic、Google DeepMind 在 2026 年初独立演化出同一套设计范式——生成与评估必须分离。这不是巧合而是行业共识，来自各自在长时任务中的实践教训。三家的分离形态不完全相同：Anthropic 是独立的 evaluator agent，OpenAI 是 agent 之间互相评审 PR，DeepMind 是 Generator / Verifier / Reviser 循环。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8b6cefbe
