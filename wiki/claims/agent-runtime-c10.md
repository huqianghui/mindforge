---
title: "operator 代管的 Helm 升级会被同一次部署里 operator 自己的滚动更新打断——release 锁在 pending-upgrade，回滚到最后一个 deployed 版本再重跑"
id: agent-runtime-c10
tags:
  - wiki
  - claim
---

### Claim: operator 代管的 Helm 升级会被同一次部署里 operator 自己的滚动更新打断——release 锁在 pending-upgrade，回滚到最后一个 deployed 版本再重跑
- **ID**：agent-runtime-c10
- **关于**：[[agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]
- **首次出现**：2026-11-21
- **最近更新**：2026-11-23
- **最近核实**：2026-11-21
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-21｜支持｜[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]｜n=2（正式部署两次报 has an unfinished operation，其一为 operator 滚动更新打断自己发起的 Helm 升级）

> Helm 升级先把 release 标成 pending-upgrade，做完才改成 deployed，中途被打断就留下锁，之后的部署都报 "has an unfinished operation"。实际遇到两种来路：一是自己把 `helm upgrade` 的输出接到 `| head`，head 读够几行退出、管道断开，helm 进程被中途终止，资源已应用但 release 永远停在 pending-upgrade；二是平台升级的最后一步要等内置管理员 agent 就绪，而这个 agent 的 Helm 升级由 operator 发起，同一次部署里 operator 自己也在滚动更新，旧 Pod 被替换时手上那次升级就断了，平台升级等到超时。解法一样：`helm history` 找最后一个 deployed 版本、`helm rollback` 释放锁、再重跑；第二次重跑时 operator 已是新版本，不会再自己打断自己。runtime 里凡是控制器替你调用 Helm 的地方，都要考虑控制器自身升级时的中断。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f20a7e84
