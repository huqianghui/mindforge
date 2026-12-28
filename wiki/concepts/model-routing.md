---
title: "模型路由（Model Routing）"
created: "2026-06-29"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - model-routing
  - token-optimization
  - cost-optimization
  - mcp
  - coding-agent
aliases:
  - "模型路由"
  - "Model Routing"
  - "任务分级路由"
  - "CodexSaver"
related:
  - "[[llm-serving]]"
  - "[[caveman-token-compression]]"
  - "[[claude-code-agent-subagent]]"
  - "[[mcp-vs-cli]]"
  - "[[rtk-token-compression]]"
  - "[[three-layer-token-optimization]]"
  - "[[system-one-model]]"
  - "[[cost-per-task]]"
---

# 模型路由（Model Routing）

## 摘要

模型路由是 Token 成本优化里和压缩**正交**的第三条轴：压缩（RTK/Caveman）减少 token *数量*，路由降低 token 的 *单价*（$/token）——同样的 token 量花更少的钱。其核心逻辑是「昂贵模型负责判断（reasoning），廉价模型负责执行（volume），永远不混淆两者」：把架构设计/安全审查/复杂推理等高风险任务留给旗舰模型，把写测试/生成文档/代码搜索/样板填充等低风险执行类任务委派给廉价模型（DeepSeek/haiku/本地 Ollama）。CodexSaver（`fendouai/CodexSaver`）是这一范式的代表实现——一个把 OpenAI Codex 变成成本感知任务路由器的 **MCP Server**，因此平台无关（任何支持 MCP 的 Agent 都能接入）。因为路由不动 token 内容，它与压缩可叠加：压缩把总量降 ~78%、再对剩余 60% 流量路由降价，最终成本可到原始的约 12%。本质区别于 Claude Code 的 `model` 参数（Agent 级分级）——MCP 路由是 **task 级细粒度** + 完全自定义规则 + 可接任意第三方/本地模型。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[model-routing-c01]] 压缩与路由是两条正交的 Token 优化轴（可用 · active）
- [[model-routing-c02]] 昂贵模型判断、廉价模型执行——按风险分级而非按能力高低（可用 · active）
- [[model-routing-c03]] 模型路由的价值是 Pattern 而非具体 repo——MCP 让它平台无关（待验证 · active）
- [[model-routing-c04]] 路由不损失信息但引入执行质量与延迟风险（待验证 · active）
- [[model-routing-c05]] 路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是"是否值得打破绑定"（待验证 · active）
- [[model-routing-c06]] 路由判断层三选一：规则匹配做筛子、轻量 LLM 可推理可解释、typed 决策模型给校准过的分布——三者可叠不是二选一（待验证 · active）
- [[model-routing-c07]] 模型和推理强度要放进同一个联合选择——换 effort 能保留前缀缓存、比换模型便宜；分两次问会拼出不合法的组合；用户意图靠显式策略头传递，不能从 effort 值猜；价格未知时禁止按成本降档（待验证 · active）
- [[model-routing-c08]] 产品侧把路由做成"选 effort 不选模型"——Copilot Fusion 按任务在 Single / Cascade / Critique 三种工作方式里选，代价是同一提示两次可能走不同模型组合（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[codex-desktop-architecture-c04]] provider 层是可撬的第三个接入操作面——目录别名 + 本机回环网关可在 Codex 不知情的情况下做透明模型路由；项目级 config 覆盖全局是菜单"选中即回退"的根因（已验证 · active）
- [[prefix-caching-c12]] 缓存不跨模型共享是模型路由的硬约束——切换模型要算历史读取的总账，任务级绑定与最小保持时间由此而来（待验证 · active）

**说明本页关联的 Claim**

- [[codex-desktop-architecture]] `uses` 本页：[[codex-desktop-architecture-c04]]
- [[decision-policy-executor-split]] `implements` 本页：[[model-routing-c05]]
- 本页 `uses` [[system-one-model]]：[[model-routing-c06]]
- [[prefix-caching]] `constrains` 本页：[[model-routing-c07]]、[[prefix-caching-c12]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-05-11：作为 Token 优化系列第三篇，确立路由是区别于压缩（Caveman/RTK）的正交优化轴。
- 2026-09-28：注入 Codex Desktop 系列07 两条 Claim——路由粒度从 task 级子任务分派细化为"任务级绑定 + 缓存总账"（provider 层透明路由是 CodexSaver 之外的第二条实现路径），判断层从"规则"扩展为规则/轻量 LLM/typed 决策模型三选一可叠。页面自 06-29 起首次更新。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、长效 2
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 2（CodexSaver 官方 README 风险分级与三种路由状态；Caveman 把压缩与选模型做成独立开关，正交性成立；78%/12%、16x/56% 仍是估算）

## 关联概念

- [[rtk-token-compression]] — `contrasts` RTK 压缩工具输出（减 token 数量），模型路由降 token 单价，两条正交轴可叠加
- [[three-layer-token-optimization]] — `extends` 三层压缩（compact/RTK/Caveman）之外的第四正交轴；叠加路由后成本可从 ~78% 压缩进一步降到约 12%
- [[mcp-vs-cli]] — `uses` CodexSaver 以 MCP Server 形态实现路由，因此平台无关，是 MCP 集成路线的典型应用（候选）
- [[claude-code-agent-subagent]] — `contrasts` Claude Code 的 `model` 参数是 Agent 级分级，MCP 模型路由是 task 级细粒度控制（候选）
- [[system-one-model]] — `uses` 路由的判断层可以交给不生成文本的 typed 决策模型：封闭候选 + confidence 阈值 + 分层兜底

## 来源日记

- [[Notes/tool/codex/jev-router/README|jev-router README]] — 本机网关的实现取舍：任务级粒度、判断与执行分离、价格为空禁止降档、安装与回滚
- [[effort-design]] — 模型与 effort 联合路由的设计
- [[CodexSaver：基于MCP的模型路由]] — 三范式正交、判断/执行分级、MCP 平台无关、成本分析、风险边界、跨平台适配
- [[Caveman系列02：与RTK对比]] — 压缩双工具的对比，路由作为正交第三范式的定位背景
- [[Codex-Desktop系列07：用Jev做模型与推理强度路由]] — provider 层透明路由、任务级绑定、缓存总账算例、与规则匹配六维/轻量 LLM 八维对比、三类事实边界
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — Copilot Fusion：effort 三档与 Single / Cascade / Critique（2026-11-03）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 model-routing `extends` three-layer-token-optimization｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 965ce354
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[model-routing]] `contrasts` [[caveman-token-compression]]｜—｜批准关系 [[model-routing]] `contrasts` [[caveman-token-compression]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 965ce354
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 model-routing `contrasts` claude-code-agent-subagent｜—｜改为候选 [[model-routing]] `contrasts` [[claude-code-agent-subagent]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8fb0ceca
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[model-routing]] `contrasts` [[rtk-token-compression]]｜—｜批准关系 [[model-routing]] `contrasts` [[rtk-token-compression]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8fb0ceca
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[model-routing]] `uses` [[llm-serving]]｜—｜批准关系 [[model-routing]] `uses` [[llm-serving]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8fb0ceca
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 model-routing `uses` mcp-vs-cli｜—｜改为候选 [[model-routing]] `uses` [[mcp-vs-cli]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 feeef979
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 model-routing `contrasts` caveman-token-compression；去掉关系 model-routing `uses` llm-serving｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 4a911f1d
