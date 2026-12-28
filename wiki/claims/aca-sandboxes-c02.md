---
title: "把\"沙箱长什么样\"拆成三层固定下来——镜像定文件系统、规格档位定资源、快照定运行时状态，可写成可评审的 YAML"
id: aca-sandboxes-c02
tags:
  - wiki
  - claim
---

### Claim: 把"沙箱长什么样"拆成三层固定下来——镜像定文件系统、规格档位定资源、快照定运行时状态，可写成可评审的 YAML
- **ID**：aca-sandboxes-c02
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列10：ACA-Sandboxes]]
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
  - 官方文档｜2026-12-28｜支持｜[Disk images（公共/自定义/提交三种镜像来源）](https://sandboxes.azure.com/docs/sandboxes/disk-images)｜"three ways: Public image / Custom image / Committed image"
  - 官方文档｜2026-12-28｜支持｜[Azure Container Apps Sandboxes overview（七档资源规格）](https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-overview)｜XS 到 3XL 七档，M 为默认
  - 官方文档｜2026-12-28｜限定｜[Capture and restore snapshots](https://sandboxes.azure.com/docs/sandboxes/snapshots)｜快照含内存、磁盘、规格与容器 spec，但出站策略、入口端口、VNet 不在快照里，需在每个新沙箱上重新指定
- **复核**：2026-12-28 确认——依据：[Disk images（公共/自定义/提交三种镜像来源）](https://sandboxes.azure.com/docs/sandboxes/disk-images)、[Azure Container Apps Sandboxes overview（七档资源规格）](https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-overview)、[Capture and restore snapshots](https://sandboxes.azure.com/docs/sandboxes/snapshots)

> 镜像有公共（含 `claude`、`copilot` 等 agent 预设）、自定义、提交三种；规格 XS 到 3XL 七档；快照捕获内存与磁盘，可挂起恢复、fan-out 克隆、打检查点，从快照新建沿用快照规格；出站策略、入口端口和 VNet 不进快照，每个新沙箱要重新指定。实测把 pip 装好、出站收紧后打成快照，之后每个任务 4 秒起来；同名快照可以重复创建，按名字起沙箱可能起错。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 53ba1bd1
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Disk images（公共/自定义/提…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方文档仍支持三层拆分、三种镜像来源、七档规格、快照含内存与磁盘并沿用规格；"同名快照可重复创建"一点官方只说名字是 label，未核到。｜校验 ad806c55
