---
title: "压缩与路由是两条正交的 Token 优化轴"
id: model-routing-c01
tags:
  - wiki
  - claim
---

### Claim: 压缩与路由是两条正交的 Token 优化轴
- **ID**：model-routing-c01
- **关于**：[[model-routing]]
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-06 确认——依据：[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) README 现把 "Say less"（压缩输出）、"Read less"（压缩工具输出）与 "Auto"（按请求选模型与 effort）列为可分别开关的独立功能——同一产品里两条轴分开实现、可叠加，正交性成立；78% / 12% 仍是来源文章的模拟估算，未核实

> Caveman（压缩 LLM 输出）和 RTK（压缩工具输出）是**压缩策略**——让同一个模型处理更少的 token；CodexSaver 是**路由策略**——让不同价格的模型各做擅长的事。优化对象不同：压缩降 token *数量*，路由降 token *单价*（$/token）。两者正交可叠加：压缩把总量降 ~78%、再对剩余流量路由降价，三层联合最终成本约为原始的 12%（「原本支撑一周的预算现在能用两个月」）。
