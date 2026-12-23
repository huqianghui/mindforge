---
title: "Skill 是说明书、Runtime 才是手脚——CLI/App 共享 Skill 发现机制但执行 runtime 不对等"
id: computer-use-c05
tags:
  - wiki
  - claim
---

### Claim: Skill 是说明书、Runtime 才是手脚——CLI/App 共享 Skill 发现机制但执行 runtime 不对等
- **ID**：computer-use-c05
- **关于**：[[computer-use]]、[[skill-pattern]]
- **来源**：[[Computer-Use与Browser-Use系列06：Codex-CLI与App的分界]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列06：Codex-CLI与App的分界]]｜步骤：CLI 与 App 各自发现同一份 Skill，执行能力取决于各自的 runtime
- **复核**：2026-11-07 确认——依据：wiki/concepts/computer-use.md 冲突与演进至 2026-10-14 无反向修订（09-12 事实性评审只软化分发链与治理层推断，不涉本条）

> 实测：Codex CLI 能读到 App 的 bundled Computer Use Skill 文件（198 行完整 API 文档），但缺 `node_repl + @oai/sky` runtime，Skill 是一纸空文；本机 Orca 提供替代后端（75 行 discovery stub + 动态手册），同一任务（播放网易云音乐）经 `orca computer` 跑通。两个同名 `computer-use` Skill 并存时，路由的隐式裁决者是 **runtime 可用性排除法**而非智能路由。两条调用链在顶层 action loop 和底层 macOS Accessibility 一致，中间的执行引擎、协议、权限持有者（App 审批 UI vs Orca Helper）完全不同——信任边界随之不同。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c20688f
