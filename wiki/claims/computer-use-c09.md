---
title: "UI 层天然残缺、数据层天然完整——DOM 虚拟化是页面性质而非工具缺陷"
id: computer-use-c09
tags:
  - wiki
  - claim
---

### Claim: UI 层天然残缺、数据层天然完整——DOM 虚拟化是页面性质而非工具缺陷
- **ID**：computer-use-c09
- **关于**：[[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列05：最佳实践]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：wiki/concepts/computer-use.md 冲突与演进至 2026-10-14 无反向修订（09-12 事实性评审只软化分发链与治理层推断，不涉本条）

> browser use 解决登录态和 JS 渲染，**不解决 DOM 虚拟化**——虚拟化页面（如 ChatGPT share）的活 DOM 只含视口附近内容，`domSnapshot()` 读到的和手写 Playwright 一样残缺，且 agent 意识不到缺。真解在换数据层（如解析 turbo-stream 数据块）。信息获取三级梯（search 发现 → fetch 获取 → browser use 到场）中，上层工具可向下兼容下层只读场景（browser use 开 Google 省搜索 API 费），但代价是模型 token、延迟与风控风险——"能补"和"该用它补"之间隔着成本表。抓取后完整性核验（数量/关键词/悬置/边界四查）责任永远在人。
