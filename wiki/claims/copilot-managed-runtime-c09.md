---
title: "平台按路径缓存应用的静态文件——带内容哈希的代码会换新，固定路径的内容文件不会；内容 URL 要带内容同步版本号"
id: copilot-managed-runtime-c09
tags:
  - wiki
  - claim
---

### Claim: 平台按路径缓存应用的静态文件——带内容哈希的代码会换新，固定路径的内容文件不会；内容 URL 要带内容同步版本号
- **ID**：copilot-managed-runtime-c09
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]
- **首次出现**：2026-10-29
- **最近更新**：2026-12-29
- **最近核实**：2026-10-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-29｜支持｜[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]｜步骤：同步内容后重新部署，固定路径的清单与数据仍为旧版
- **复核**：2026-12-29 待定——依据：[Build apps with the Copilot Managed Runtime SDK](https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/developer/apps?view=o365-worldwide) 只写平台用自己的 service worker 加载应用、不支持自定义 service worker，未写静态文件缓存规则；microsoft/Copilot-Managed-Runtime 仓库 issue 与 release 无相关记录

> 一次部署同时新增页面与同步内容：导航里出现新页面（`index-<新哈希>.js` 已生效），但 `content/manifest.json` 路径未变、返回旧清单，新页面拿不到新数据——容易误判成同步没跑或构建失败。文章文件按路径取哈希命名，改了内容文件名也不变。解法：构建时读清单的 `generatedAt` 注入为常量，所有内容请求加 `?v=<同步时间>`；只改代码的部署 URL 不变、缓存照常有效。缓存在平台侧、规则不公开、开发者控制不了响应头。单次实测。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6f401fec
- 2026-12-29 22:40｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 d3c99b51
- 2026-12-29 22:42｜Loop⑥｜最近更新 2026-10-29→2026-12-29；复核 （无）→2026-12-29 待定——依据：[Build apps with the …｜不变｜待定：官方文档未涉及该论断核心，记一次复核尝试｜校验 ac1221f4
