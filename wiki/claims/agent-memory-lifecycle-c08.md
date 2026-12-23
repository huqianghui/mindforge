---
title: "后台自我整理的范围和成本由上游的记忆范围决定——组织开 Dreaming 即覆盖 Repository access 圈定的全部仓库，按运行次数计费、空跑也算"
id: agent-memory-lifecycle-c08
tags:
  - wiki
  - claim
---

### Claim: 后台自我整理的范围和成本由上游的记忆范围决定——组织开 Dreaming 即覆盖 Repository access 圈定的全部仓库，按运行次数计费、空跑也算
- **ID**：agent-memory-lifecycle-c08
- **关于**：[[agent-memory-lifecycle]]
- **来源**：[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]
- **首次出现**：2026-11-06
- **最近更新**：2026-11-07
- **最近核实**：2026-11-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-06｜支持｜[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]
  - 官方文档｜2026-11-06｜支持｜[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)

> 组织层没有"给某个人开 Dreaming"的选项，开启的范围就是 Memory 的 Repository access 里选中的全部仓库；每次运行扣 AI credits，包括没有产生改动、处理不活跃仓库的运行，用量提醒不拦截用量。运行由平台排期，不能手动触发，计划、提示词和模型都不可改，结果在 Copilot app 的 Automations → Dreaming 里看。实际做法是先收窄记忆范围再开整理：先在少量自有仓库开仓库级 Dreaming，把它开的 PR 当普通代码评审看，看过几轮结果再按仓库清单逐步放开组织级开关。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 43ecd81c
