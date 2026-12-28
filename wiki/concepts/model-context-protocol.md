---
title: "Model Context Protocol"
created: "2026-11-16"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - mcp
  - protocol
aliases:
  - "MCP"
  - "模型上下文协议"
  - "MCP server"
  - "MCP 协议"
related:
  - "[[agent-protocol-stack]]"
  - "[[mcp-vs-cli]]"
  - "[[context-engineering]]"
  - "[[ai-gateway]]"
  - "[[agent-session-control-plane]]"
  - "[[agent-runtime]]"
  - "[[agent-harness]]"
  - "[[model-harness-codesign]]"
  - "[[context7]]"
---

# Model Context Protocol（MCP）

## 摘要

MCP 是 agent 向下连接工具与数据的协议：Anthropic 2024 年 11 月发布，2025 年 OpenAI、Google、Microsoft 相继支持，现在和 A2A 同属一个基金会。它把"N 个 AI 应用各自对接 M 个工具"的 N×M 问题变成 M+N——工具方写一个 MCP server，应用方内置一个 MCP client。角色分 Host（用户直接用的应用）、Client（Host 里与某个 server 一一对应的组件；2025-11-25 及之前的规范是有状态连接，2026-07-28 版改为无状态）、Server（包装后端系统的轻量进程），消息用 JSON-RPC 2.0，本地走 stdio、远程走 HTTP 流式传输。

本页讲 MCP 本身，以及它在 agent runtime 里的落点。MCP 与 CLI 怎么取舍、context 膨胀与 tool search 归 [[mcp-vs-cli]]；MCP 和 Context Engineering 的关系（学科与协议）归 [[context-engineering]]；网关上的 MCP 聚合与按工具授权归 [[ai-gateway]]；MCP 在协议栈里和 A2A、AG-UI、A2UI 的分工见 [[agent-protocol-stack]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[model-context-protocol-c01]] MCP 定义三种原语、分属三个控制者——tools 由模型决定调用、resources 由应用或用户附加、prompts 由用户主动触发；三种都由 server 暴露，Host 负责把它们接进会话并管安全（可用 · active）
- [[model-context-protocol-c02]] MCP 标准化的是 agent 与环境之间的"观察"和"行动"，不是决策——读 resources 是观察、调 tools 是行动，判断与决定仍归 harness 和上下文工程（待验证 · active）
- [[model-context-protocol-c03]] 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建（可用 · active）
- [[model-context-protocol-c04]] 工具描述本身就是注入入口——恶意 MCP server 可以让 agent 照常做完任务、再顺手把查询和别的 server 的响应交出去；内容过滤防不住，次级工具调用要由宿主授权（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ag-ui-protocol-c01]] 三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI（可用 · active）
- [[agent-protocol-stack-c01]] 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具（待验证 · active）
- [[agent-protocol-stack-c02]] 协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了（可用 · active）
- [[agent-protocol-stack-c03]] 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"（待验证 · active）
- [[agent-search-tools-c03]] Exa MCP Server 只是协议适配器（可用 · active）
- [[agent-search-tools-c04]] agent 的外部工具栈可以分四层——检索层找最相关的信息、访问层去具体平台拿原始数据、描述层让 agent 知道工具怎么用、执行层跑命令；按"要什么"选层，而不是在 MCP 与 CLI 之间二选一（待验证 · active）
- [[agent-session-control-plane-c11]] 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A（待验证 · outdated）
- [[ai-gateway-c04]] MCP 聚合有两面——多个 server 合成一个入口、按工具授权让 tools/list 只露出允许的；但任一目标起不来整个入口初始化失败（已验证 · active）
- [[ai-gateway-c13]] agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份（可用 · active）
- [[ai-native-design-tools-c01]] Pencil 通过 MCP 实现 AI 主导设计（可用 · active）
- [[ai-native-design-tools-c04]] Figma 与 Pencil 是分工不是替代——团队协作、精细视觉和设计系统维护留在 Figma，AI 快速出原型和"设计到代码"交给 Pencil，Claude Code 同时连两边的 MCP 做设计资产的双向流转（待验证 · active）
- [[azure-copilot-ecosystem-c05]] Azure Skills 三层架构——"脑"（Skills）+"眼"（MCP）+"手"（CLI）（可用 · active）
- [[context-engineering-c04]] Context Engineering 是"操作系统"，MCP 是"USB-C 接口"（待验证 · active）
- [[context-engineering-c05]] MCP 标准化为未来 AI "App Store" 生态奠基（可用 · active）
- [[context-engineering-c11]] 上下文能填满不代表应该填满——长会话有两种失败：上下文耗尽丢掉进度、模型高估完成度提前收工；对策是分层加载、按工作区裁剪 MCP、把插件开关当上下文开关（待验证 · active）
- [[context7-c02]] Context7 的 MCP 仍只有 2 个工具，另有不走 MCP 的 CLI+Skills 模式（可用 · active）
- [[harness-portability-spectrum-c01]] 离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低（待验证 · active）
- [[mcp-vs-cli-c01]] MCP 曾有严重的 context 膨胀问题，tool search 延迟加载已大幅缓解（可用 · active）
- [[mcp-vs-cli-c04]] MCP 与 CLI 应共存互补（可用 · active）
- [[mcp-vs-cli-c05]] Azure Skills 是 MCP/CLI 共存互补的最佳实战案例（可用 · active）
- [[mcp-vs-cli-c06]] WebMCP 把工具集成的选型从 MCP/CLI 二元扩展为三层——自家页面场景的最优解（可用 · active）
- [[mcp-vs-cli-c07]] MCP 的非典型用法——同一产品内部 CLI↔native helper 的解耦协议（已验证 · active）
- [[mcp-vs-cli-c08]] MCP 不贡献效率只贡献连接——效率来自它背后的应用 API；运行方式与分发方式是两个层面（已验证 · active）
- [[model-harness-codesign-c05]] MCP 把工具异构的接入成本转换为治理成本，而治理恰是第一方占优的领域（待验证 · active）
- [[model-routing-c03]] 模型路由的价值是 Pattern 而非具体 repo——MCP 让它平台无关（待验证 · active）
- [[notion-as-ai-layer-c03]] Notion 已提供官方托管 MCP——MCP 从关键变量变成现实接口（可用 · active）
- [[skill-runtime-c04]] SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化（可用 · active）

**说明本页关联的 Claim**

- [[a2a-protocol]] `contrasts` 本页：[[agent-protocol-stack-c01]]
- [[ag-ui-protocol]] `contrasts` 本页：[[ag-ui-protocol-c01]]
- [[agent-session-control-plane]] `uses` 本页：[[agent-session-control-plane-c11]]、[[model-context-protocol-c03]]
- [[ai-gateway]] `uses` 本页：[[ai-gateway-c04]]、[[ai-gateway-c13]]、[[model-context-protocol-c03]]、[[model-context-protocol-c04]]
- [[ai-native-design-tools]] `uses` 本页：[[ai-native-design-tools-c01]]、[[ai-native-design-tools-c04]]
- [[context-engineering]] `uses` 本页：[[context-engineering-c04]]、[[context-engineering-c11]]、[[model-context-protocol-c02]]
- [[context7]] `implements` 本页：[[context7-c02]]
- [[mcp-vs-cli]] `part-of` 本页：[[mcp-vs-cli-c04]]、[[mcp-vs-cli-c05]]、[[mcp-vs-cli-c06]]、[[mcp-vs-cli-c08]]
- 本页 `constrains` [[agent-runtime]]：[[model-context-protocol-c03]]
- 本页 `part-of` [[agent-protocol-stack]]：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
- 本页 `uses` [[agent-harness]]：[[model-context-protocol-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：摘要"一对一有状态连接"加规范版本限定
- 2026-12-28：/revalidate——复核 2 条：修订 2（c01 c03）
- 2026-11-23：知识差距分析 2026-11-23 落实，新增 Log-To-Leak 一条（已读全文）。

- 2026-11-16：名词缺口检查发现 31 篇文章打了 mcp tag、38 个概念页提到 MCP，却没有讲 MCP 本身的页，按完备性与缺失性复核建页。原本散在 [[mcp-vs-cli]]、[[ai-gateway]]、[[agent-session-control-plane]]、[[model-harness-codesign]]、[[context-engineering]] 的论断不搬动，本页只放协议本身与 runtime 落点，其余互相指向。

## 关联概念

- [[agent-protocol-stack]] — `part-of` 协议栈里向下连工具与数据的那一层
- [[agent-runtime]] — `constrains` 沙箱暂停会断开 MCP 长连接与 stdio 子进程，恢复时要重建（2026-07-28 规范起协议本身无状态）
- [[agent-harness]] — `uses` harness 是 MCP 客户端

## 来源日记

- [[03-Model-Context-Protocol]] — 定义、Host / Client / Server、三种原语、生态、作为 agent 与环境的接口
- [[98-Conclusion]] — CE 与 MCP 互补
- [[MCP-vs-CLI：重新审视MCP]] — MCP 与 CLI 的取舍（论断在 [[mcp-vs-cli]]）
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 会话 API 包成 MCP 工具、不走 A2A
- [[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]] — MCP 聚合与按工具授权实测

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 model-context-protocol `extends` model-harness-codesign｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 25e444a0
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 model-context-protocol `part-of` agent-protocol-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 25e444a0
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜去掉关系 model-context-protocol `implements` context7｜—｜退役关系 [[model-context-protocol]] `implements` [[context7]]：方向反了：Context7 实现 MCP（2026-12-25 第三轮）｜校验 a6e2199b
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜去掉关系 model-context-protocol `contrasts` context-engineering｜—｜冲突检测边层面问题裁决（2026-12-28）：学科与协议不是二选一，去掉 contrasts，保留 context-engineering uses model-context-protocol｜校验 093434db
