---
title: "Rubric as Reward 呈三阶段趋势线——从评估报表到进入训练循环再到 rubric 本身被优化"
id: rubric-c04
tags:
  - wiki
  - claim
---

### Claim: Rubric as Reward 呈三阶段趋势线——从评估报表到进入训练循环再到 rubric 本身被优化
- **ID**：rubric-c04
- **关于**：[[rubric]]
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-03｜支持｜[[从Evaluator到Reward-Function]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Rubric as Reward

> 阶段一：rubric 用于评估出报表（传统教育测量与 eval 平台用法）；阶段二：rubric 进 RL 训练循环充当 reward——RaR（Rubrics as Rewards, 2507.17746）、Rubric Anchors（2508.12790）、Dr Tulu（2511.19399）；阶段三：rubric 本身成为被生成/优化的对象——OpenRubrics（2510.07743）、Auto-Rubric（2510.17314）、MRRG 多角色 rubric 生成（2607.01830）。无 GT 的开放任务由此获得可扩展的 reward 路线，rubric 成为"数据+评估资产"的核心载体。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a98bdfc8
