---
title: "宿主中介沙箱——应用被装进两层 iframe、放在独立 usercontent 子域名下，CSP 把 fetch / 外部 iframe / Worker / CDN 全部限制为 self，唯一出口是交给宿主的 JSON-RPC `http/send`"
id: copilot-managed-runtime-c03
tags:
  - wiki
  - claim
---

### Claim: 宿主中介沙箱——应用被装进两层 iframe、放在独立 usercontent 子域名下，CSP 把 fetch / 外部 iframe / Worker / CDN 全部限制为 self，唯一出口是交给宿主的 JSON-RPC `http/send`
- **ID**：copilot-managed-runtime-c03
- **关于**：[[copilot-managed-runtime]]、[[credential-out-of-sandbox]]
- **关于关系**：[[copilot-managed-runtime]] `contrasts` [[credential-out-of-sandbox]]
- **来源**：[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]、[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]
- **首次出现**：2026-10-27
- **最近更新**：2026-10-29
- **最近核实**：2026-10-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]｜n=3（未登录访问 / 与 /content/manifest.json 返回 401，/_platform/app/loader 返回 200）
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]

> 宿主播放器（`play.managedapps.cloud.microsoft`，持有 token）→ 加载器 iframe（`…powerplatformusercontent.com/_platform/app/loader`，公开空壳）→ 应用 iframe。宿主校验 apiId 与连接的 runtimeUrl 后才注入凭据转发；应用文件本身在认证后面（未登录 401）。由此推出：不能嵌网页聊天（`frame-src 'self'`）、不能直连外部 API、不能用 Web Worker、依赖必须打包；应用能访问的外部世界就是 `ms.config.json` 里登记的 Connector。"向内用 iframe 关住应用、向外用 CSP 不让应用开口子"方向相反、目的相同。`host-mediated-sandbox` 通用模式未单独建页（HOLD）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c193f0db
- 2026-12-25 14:23｜/edge-claims｜关于 copilot-managed-runtime→copilot-managed-runtime、credential-out-…；关于关系 （无）→copilot-managed-runtime `contrasts` cre…｜不变｜边 Claim 归位：宿主中介沙箱是另一种隔离与出口方案（2026-12-25 第三轮，用户确认准则）｜校验 0045ae64
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 2b5ff07e
