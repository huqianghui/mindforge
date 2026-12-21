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
- **置信度**：0.6
- **状态**：active

> 前两层是 application-only 与委托（OBO），第三层的业务审批要自己做；自建 agent fleet 时，选身份的代码、token broker 和 blueprint 数量都是安全边界。
