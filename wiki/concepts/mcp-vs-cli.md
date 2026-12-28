---
title: "MCP vs CLI"
created: "2026-04-13"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - mcp
  - cli
  - tool-integration
aliases:
  - "MCP vs CLI"
related:
  - "[[model-context-protocol]]"
  - "[[context-engineering]]"
  - "[[opencli]]"
  - "[[rtk-token-compression]]"
  - "[[a2a-protocol]]"
  - "[[ag-ui-protocol]]"
  - "[[a2ui-protocol]]"
---

# MCP vs CLI

## 摘要

MCP 和 CLI 是 AI Agent 工具集成的两条路线。MCP 的优势是跨应用通用性和动态工具发现，但存在严重的 context 膨胀问题（70+ 工具消耗 15,000-25,000 tokens）。CLI 利用 model 预训练知识，token 效率极高，但缺乏协议级标准化。社区出现了"抛弃 MCP、回归 CLI"的趋势，但两者应共存互补。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[mcp-vs-cli-c01]] MCP 曾有严重的 context 膨胀问题，tool search 延迟加载已大幅缓解（可用 · active）
- [[mcp-vs-cli-c02]] CLI 方式 token 效率极高（可用 · active）
- [[mcp-vs-cli-c03]] 社区出现"回归 CLI"趋势（待验证 · active）
- [[mcp-vs-cli-c04]] MCP 与 CLI 应共存互补（可用 · active）
- [[mcp-vs-cli-c05]] Azure Skills 是 MCP/CLI 共存互补的最佳实战案例（可用 · active）
- [[mcp-vs-cli-c06]] WebMCP 把工具集成的选型从 MCP/CLI 二元扩展为三层——自家页面场景的最优解（可用 · active）
- [[mcp-vs-cli-c07]] MCP 的非典型用法——同一产品内部 CLI↔native helper 的解耦协议（已验证 · active）
- [[mcp-vs-cli-c08]] MCP 不贡献效率只贡献连接——效率来自它背后的应用 API；运行方式与分发方式是两个层面（已验证 · active）

**说明本页关联的 Claim**

- [[azure-copilot-ecosystem]] `implements` 本页：[[mcp-vs-cli-c05]]
- 本页 `part-of` [[model-context-protocol]]：[[mcp-vs-cli-c04]]、[[mcp-vs-cli-c05]]、[[mcp-vs-cli-c06]]、[[mcp-vs-cli-c08]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-30：注入 WebMCP 三层选型 Claim（Computer Use 系列四），页面由全 stale 注入 active 新证据；4 月的 MCP/CLI 二元对比 Claims 维持 stale，其结论被三层框架包含而非推翻。
- 2026-09-06：注入"MCP 作同产品内解耦协议"Claim（Codex Desktop 系列04）——MCP 角色谱系从"外部工具接入"扩展出"产品内部组件分层"一档。
- 2026-09-12：注入"MCP 不贡献效率只贡献连接"Claim（Blender 系列02）——效率归因与运行/分发两层面辨析，DCC 域回填。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 3、确认 3
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 3
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（MCP 只贡献连接，Blender 官方仓库 README 佐证）

## 关联概念

- [[model-context-protocol]] — `part-of` MCP 的子话题：与 CLI 怎么取舍、context 膨胀与 tool search

## 来源日记

- [[MCP-vs-CLI：重新审视MCP]] — MCP 与 CLI 对比分析
- [[Azure-Copilot生态：Skills、MCP与Agents的协作]] — Azure Skills 的 MCP/CLI 分工实证
- [[Codex-Desktop系列04：Computer-Use藏身之处]] — MCP 作同产品内 CLI↔native helper 解耦协议的非典型用法
- [[Blender系列02：操作入口与官方MCP安装]] — MCP 效率归因辨析与运行/分发两层面

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 mcp-vs-cli `part-of` model-context-protocol；去掉关系 mcp-vs-cli `extends` model-context-protocol；去掉关系 mcp-vs-cli `part-of` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 18f21108
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 mcp-vs-cli `contrasts` a2a-protocol｜—｜退役关系 [[mcp-vs-cli]] `contrasts` [[a2a-protocol]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 cfd25250
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 mcp-vs-cli `contrasts` a2ui-protocol｜—｜退役关系 [[mcp-vs-cli]] `contrasts` [[a2ui-protocol]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 17b8a2e3
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 mcp-vs-cli `contrasts` ag-ui-protocol｜—｜退役关系 [[mcp-vs-cli]] `contrasts` [[ag-ui-protocol]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8f27ee5e
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[mcp-vs-cli]] `contrasts` [[opencli]]｜—｜批准关系 [[mcp-vs-cli]] `contrasts` [[opencli]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8f27ee5e
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 mcp-vs-cli `contrasts` rtk-token-compression｜—｜改为候选 [[mcp-vs-cli]] `contrasts` [[rtk-token-compression]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 525d7a39
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 mcp-vs-cli `contrasts` opencli；去掉候选 mcp-vs-cli `contrasts` rtk-token-compression｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 9f320d1c
