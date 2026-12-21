---
title: "L5 Runtime 是控制论框架的映射缺位——状态观测器"
id: cybernetics-agent-design-c05
tags:
  - wiki
  - claim
---

### Claim: L5 Runtime 是控制论框架的映射缺位——状态观测器
- **ID**：cybernetics-agent-design-c05
- **关于**：[[cybernetics-agent-design]]
- **来源**：[[控制论与科学方法论]]
- **首次出现**：2026-04-17
- **最近更新**：2026-04-17
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 六层模型的 L5 Runtime（状态追踪、上下文管理、资源隔离、检查点快照）在控制论五层中无显式对应。控制论假设"状态是已知的"，但工程中"谁来维护 current_state"恰恰是最重的基础设施。L5 Runtime 是控制系统的状态观测器（State Observer），建议增设 L0 状态观测层或将其作为正交维度。
