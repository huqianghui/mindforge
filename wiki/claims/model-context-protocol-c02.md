---
title: "MCP 标准化的是 agent 与环境之间的\"观察\"和\"行动\"，不是决策——读 resources 是观察、调 tools 是行动，判断与决定仍归 harness 和上下文工程"
id: model-context-protocol-c02
tags:
  - wiki
  - claim
---

### Claim: MCP 标准化的是 agent 与环境之间的"观察"和"行动"，不是决策——读 resources 是观察、调 tools 是行动，判断与决定仍归 harness 和上下文工程
- **ID**：model-context-protocol-c02
- **关于**：[[model-context-protocol]]、[[agent-harness]]、[[context-engineering]]
- **关于关系**：[[context-engineering]] `uses` [[model-context-protocol]]
- **来源**：[[03-Model-Context-Protocol]]、[[98-Conclusion]]
- **首次出现**：2025-08-17
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2025-08-17｜支持｜[[03-Model-Context-Protocol]]
  - 推断｜2025-08-17｜支持｜[[98-Conclusion]]

> 按 observe → orient → decide → act 的循环看，MCP 之前每个 agent 的"观察"和"行动"都是一堆定制 API 与解析器，环境各不相同；MCP 把这两步标准化成可预测的接口。但标准化的接口不等于智能：结合目标与记忆理解当前状态、决定下一步，仍是 harness 与上下文工程的事。这也是 [[context-engineering]] 里"CE 是操作系统、MCP 是 USB-C 接口"一条的另一种说法。推论：一个 harness 接了更多 MCP server 不会自动更聪明，反而要管 tool 列表进上下文的成本（见 [[mcp-vs-cli]] 的 context 膨胀一条）。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 89b953b6
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜关于关系 model-context-protocol `contrasts` cont…→context-engineering `uses` model-contex…｜不变｜冲突检测边层面问题裁决（2026-12-28）：contrasts 去掉，改挂 context-engineering uses model-context-protocol｜校验 887c9813
