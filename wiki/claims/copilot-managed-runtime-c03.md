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
- **关于关系**：[[copilot-managed-runtime]] `implements` [[credential-out-of-sandbox]]
- **来源**：[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]、[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列03：宿主沙箱与安全边界]]｜n=3（未登录访问 / 与 /content/manifest.json 返回 401，/_platform/app/loader 返回 200）
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]
  - 官方文档｜2026-12-28｜支持｜[Configure Content Security Policy for Copilot Managed Runtime apps](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/content-security-policy)｜默认 connect-src 'self'、frame-src 'self'、child-src 'none'、worker-src 'none'、script-src 'self' <platform>；Connector data access goes through the SDK and host ... most apps never need to relax this；需要直连外部端点（如 Application Insights）时才调整 connect-src
  - 官方文档｜2026-12-28｜支持｜[Security and governance in Copilot Managed Runtime](https://learn.microsoft.com/en-us/copilot/managed-runtime/managed-runtime-security-governance)｜App code runs inside a sandboxed iframe within the managed host ... keeps host-managed authentication tokens out of the app code's reach；管理员可配置适用的 CSP 设置
- **复核**：2026-12-28 修订——依据：[Configure Content Security Policy for Copilot Managed Runtime apps](https://learn.microsoft.com/en-us/copilot/managed-runtime/developer/apps/content-security-policy)、[Security and governance in Copilot Managed Runtime](https://learn.microsoft.com/en-us/copilot/managed-runtime/managed-runtime-security-governance)

> 宿主播放器（`play.managedapps.cloud.microsoft`，持有 token）→ 加载器 iframe（`…powerplatformusercontent.com/_platform/app/loader`，公开空壳）→ 应用 iframe。宿主校验 apiId 与连接的 runtimeUrl 后才注入凭据转发；应用文件本身在认证后面（未登录 401）。由此推出：不能嵌网页聊天（`frame-src 'self'`）、不能直连外部 API、不能用 Web Worker、依赖必须打包；应用能访问的外部世界就是 `ms.config.json` 里登记的 Connector。这是默认策略：管理员可以在环境组里放宽 CSP（官方举的例子是允许 Application Insights 采集地址），放宽后应用可以直接连被允许的地址（2026-12-28 复核补充）。"向内用 iframe 关住应用、向外用 CSP 不让应用开口子"方向相反、目的相同。`host-mediated-sandbox` 通用模式未单独建页（HOLD）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c193f0db
- 2026-12-25 14:23｜/edge-claims｜关于 copilot-managed-runtime→copilot-managed-runtime、credential-out-…；关于关系 （无）→copilot-managed-runtime `contrasts` cre…｜不变｜边 Claim 归位：宿主中介沙箱是另一种隔离与出口方案（2026-12-25 第三轮，用户确认准则）｜校验 0045ae64
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 2b5ff07e
- 2026-12-28 14:13｜/revalidate｜最近更新 2026-10-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Configure Content Se…；新增证据 官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜修订：默认 CSP 与沙箱 iframe 由官方文档确认；补限定：这是默认策略，管理员可在环境组里放宽 CSP（如允许 Application Insights），"唯一出口"只在默认策略下成立｜校验 5fd681f2
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜关于关系 copilot-managed-runtime `contrasts` cre…→copilot-managed-runtime `implements` cr…｜不变｜关联清理后改挂到保留的边｜校验 735510b1
