---
title: "条件把过期时间、模型白名单写进批准里——但缺条件参数时返回错误而不是 false，调用方必须把错误当拒绝"
id: relationship-based-access-control-c04
tags:
  - wiki
  - claim
---

### Claim: 条件把过期时间、模型白名单写进批准里——但缺条件参数时返回错误而不是 false，调用方必须把错误当拒绝
- **ID**：relationship-based-access-control-c04
- **关于**：[[relationship-based-access-control]]
- **来源**：[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：2026-11-15
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]｜步骤：条件参数缺失时 Check 返回错误而不是拒绝

> 元组带 CEL 条件：not_expired（current_time < expires_at，过期时间写在元组里、当前时间由 Check 传入）实测 11:00 true、13:00 false、不传参数 400；model_allowed（model in allowed_models）实测列表内 true、列表外 false——对应"按请求体模型名授权"，资源 owner 批准时就能定，不改网关配置。上下文元组可把实时状态（如 provider 是否就绪）随 Check 传入而不落库，代价是反查与变更记录都看不到，只适合每次请求能现场确定的事实。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 25d3b8ba
