---
title: "RTK Token Compression"
created: "2026-04-15"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - token-compression
  - cli
  - rust
  - ai-agent
aliases:
  - "RTK"
  - "Rust Token Killer"
related:
  - "[[caveman-token-compression]]"
  - "[[context-engineering]]"
  - "[[mcp-vs-cli]]"
  - "[[meta-harness]]"
  - "[[model-routing]]"
---

# RTK Token Compression

## 摘要

RTK（Rust Token Killer）是一个 Rust 编写的 CLI 代理工具，通过在 AI Coding Agent（如 Claude Code）与底层操作系统之间插入一个透明代理层，对工具调用的输出进行 token 压缩，从而降低 LLM 上下文消耗、减少成本并提升响应速度。核心思路是"不改 Agent、不改 LLM，只压缩中间数据流"——通过 59 个 TOML 配置文件和 38 个 Rust 模块实现可扩展的策略引擎。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[rtk-token-compression-c01]] RTK 通过 CLI 代理实现透明 token 压缩（可用 · active）
- [[rtk-token-compression-c02]] RTK 的策略引擎基于 TOML 配置实现可扩展压缩（可用 · active）
- [[rtk-token-compression-c03]] RTK 代表 Agent 工具链中"中间件"范式（可用 · active）
- [[rtk-token-compression-c04]] RTK 与 Caveman 完全互补，可同时启用覆盖全链路 token 优化（可用 · active）
- [[rtk-token-compression-c05]] RTK 四大过滤策略实现确定性压缩（可用 · active）
- [[rtk-token-compression-c06]] 插在 agent 与工具之间的中间件，失败时必须退化成透传——RTK 三层回退：元命令报错、TOML 过滤器匹配、无匹配则无缓冲原样透传，退出码完整保留，"rtk 任意命令"永远是安全前缀（可用 · active）
- [[rtk-token-compression-c07]] 通用过滤器有天花板，个性化优化要从真实会话历史里找——上游 RTK 提供 discover（找漏压的命令）、learn（CLI 纠错）、verify（过滤器内联测试）、gain（度量），自动生成过滤器的 optimize 是基于它做的个人增强、不在上游主干（可用 · active）
- [[rtk-token-compression-c08]] CLI 输出是为人设计的，对 LLM 大部分是噪声——按命令写专用过滤器比通用压缩有效，测试类输出只在失败时展开，因为通过的用例对下一步决策没有边际信息（可用 · active）
- [[rtk-token-compression-c09]] "为 LLM 设计输出"是新的基础设施需求——代理层是命令行工具原生支持之前的过渡方案；这一层对启动延迟和体积要求苛刻，更适合系统语言；优化之前先要能度量（可用 · active）
- [[rtk-token-compression-c10]] 基于 RTK 的个人增强 rtk optimize 的设计：过滤器可以从会话里的输出样本自动推断——命中率超过六成的噪声模式剔除、八成以上短输出里出现的成功短语生成短路规则、结构化 JSON 输出排除在外，生成后先过语法校验，失败就退回最小过滤器（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[three-layer-token-optimization-c02]] Bash 命令密集的会话里 RTK 的绝对节省量大于 Caveman（可用 · active）

**说明本页关联的 Claim**

- [[caveman-token-compression]] `contrasts` 本页：[[rtk-token-compression-c04]]
- 本页 `contrasts` [[caveman-token-compression]]：[[rtk-token-compression-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 6 条：确认 2（c06 永不阻塞、c08 专用过滤器加稀释限定）、修订 4（c02 去掉过滤器个数；c07 c10 分清上游功能与个人增强 rtk optimize；c09 延迟改为项目自述 25 ms）
- 2026-12-28：/revalidate——确认 1（中间件范式：README 的 hook 改写命令与可插拔 pipeline；上次 2026-11-07 长效）
- 2026-11-24：/extract-knowledge 厚度补抽第二批：RTK 01 +2（为什么压缩率高、为 LLM 设计输出）、RTK 03 +1（过滤器自动推断规则）。
（暂无）
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3、待定 1、长效 1

## 关联概念

- [[caveman-token-compression]] — `contrasts` RTK 压缩 input tokens（工具输出），Caveman 压缩 output tokens（LLM 回复），两者互补
- [[three-layer-token-optimization]] — `part-of` 三层压缩（compact / RTK / Caveman）里压缩工具输出的一层
- [[mcp-vs-cli]] — `contrasts` RTK 选择 CLI 代理而非 MCP 协议，体现了两条工具集成路线的不同取舍（候选）
- [[model-routing]] — `contrasts` RTK 压缩 token 数量，模型路由降 token 单价，两条正交优化轴可叠加

## 来源日记

- [[RTK系列01：Rust-Token-Killer简介]] — 为什么需要 RTK、原理与压缩率
- [[RTK系列02：源码深度解析]] — 三层回退、十大过滤策略、TOML 过滤器 DSL、hook 与安全机制
- [[RTK系列03：个性化优化引擎]] — 个性化优化引擎：基于 RTK 的个人增强 rtk optimize（四个分析器，不在上游主干）
- [[2026-04-14-周二]] — 首次研究 RTK，本地安装试用
- [[2026-04-15-周三]] — 深度源码分析，撰写 RTK 系列 3 篇文章
- [[2026-04-30-周四]] — 与 Caveman 对比，产出三层优化对比文章

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 rtk-token-compression `part-of` three-layer-token-optimization；去掉关系 rtk-token-compression `extends` context-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 088b3a98
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 rtk-token-compression `contrasts` mcp-vs-cli｜—｜改为候选 [[rtk-token-compression]] `contrasts` [[mcp-vs-cli]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e55f247c
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜去掉关系 rtk-token-compression `contrasts` meta-harness｜—｜退役关系 [[rtk-token-compression]] `contrasts` [[meta-harness]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1033212c
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[rtk-token-compression]] `contrasts` [[model-routing]]｜—｜批准关系 [[rtk-token-compression]] `contrasts` [[model-routing]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1033212c
