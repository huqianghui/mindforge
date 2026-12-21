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
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)（"Separating the agent doing the work from the agent judging it proves to be a strong lever"，generator 与 evaluator 两个 agent）；[Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)（PR 由其他 agent 评审、循环到所有 agent reviewer 满意，评审几乎全部 agent-to-agent）；[Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177)（DeepMind Aletheia：Generator、Verifier、Reviser 三个子 agent，直到 Verifier 通过）。三家原文都核到；"独立演化"是根据时间线与各自叙述做的推断，没有一手证据证明互不参考，置信度不升

> OpenAI、Anthropic、Google DeepMind 在 2026 年初独立演化出同一套设计范式——生成与评估必须分离。这不是巧合而是行业共识，来自各自在长时任务中的实践教训。三家的分离形态不完全相同：Anthropic 是独立的 evaluator agent，OpenAI 是 agent 之间互相评审 PR，DeepMind 是 Generator / Verifier / Reviser 循环。
