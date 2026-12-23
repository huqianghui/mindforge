---
title: "上传文件类知识源一次提交几百个会在服务端留下空内容行——每批约 45 个，以 `filedata_name` 是否有值判断真的传完"
id: copilot-studio-c09
tags:
  - wiki
  - claim
---

### Claim: 上传文件类知识源一次提交几百个会在服务端留下空内容行——每批约 45 个，以 `filedata_name` 是否有值判断真的传完
- **ID**：copilot-studio-c09
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-29
- **最近更新**：2026-10-29
- **最近核实**：2026-10-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-29｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]｜步骤：批量上传几百个知识文件后按 filedata_name 判空，每批约 45 个

> 405 个文件一次提交：`PUT …/botcomponents` 约 115 秒后返回 412 `DuplicateRecordsFound`，门户自动重试全部 400 `ExportKeyInvalidCreate`；Dataverse 里 405 行 `componenttype = 14` 都在但 `filedata_name` 为空，Knowledge 页不显示。删行后每批 45 个、约 30~45 秒，9 批全成功。显示名截断到 100 字符（同系列长文件名会截成同名）。知识文件本身要自带出处（frontmatter 后插标题/路径/原文链接三行，相对链接改绝对地址），因为 agent 只看得到文本。手工重传是 Upload files 的代价，后续计划换 SharePoint 文档库。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d316437f
