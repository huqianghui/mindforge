---
title: "environment-agnostic 是 method-agnostic 的环境侧孪生"
id: method-agnostic-c06
tags:
  - wiki
  - claim
---

### Claim: environment-agnostic 是 method-agnostic 的环境侧孪生
- **ID**：method-agnostic-c06
- **关于**：[[method-agnostic]]、[[environment-agnostic]]
- **关于关系**：[[method-agnostic]] `contrasts` [[environment-agnostic]]；[[environment-agnostic]] `contrasts` [[method-agnostic]]
- **来源**：[[skillopt]]
- **首次出现**：2026-07
- **最近更新**：2026-07-02
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：environment-agnostic SkillOpt

> SkillOpt 的 `ReflACTTrainer.train()` 编排六阶段流水线，但不认识任何 benchmark——所有 rollout/数据加载通过 `EnvAdapter` 接口回调。接新任务不改 trainer，只写一个 adapter。这与 agent-lightning "换算法只换槽位"同构，区别是这里换的是 **environment** 不是 algorithm。两者共同揭示：把"什么会变"隔离进一个契约层，是让框架长期可扩展的通用手法。
