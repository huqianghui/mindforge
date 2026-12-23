---
title: "产品站标 GA，但没有可用性 SLA、不支持可用区、单区域服务，默认 300 并发核配额"
id: aca-sandboxes-c04
tags:
  - wiki
  - claim
---

### Claim: 产品站标 GA，但没有可用性 SLA、不支持可用区、单区域服务，默认 300 并发核配额
- **ID**：aca-sandboxes-c04
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列10：ACA-Sandboxes]]
  - 官方文档｜2026-11-27｜支持｜[Reliability in Azure Container Apps Sandboxes](https://learn.microsoft.com/en-us/azure/reliability/reliability-container-apps-sandboxes)

> 区域故障时只在运行中沙箱内存里的状态可能丢失，快照不能跨区域迁移，多区域要每区一个组、配置与镜像自己同步。官方 skill 里资源类型仍标 preview，Python SDK 是 beta，数据面示例 API 版本带 preview，与"GA"说法不一致。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 101b92bf
