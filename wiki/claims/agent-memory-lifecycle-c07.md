---
title: "离线整理的回滚是不对称的——记忆与 review 指引直接改、只有 instructions / skills 走 PR；关掉不撤销已做的改动"
id: agent-memory-lifecycle-c07
tags:
  - wiki
  - claim
---

### Claim: 离线整理的回滚是不对称的——记忆与 review 指引直接改、只有 instructions / skills 走 PR；关掉不撤销已做的改动
- **ID**：agent-memory-lifecycle-c07
- **关于**：[[agent-memory-lifecycle]]
- **来源**：[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]、[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
- **首次出现**：2026-11-06
- **最近更新**：2026-11-07
- **最近核实**：2026-11-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-06｜支持｜[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]
  - 推断｜2026-11-06｜支持｜[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]
  - 官方文档｜2026-11-06｜支持｜[About GitHub Copilot Dreaming](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-dreaming)

> Copilot Dreaming 一个开关下有三类能力：个人记忆整理、仓库定制、code review 定制，每类前提不同（计划、策略允许的模型、会话上云、code review 预览功能），不能单独开关；先开 Dreaming、后补齐前提的，要把对应范围关一次再开才会激活新能力。生效方式分三路：记忆直接改不逐条审批，对 instructions / skills 的修改开 PR，code review 内部指引直接更新。关掉 Dreaming 不恢复被删记忆、不关闭已开 PR，进行中的运行可能跑完；关掉会话同步也不删除已同步的会话。能回滚的只有走 PR、合进 git 的那部分——与 [[recursive-self-improvement]] 中"门控位置"的判断一致：后台自我整理里只有落进版本控制的改动是可审计、可撤销的。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 16574785
