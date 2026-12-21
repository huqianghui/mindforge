---
title: "Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档，但按量计费 ≠ 按结果计费"
id: cost-per-task-c05
tags:
  - wiki
  - claim
---

### Claim: Copilot → Cowork → Super App 是人在环里位置的三次后移；微软定价已按此分档，但按量计费 ≠ 按结果计费
- **ID**：cost-per-task-c05
- **关于**：[[cost-per-task]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.7
- **状态**：active

> 三阶段不是三种产品：Copilot=人逐条接受/拒绝（token/建议级验证，第二项单次极小次数极多，无进入条件）→ Cowork=agent 完成整个任务人按任务审阅（task 级，进入条件"审阅比自己做便宜"）→ Super App=多 agent 自主运行人只处理例外（outcome 级，进入条件即迁栏阈值）。每后移一次换一种验证形态并要求成功率越过新阈值，所以产品路线图与飞轮是同一件事。微软定价确认分界：M365 Copilot 席位 $30/用户/月不变覆盖辅助档；Copilot Cowork 2026-06-16 GA 转按量，Copilot Credits 按任务四项输入（模型/上下文检索/工具调用/运行时长）轻中重三档；GitHub Copilot 同年按量；Autopilot 待核实。关键：Credits 计量的是任务消耗的算力，**失败与重试同样计费**——账单给分子，成功任务数要使用方自己补，使用方 FinOps 由此从可选变必需。C 端式采用指标（活跃/会话/留存）只能当先行指标，Cowork 启用后必须切换到任务口径。"自动化做不到是否只能走辅助"：辅助不是备选而是入口（人当验证器、每次接受/修改都是带标签样本），但高错误成本不可逆任务终态可能长期停在"agent 干活、人签字"。（Computerworld 报道核订；"Office 商业账户 4.5 亿 / Copilot 付费渗透 <7%"为二手数据未核实）
