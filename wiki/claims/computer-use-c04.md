---
title: "语义操作优先、坐标操作兜底——Codex 与 Orca 两个独立实现同构收敛"
id: computer-use-c04
tags:
  - wiki
  - claim
---

### Claim: 语义操作优先、坐标操作兜底——Codex 与 Orca 两个独立实现同构收敛
- **ID**：computer-use-c04
- **关于**：[[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列02：Codex浏览器运行时]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列02：Codex浏览器运行时]]
- **复核**：2026-11-07 确认——依据：wiki/concepts/computer-use.md 冲突与演进至 2026-10-14 无反向修订（09-12 事实性评审只软化分发链与治理层推断，不涉本条）

> Codex 运行时三套操作 API 按精度降级：playwright 语义层（locator/getByRole，页面小改版不失效）→ dom_cua 节点层 → cua 纯视觉坐标兜底；Orca 独立实现同样收敛到"Accessibility Tree 语义元素优先、Screenshot 坐标兜底"。跨产品同构是设计规律的强信号：**坐标一次重排就失效，语义定位才可长期维护**。推荐降级链：语义操作 → 截图+坐标 → 交人接管。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c6ca4f7
