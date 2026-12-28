---
title: "只截 `privatelink.*` 后缀不够，必须从父域名开始截——代价是同一后缀下的公网资源也被一并截获"
id: global-secure-access-c04
tags:
  - wiki
  - claim
---

### Claim: 只截 `privatelink.*` 后缀不够，必须从父域名开始截——代价是同一后缀下的公网资源也被一并截获
- **ID**：global-secure-access-c04
- **关于**：[[global-secure-access]]
- **来源**：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-21
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-21｜支持｜[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
  - 官方文档｜2026-12-28｜支持｜[How to access an Azure Storage account behind Azure Private Link using Microsoft Entra Private Access](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-use-private-link-with-private-access)｜官方示例用资源的公网形态 FQDN 建应用段，由 connector 在 VNet 内解析
  - 官方文档｜2026-12-28｜支持｜[Cross-tenant Secure Access to Apps by Using Private Endpoints](https://learn.microsoft.com/en-us/azure/architecture/guide/networking/cross-tenant-secure-access-private-endpoints)｜公网 DNS 里入口名 CNAME 到 privatelink 名，经链接了私有 DNS 区域的解析器才得到私网地址
- **复核**：2026-12-28 确认——依据：[How to access an Azure Storage account behind Azure Private Link using Microsoft Entra Private Access](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-use-private-link-with-private-access)、[Cross-tenant Secure Access to Apps by Using Private Endpoints](https://learn.microsoft.com/en-us/azure/architecture/guide/networking/cross-tenant-secure-access-private-endpoints)

> Private Endpoint 解析链：`xxx.openai.azure.com` CNAME 到 `xxx.privatelink.openai.azure.com`，在链接了 Private DNS Zone 的 VNet 里解析为私网地址。本机解析器只是 stub，查询交给递归 DNS 后由递归 DNS 跟完整条 CNAME 链只回最终结果，本机没有机会再查一次 `privatelink` 名字，所以入口父域名（`openai.azure.com`、`cognitiveservices.azure.com`、`search.windows.net`、`azurewebsites.net` 等）也要交给 VNet 里的 connector。客户端无法事先区分某个主机是私有还是公网资源，通道一断，Azure OpenAI、AI Services、Search、App Service 一整类服务同时解析失败。部署建议：后缀尽量收窄到具体主机名，开放用户单独关闭 Private Access 的权限或明确的申请流程。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a532edc6
- 2026-12-28 15:50｜/revalidate｜最近更新 2026-10-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[How to access an Azu…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方 Private Link + Private Access 教程里，应用段配置的是存储账户的公网形态 FQDN（storage1.blob.core.windows.net），不是 privatelink 名字；官方私有端点文档写明 CNAME 链与 privatelink 区域的解析方式，与正文的解析链描述一致。｜校验 41beeba2
