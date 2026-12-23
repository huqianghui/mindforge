---
title: "blueprint 按信任边界拆，换版本、加工具都不换；身份、用户委托、业务审批是三层，不能混"
id: entra-agent-id-c15
tags:
  - wiki
  - claim
---

### Claim: blueprint 按信任边界拆，换版本、加工具都不换；身份、用户委托、业务审批是三层，不能混
- **ID**：entra-agent-id-c15
- **关于**：[[entra-agent-id]]
- **来源**：[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]
- **首次出现**：2026-11-26
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-26｜支持｜[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]

> 前两层是 application-only 与委托（OBO），第三层的业务审批要自己做；自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f05f2008
