---
title: "agent 定义按不可变 revision 管——revision 固定的是配置（名取规范化 spec 的内容哈希、只能新建不能改），权限每次请求实时算；skills 包用 OCI artifact 按 digest 拉而不放 ConfigMap"
id: agent-platform-c06
tags:
  - wiki
  - claim
---

### Claim: agent 定义按不可变 revision 管——revision 固定的是配置（名取规范化 spec 的内容哈希、只能新建不能改），权限每次请求实时算；skills 包用 OCI artifact 按 digest 拉而不放 ConfigMap
- **ID**：agent-platform-c06
- **关于**：[[agent-platform]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]｜步骤：agent 定义按不可变 revision 发布，改配置生成新 revision
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 统一 `Agent` CRD 加 `spec.type`，三类共用字段在外、各自配置在对应块里。纯结构规则（type 与配置块对应）写 CEL，提交即拒、集群里没有这个对象；需查外部系统的规则（批准的运行时类 / 模型 / 镜像仓库前缀、代码镜像必须写 digest、skills tag 能否解析）放 controller，结果写进 status——五种故意写错的 agent 分别被 CEL 与 controller 拦下，后四个 Ready=False、不生成 revision、注册端点返回 404。revision：新会话用最新的，在跑的会话保持原来的；参考实现文档里，已有会话是否连权限一起固定，前后两处表述不一致（已裁决）：系列 04 撤销约 1 秒生效的实测表明权限是每次请求实时算的。skills 包：1.6 MB 的 ConfigMap 被 API Server 拒（上限 1048576 字节，kagent 1.x 每 revision 配置与卡片合计 ≤ 256 KiB）；改用 oras 打 OCI artifact 推 ACR，controller 用 Workload Identity 换 ACR 令牌 HEAD manifest 解析 digest；沙箱放文件必须按 revision 里记的 digest 拉——按 tag 拉到的是新内容，同一 revision 的两个会话可能拿到不同 skills。tag 挪动的处理见 [[reconciliation-loop]]。实测。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 61a6dd60
