---
title: "接新任务只写 EnvAdapter——trainer 零修改零 fork，所有框架要客户提供的东西本质相同：数据、执行、打分"
id: environment-agnostic-c01
tags:
  - wiki
  - claim
---

### Claim: 接新任务只写 EnvAdapter——trainer 零修改零 fork，所有框架要客户提供的东西本质相同：数据、执行、打分
- **ID**：environment-agnostic-c01
- **关于**：[[environment-agnostic]]
- **来源**：[[SkillOpt系列01：源码篇]]、[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-15
- **置信度**：0.85
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：EnvAdapter environment-agnostic

> trainer 是唯一"发动机"（编排 ROLLOUT→REFLECT→AGGREGATE→SELECT→UPDATE→EVALUATE 六阶段），但所有 rollout/reflect/数据加载通过 `EnvAdapter` 接口回调——想接新任务不改 trainer，只写 adapter。video2frames 移植实证：`train.py` 薄到只有两行有效逻辑（`_ENV_REGISTRY["video2frames"] = Video2FramesAdapter` 注册 + `main()` 委托），是组合根模式（同 pytest 插件、Django app），换来上游 trainer 零修改零 fork——断点续跑、gate、token 记账全部白拿。更深一层：**两个框架（agent-lightning / SkillOpt）要客户提供的东西本质相同**——数据（任务长什么样）、执行（skill + 任务怎么变成模型输出）、打分（输出好不好），差别只在插槽的形状。按设计含金量排序：reward 设计（唯一需要"设计"的部分）→ 目标调用（机械）→ 数据接入（纯机械）→ 胶水（近乎模板）——前三项就是业务本身，没有框架能替你写。
