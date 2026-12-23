---
title: "默认强一致，打开查询缓存就变成最终一致——撤销后最长一个 TTL 内仍放行；授权路径上不开，或查询带 HIGHER_CONSISTENCY"
id: relationship-based-access-control-c03
tags:
  - wiki
  - claim
---

### Claim: 默认强一致，打开查询缓存就变成最终一致——撤销后最长一个 TTL 内仍放行；授权路径上不开，或查询带 HIGHER_CONSISTENCY
- **ID**：relationship-based-access-control-c03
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
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]｜步骤：打开 OpenFGA 查询缓存后撤销授权，在一个 TTL 内仍返回允许

> OpenFGA 本机实测：默认配置删掉批准元组，下一次 Check 即 false（0.9 毫秒）；开启 check-query-cache（TTL 10 秒）后，撤销后前 10.2 秒仍返回 true；查询带 HIGHER_CONSISTENCY 立即 false。由此第 04 篇"撤销约 1.2 秒生效"的时间花在关系存储之外（控制器与决策点感知变化、网关下一次请求）。对 agent，撤销常发生在"发现它在做不该做的事"时，缓存那几秒正是最不该放行的时间；参考实现未开缓存。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2a2d89ac
