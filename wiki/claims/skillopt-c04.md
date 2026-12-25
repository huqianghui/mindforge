---
title: "代码骨架 = environment-agnostic 的六阶段主循环，接新任务只写 EnvAdapter"
id: skillopt-c04
tags:
  - wiki
  - claim
---

### Claim: 代码骨架 = environment-agnostic 的六阶段主循环，接新任务只写 EnvAdapter
- **ID**：skillopt-c04
- **关于**：[[skillopt]]、[[environment-agnostic]]
- **关于关系**：[[skillopt]] `implements` [[environment-agnostic]]
- **来源**：[[SkillOpt系列01：源码篇]]
- **首次出现**：2026-07-01
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-13｜支持｜[microsoft/SkillOpt](https://github.com/microsoft/SkillOpt)｜官方仓库
  - 推断｜2026-07-01｜支持｜[[SkillOpt系列01：源码篇]]
- **复核**：2026-12-13 确认——依据：上游 [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) main（2026-12-13 实查）：`skillopt/engine/trainer.py` 的 `ReflACTTrainer.train()` 按 `[1/6 ROLLOUT]`…`[6/6 EVALUATE]` 六阶段编排，经 `skillopt.envs.base.EnvAdapter` 回调；EnvAdapter 抽象方法仍是 `build_train_env` / `build_eval_env` / `rollout` / `get_task_types`；`skillopt.model` 分 `chat_optimizer` 与 `chat_target`；关闭 gate 时 force-accept 只替换 current_skill，slow update 注释写明“best_skill must remain”。原文核对的是 fork，本轮是上游官方仓库，置信度 0.85→0.9

> `engine/trainer.py:ReflACTTrainer.train()` 是唯一"发动机"，编排六阶段流水线（ROLLOUT→REFLECT→AGGREGATE→SELECT→UPDATE→EVALUATE），但**不认识任何 benchmark**——所有 rollout/reflect/数据加载通过 `EnvAdapter` 接口回调。想接新任务不改 trainer，只写一个 adapter（`build_train_env`/`build_eval_env`/`rollout`/`get_task_types` 四个 abstract 方法）。这与 agent-lightning "method-agnostic + 换算法只换槽位"同构，区别是这里换的是 **environment** 不是 algorithm。两类模型两条独立后端通道：`chat_optimizer()`（REFLECT/AGGREGATE/SELECT/SLOW_UPDATE/META/REWRITE）走 optimizer_model；`chat_target()`（ROLLOUT/EVALUATE 的 sel-rollout）走 target_model。三大 memory 代码落点各异：rejected-buffer 活在内存变量、slow-update 嵌入 skill 文档围栏、meta_skill 存独立 JSON。⚠️ force-accept 模式下 slow_update 只改 `current_skill` 不改 `best_skill`，所以最终产物可能不含 slow_update 内容——除非经 gated 验证真涨了分。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cffe45f6
- 2026-12-25 14:23｜/edge-claims｜关于 skillopt→skillopt、environment-agnostic；关于关系 （无）→skillopt `implements` environment-agnos…｜不变｜边 Claim 归位：代码骨架是 environment-agnostic 的六阶段主循环（2026-12-25 第三轮，用户确认准则）｜校验 d6b89112
