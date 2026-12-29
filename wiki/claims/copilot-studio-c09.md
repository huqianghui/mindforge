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
- **最近更新**：2026-12-29
- **最近核实**：2026-10-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-29｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]｜步骤：批量上传几百个知识文件后按 filedata_name 判空，每批约 45 个
- **复核**：2026-12-29 待定——依据：[Upload files as a knowledge source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-file-upload)（2026-09-30 更新）与 [Quotas and limits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas) 只写每个 agent 最多 500 个文件、单文件 512 MB，405 个在上限内；未提批量提交失败与分批，无法确认或否定

> 405 个文件一次提交：`PUT …/botcomponents` 约 115 秒后返回 412 `DuplicateRecordsFound`，门户自动重试全部 400 `ExportKeyInvalidCreate`；Dataverse 里 405 行 `componenttype = 14` 都在但 `filedata_name` 为空，Knowledge 页不显示。删行后每批 45 个、约 30~45 秒，9 批全成功。显示名截断到 100 字符（同系列长文件名会截成同名）。知识文件本身要自带出处（frontmatter 后插标题/路径/原文链接三行，相对链接改绝对地址），因为 agent 只看得到文本。手工重传是 Upload files 的代价，后续计划换 SharePoint 文档库。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d316437f
- 2026-12-29 22:40｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 857adb20
- 2026-12-29 22:42｜Loop⑥｜最近更新 2026-10-29→2026-12-29；复核 （无）→2026-12-29 待定——依据：[Upload files as a kn…｜不变｜待定：官方文档未涉及该论断核心，记一次复核尝试｜校验 4424cdeb
