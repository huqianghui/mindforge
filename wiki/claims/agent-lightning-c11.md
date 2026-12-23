---
title: "dsh session log（单一事实源 + trajectory 视图）是真实工作负载轨迹采集的候选前端——APO→SFT→RL 阶梯最缺的一环"
id: agent-lightning-c11
tags:
  - wiki
  - claim
---

### Claim: dsh session log（单一事实源 + trajectory 视图）是真实工作负载轨迹采集的候选前端——APO→SFT→RL 阶梯最缺的一环
- **ID**：agent-lightning-c11
- **关于**：[[agent-lightning]]、[[automatic-prompt-optimization]]
- **来源**：[[Agent-Harness五平台对比]]、[[2026-09-02-周三]]
- **首次出现**：2026-08-31
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[deepseek-harness session-log 包](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/session/session-log-deepseek/README.md)｜官方仓库
  - 推断｜2026-08-31｜支持｜[[Agent-Harness五平台对比]]
  - 推断｜2026-08-31｜支持｜[[2026-09-02-周三]]
- **复核**：2026-11-22 确认——依据：[deepseek-harness session-log 包](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/session/session-log-deepseek/README.md)：session log 是 Cordis 插件、Session.events 为持久事件流；前提成立，导出路线仍未实测，置信度不升

> DeepSeek Harness 的 session log 是"模型可见事实的唯一来源"（single source of truth）且自带 trajectory 审计视图（类 Langfuse 的 tool call 记录），五平台横评将"轨迹采集/可审计执行（喂 RL、合规审计）"列为 dsh 首选场景。这正对上 agent-lightning 主线最缺的一环：APO→SFT→RL 阶梯需要真实工作负载轨迹，而日常 coding 工作的轨迹目前不沉淀。设想路径（日记 DSH 深挖场景 3）：dsh "loop 也是 plugin" → 在 agent loop 插 middleware，把 tool call / observation / reward 以标准格式导出——白天干活、轨迹自动沉淀为训练素材。待验证：Cordis 事件系统是否暴露 loop 内部事件（tool call 前后钩子）、导出格式与 agent-lightning span/trace schema 的转换成本。dsh preview 阶段有 breaking changes，此路线是实验方向而非生产方案。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.5→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 96ffa18b
