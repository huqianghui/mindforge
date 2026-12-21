---
title: "快照仓库是回收里增长最快又最没人看的部分——每次 checkpoint 或暂停多一个 tag，要单独定每会话保留几个、会话删除连仓库删、配 untagged manifest 保留策略"
id: reconciliation-loop-c04
tags:
  - wiki
  - claim
---

### Claim: 快照仓库是回收里增长最快又最没人看的部分——每次 checkpoint 或暂停多一个 tag，要单独定每会话保留几个、会话删除连仓库删、配 untagged manifest 保留策略
- **ID**：reconciliation-loop-c04
- **关于**：[[reconciliation-loop]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-12
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 每份快照镜像在 ACR 显示 1.46 GB，其中 34 层是共用的基础镜像，真正新增的最后一层约 67 MB；但 tag 随轮次线性增长，而会话层只删快照记录。参考实现文档也写明 snapshot registry 的保留与清理需要运维自己配。
