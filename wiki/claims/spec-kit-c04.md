---
title: "Active Feature 是隐式状态，并行靠 Worktree 隔离，不再等同于 Branch"
id: spec-kit-c04
tags:
  - wiki
  - claim
---

### Claim: Active Feature 是隐式状态，并行靠 Worktree 隔离，不再等同于 Branch
- **ID**：spec-kit-c04
- **关于**：[[spec-kit]]
- **来源**：[[Spec-Kit系列01：整体认识]]
- **首次出现**：2026-07-20
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-20｜支持｜[[Spec-Kit系列01：整体认识]]
  - 官方文档｜2026-12-28｜支持｜[spec-kit quickstart](https://github.com/github/spec-kit/blob/v1.5.1/docs/quickstart.md)｜active feature 记录在 .specify/feature.json，命令从它解析，不看当前 Git 分支
  - 官方文档｜2026-12-28｜支持｜[spec-kit spec-of-specs](https://github.com/github/spec-kit/blob/v1.5.1/docs/how-to/spec-of-specs.md)｜并行构建独立切片要用独立 worktree，让每次运行有隔离的 active-feature 状态
  - 官方文档｜2026-12-28｜限定｜[spec-kit github 扩展 README](https://github.com/github/spec-kit/blob/v1.5.1/extensions/github/README.md)｜taskstoissues 现在是可选的 github 扩展，specify init 不安装；分支管理由可选的 git 扩展负责
- **复核**：2026-12-28 修订——依据：[spec-kit quickstart](https://github.com/github/spec-kit/blob/v1.5.1/docs/quickstart.md)、[spec-kit spec-of-specs](https://github.com/github/spec-kit/blob/v1.5.1/docs/how-to/spec-of-specs.md)、[spec-kit github 扩展 README](https://github.com/github/spec-kit/blob/v1.5.1/extensions/github/README.md)

> **原论断**：Active Feature 是隐式状态，Feature=Branch=Worktree=Agent Session
>
> **修订说明（2026-12-28 修订）**：原来把 Feature、Branch、Worktree、Agent Session 画等号；当前版本里 feature 由 feature.json 决定、与分支解耦，只有 worktree 隔离有官方依据。
>
> 以下为原记录：
>
> spec-kit 用 `.specify/feature.json` 记录当前 active feature（可用环境变量 `SPECIFY_FEATURE_DIRECTORY` 覆盖），所有命令隐式作用于它，且按它解析、不看当前 Git 分支，只切分支不会换 feature——单 Agent 单 Feature 假设。要并行构建互相独立的切片，官方文档的做法是用独立 worktree，让每次运行有隔离的 active-feature 状态；编号 feature 分支由可选的 git 扩展提供，不再是 feature 的定义。taskstoissues 现在是可选的 github 扩展命令，能把 tasks.md 转成按依赖排序的 GitHub issues，"多 Agent 工作队列"是这一用法的推论，官方文档没有这样写。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ede8b9a7
- 2026-12-28 16:40｜/revalidate｜论断 Active Feature 是隐式状态，Feature=Branch=Wor…→Active Feature 是隐式状态，并行靠 Worktree 隔离，不再…；最近更新 2026-07-21→2026-12-28；复核 2026-11-07 待定——依据：本轮未核实 .specify/featur…→2026-12-28 修订——依据：[spec-kit quickstart]…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：`.specify/feature.json` 记录 active feature、命令隐式作用于它、并行要用 worktree 隔离，官方文档都有原句；但"Feature=Branch"已不成立——当前官方明说命令按 feature.json 解析、不看当前 Git 分支，git 分支是可选扩展；taskstoissues 也已从核心命令挪进可选的 github 扩展。｜校验 eb07204b
