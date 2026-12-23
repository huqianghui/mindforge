---
title: "VERL = Volcano Engine RL，ByteDance Seed Team 发起、HybridFlow 的开源实现"
id: verl-c01
tags:
  - wiki
  - claim
---

### Claim: VERL = Volcano Engine RL，ByteDance Seed Team 发起、HybridFlow 的开源实现
- **ID**：verl-c01
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列07：强化学习与VERL入门]]
- **首次出现**：2026-06-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/verl-project/verl](https://github.com/verl-project/verl)｜官方仓库
  - 推断｜2026-06-29｜支持｜[[Agent-Lightning系列07：强化学习与VERL入门]]
- **复核**：2026-11-07 修订——依据：依据：verl README 标题 'verl/HybridFlow'，'2026/01 verl has been migrated to the verl-project' https://github.com/verl-project/verl

> **修订说明（2026-11-07 修订）**：仓库已从 volcengine/verl 迁至 verl-project/verl（2026-01）；最新已到 v0.9.x；HybridFlow 血缘与命名不变
>
> 以下为原记录：
> 命名拆解为 VE + RL：VE = Volcano Engine（字节跳动对外云服务品牌火山引擎），RL = Reinforcement Learning，把品牌名整体前置（同 AWS SageMaker / Azure ML 命名逻辑）故缩写为 VERL 而非 VRL。出身需区分研发团队与项目归属：最初由 ByteDance Seed Team 发起，后以 Volcano Engine 品牌开源、社区维护（官方 README："verl is a RL training library initiated by ByteDance Seed team and maintained by the verl community"）。技术血缘上 VERL 是论文 HybridFlow 的开源实现，其"单控制器 + 多控制器"混合编排正是该论文核心设计的落地。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a76a8c1b
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 630e28d7
