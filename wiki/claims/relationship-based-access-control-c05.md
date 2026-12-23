---
title: "授权模型不可变、按 ID 引用——升级顺序必须是先写新模型、读方切新 ID、再写新形状的元组；重复写元组会报错"
id: relationship-based-access-control-c05
tags:
  - wiki
  - claim
---

### Claim: 授权模型不可变、按 ID 引用——升级顺序必须是先写新模型、读方切新 ID、再写新形状的元组；重复写元组会报错
- **ID**：relationship-based-access-control-c05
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
  - 本人实测｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]]｜步骤：升级授权模型时先写新模型、读方切新 ID，再迁移元组

> 实测：用旧模型 ID 查普通关系照常 true；查带条件的元组 false（旧模型不认识该条件，元组不算数）；用旧 ID 写带条件元组 400。顺序反过来，旧读方会把新元组当不存在，表现为"批准了却不生效"。同一元组写第二次 400（cannot write a tuple which already exists），控制器重启后重新投影要带 on_duplicate: ignore 或先读后写。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5b9edb1a
