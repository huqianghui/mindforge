---
title: "sandbox group 既是管理边界也是信任边界——组级托管身份所有沙箱都继承、都能换 Entra token；数据面只有 Data Owner 一个角色，分权只能靠拆组"
id: aca-sandboxes-c01
tags:
  - wiki
  - claim
---

### Claim: sandbox group 既是管理边界也是信任边界——组级托管身份所有沙箱都继承、都能换 Entra token；数据面只有 Data Owner 一个角色，分权只能靠拆组
- **ID**：aca-sandboxes-c01
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 组内共享镜像、快照、卷、secrets、托管身份、VNet 连接与 connectors，最多 10 万个沙箱。沙箱里跑的是不可信代码，组的身份有什么权限，被注入的代码就能拿到什么权限，所以不同信任等级的工作负载要分组、组身份只授最小权限。删组不可逆，连同里面的一切一起删。
