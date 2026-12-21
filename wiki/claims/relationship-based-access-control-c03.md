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
- **置信度**：0.85
- **状态**：active

> OpenFGA 本机实测：默认配置删掉批准元组，下一次 Check 即 false（0.9 毫秒）；开启 check-query-cache（TTL 10 秒）后，撤销后前 10.2 秒仍返回 true；查询带 HIGHER_CONSISTENCY 立即 false。由此第 04 篇"撤销约 1.2 秒生效"的时间花在关系存储之外（控制器与决策点感知变化、网关下一次请求）。对 agent，撤销常发生在"发现它在做不该做的事"时，缓存那几秒正是最不该放行的时间；参考实现未开缓存。
