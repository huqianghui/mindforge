---
title: "度量最小单位是任务不是调用；使用洞见只给第一项；分桶后策略分叉；任务选择杠杆大于任何优化手段"
id: cost-per-task-c04
tags:
  - wiki
  - claim
---

### Claim: 度量最小单位是任务不是调用；使用洞见只给第一项；分桶后策略分叉；任务选择杠杆大于任何优化手段
- **ID**：cost-per-task-c04
- **关于**：[[cost-per-task]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]、[[FinOps系列03：落地提纲]]
- **首次出现**：2026-09-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 推断｜2026-09-26｜支持｜[[FinOps系列03：落地提纲]]
  - 官方文档｜2026-12-28｜支持｜[Microsoft Copilot Credits Guide](https://www.microsoft.com/licensing/guidance/CopilotCreditsGuide)｜Cowork 的 Copilot Credits 按任务消耗，由模型等四类成本桶构成，并给出轻/中/重任务示例
- **复核**：2026-12-28 修订——依据：[Microsoft Copilot Credits Guide](https://www.microsoft.com/licensing/guidance/CopilotCreditsGuide)

> 任务级最小字段集七个：task_id / scenario_bucket（两变量坐标位置，至少左右两桶建议四象限）/ model_cost / success（接收方判定）/ verify_minutes / error_cost_est / reversible。GitHub Copilot、Copilot Studio、AI Foundry 的 usage insights 只能给第一项（用量在哪），成功率与验证成本要自己补（价值在哪）；Copilot Cowork 的 Copilot Credits 是唯一原生 task 粒度的数据源（官方口径下一个任务的 credit 由模型、上下文检索、工具调用、运行时四类成本构成），但仍只是第一项（成本），不含验证与错误成本。分桶后策略分叉：左栏压 token（上下文裁剪/[[model-routing]]/输出压缩），右栏提成功率（评估→优化→监控闭环），两桶混算平均得到"AI 很便宜但没人敢用"与"AI 很有用但算不出 ROI"并存的假象。第四推论：两变量图是"哪些任务该做、成功由谁判定"的操作界面，排在 token 压缩与优化算法之前——对应金字塔 algorithms < compute < data < doing the right task（见 [[data-flywheel]]、[[bitter-lesson]]）。开放问题：verify_minutes 无自动记录手段（代理：输出被修改比例 / 生成到提交间隔）；右栏错误成本是尾部分布，期望值低估风险，或需分位数/风险溢价。（提纲级，待核实项多，置信度偏低）

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 20b14cc0
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-09-28→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[Microsoft Copilot Cr…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Cowork 以 Copilot Credits 按任务计费这一点核到；但官方口径里一个 task 的 credit 由模型、检索、工具调用、运行时四类构成，并非只含"模型调用"，正文说"仍只是第一项"需限定；GitHub Copilot / Copilot Studio / Foundry 的 usage insights 只给第一项这一子句没有核到。｜校验 c37afb55
