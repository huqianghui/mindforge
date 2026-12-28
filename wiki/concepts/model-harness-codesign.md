---
title: "Model-Harness Codesign（模型-Harness 协同设计）"
created: "2026-07-14"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - agent
  - harness
  - model-harness-codesign
  - product-strategy
aliases:
  - "第一方绑定"
  - "First-Party Binding"
  - "Model-Harness Codesign"
  - "模型-Harness 协同设计"
related:
  - "[[model-context-protocol]]"
  - "[[agent-harness]]"
  - "[[harness-engineering]]"
  - "[[agent-loop-architecture]]"
  - "[[meta-harness]]"
  - "[[reinforcement-learning]]"
  - "[[rlvr]]"
---

# Model-Harness Codesign（模型-Harness 协同设计）

## 摘要

当 "Agent = Model + Harness" 成立后，一个战略层问题随之浮现：**模型和 harness 应该由同一方在训练时缝合（第一方绑定），还是由 harness 厂商在推理时逐一适配多个模型（多模型路线）？** 前者的代表是 Claude Code + Claude、Codex/ChatGPT Work + GPT 系列、Gemini CLI + Gemini；后者的代表是 VS Code Copilot、OpenCode。VS Code 官方博客提供了多模型适配成本的第一手证据（per-model prompt × tool × 会话管理的笛卡尔积、必须自建三层评测体系），而第一方绑定的结构性优势在于**对齐发生在训练时**——harness 可作为 RL 环境进入训练分布，第三方永远只能在推理时逆向猜测。这是 Apple（垂直一体化）vs Windows/Android（水平生态）的老故事在 agent 层的重演，两者可能长期共存、各占生态位。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[model-harness-codesign-c01]] Agent = Model + Harness——模型是引擎，harness 是整辆车（可用 · active）
- [[model-harness-codesign-c02]] 多模型适配成本是 per-model prompt × tool × 会话管理的笛卡尔积——"The harness is the product"（可用 · active）
- [[model-harness-codesign-c03]] 第一方绑定的结构性优势在训练时对齐——接口层差异可推理时适配，能力层差异不能（待验证 · active）
- [[model-harness-codesign-c04]] ChatGPT Work 发布印证第一方 harness 泛化路线——Codex 从开发者工具变成通用工作 harness（可用 · active）
- [[model-harness-codesign-c05]] MCP 把工具异构的接入成本转换为治理成本，而治理恰是第一方占优的领域（待验证 · active）
- [[model-harness-codesign-c06]] 垂直一体化与水平生态将长期共存——多模型路线的生态位是选择权、路由红利与评测护城河（待验证 · active）
- [[model-harness-codesign-c07]] 多 agent 编排的路线对垒是"显式图 vs 隐式图"——图的运维才是护城河，历史经验站在显式一边（可用 · active）
- [[model-harness-codesign-c08]] co-design 下沉到硅层——模型+软件栈+芯片同司联合优化；服务端工具全家桶是第一方绑定的隐性福利（可用 · active）
- [[model-harness-codesign-c09]] 搜索挂载点决定覆盖面——挂推理 API 随模型走、挂应用入口只随入口走；能力归属跟请求落点走、不跟产品形态走（可用 · active）
- [[model-harness-codesign-c10]] 多模型阵营内部按"可分解程度"再分层——插件化/自改源码/SDK 分层/协议标准化四种"可拆"实现（可用 · active）
- [[model-harness-codesign-c11]] Codex 的 harness 是按模型条目实例化的——Model/Harness 边界不是一条线而是一张按模型索引的表，co-design 证据从论断层升级到字段层（可用 · active）
- [[model-harness-codesign-c12]] 工具调用形态是一条 Direct → CodeMode → CodeModeOnly 光谱——能力做成「更多的工具」vs 做成「一种语言」（可用 · active）
- [[model-harness-codesign-c13]] 评测开始把 harness 当受控变量——同一个模型换通用 harness，成功率差十个点、成本差几倍；连评测适配层本身都能把成绩拉低一大截（可用 · active）
- [[model-harness-codesign-c14]] 会被后训练吃掉的推理端循环，是验证器便宜、公开、厂商也拿得到的那部分（编译、单测、渲染比对、物理仿真）；留下来的是验证器在自己手里的部分——业务口径、客户数据、专家判断、私有评估集（待验证 · active）
- [[model-harness-codesign-c15]] 流式 computer use 让模型变得不可插拔——截图式 harness 换哪家模型都能跑，流式形态要原生吃视频流、吐动作 token 的模型；在开源流式模型出现前，多模型 harness 路线跟不上（待验证 · active）

**说明本页关联的 Claim**

- [[computer-use]] `grounds` 本页：[[model-harness-codesign-c15]]
- 本页 `extends` [[agent-harness]]：[[model-harness-codesign-c01]]、[[model-harness-codesign-c02]]、[[model-harness-codesign-c04]]、[[model-harness-codesign-c11]]、[[model-harness-codesign-c13]]、[[model-harness-codesign-c15]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c08）
- 2026-11-23：知识差距分析 2026-11-23 落实，新增"harness 当受控变量"一条（Claw-SWE-Bench v2 已读全文，pi-adapted 读模型卡原文）。

- 2026-07-08：《Agent=Model+Harness》文章从 VS Code 博客的第一手证据推出"第一方绑定可能是结构性最优组合"的推论，并列出五个反方论点自我制衡。
- 2026-07-10：ChatGPT Work 发布提供产品级印证——OpenAI 把 Codex harness 泛化为通用工作 harness 并与 GPT-5.6 深度绑定，第一方路线从推论变为可观察的行业动向。
- 2026-07-14：建页。评测体系三层（VSC-Bench→PR 门禁→生产 A/B）的工程细节归口 [[harness-engineering]]，门禁演化（选择性→全量评测）归口 [[meta-harness]]，本页聚焦路线之争本身。
- 2026-08-30：注入硅层 co-design（Jalapeño）与服务端工具全家桶（Computer Use 系列六/七）两组证据——第一方绑定的纵深与隐性福利。
- 2026-08-16：注入 Graph Engineering 讨论的显式图 vs 隐式图对垒（Claude workflows 可审计脚本 vs Codex V2 加密委派）——第一方绑定之外的第二条路线分歧轴："图给人看还是给机器看"。
- 2026-09-12：evolve-wiki 例行复核——"co-design 下沉到硅层"Claim 含 OpenAI 官方原话（"design the full system together"），按官方文档置信度下限规则 0.75→0.8。
- 2026-09-04：注入两条新维度——搜索挂载点决定覆盖面（系列七 Copilot 四挂载点 + Scout 挂靠闭环镜像，"服务端工具全家桶"Claim 的机制细化）与绑定×可分解十字定位（五平台横评，多模型阵营内部的第二维分层）。
- 2026-09-06：注入 Codex Desktop 系列05/06 的最强续证——per-model harness 实例化（九层解剖 + schema 校验语义 + Ultra 委派开关 + shell_type alias 化石修正）与 tool_mode 光谱（Direct↔CodeModeOnly、CodeAct 动机、单一治理入口）。co-design 证据首次达到源码字段级（rust-v0.153.1 逐字段核实），"每模型自带 harness 切片 vs 全局 harness 配多模型"成为本页第一方绑定路线在数据结构层的核心表述。
- 2026-09-12：按 Codex 系列事实性评审修订（09-07，commit 5768895）更正 per-model 实例化 Claim 两处——① Ultra 语义修正：委派能力的开关实为 `multi_agent_version`，Ultra 是 effort 回退（取 `multi_agent_reasoning_effort`）+ 仅 V2 下的委派策略切换器，此前"Ultra=多 agent 委派开关"表述不准确；② alias 化石归因降级：mini shell_type 例证出自本机快照且与官方 models.json 不一致，"代际化石"历史归因标注为推测，Claim 置信度 0.85→0.8。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 2、待定 5、长效 3
- 2026-11-24：/revalidate——确认 3（显式图 vs 隐式图 0.8 → 0.9、搜索挂载点、可分解四型）、修订 2（ChatGPT Work 现为 Chat / Work / Codex 三种体验、GPT-5.5 已退役；tool_mode 分布由"只有最强模型 code_mode_only"变为当代模型整代 code_mode_only）
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 2 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（harness 按模型条目实例化，按 openai/codex main 重核、Ultra 回退代码位置更新）；"co-design 下沉到硅层"拟修订，进 LOOP_STATE 待审
- 2026-12-18：注入"哪些推理端循环会被后训练吃掉"一条（Astra 后训练解读）。
- 2026-12-18：注入流式 computer use 的不可插拔一条（Computer Use 系列十）。

## 关联概念

- [[model-context-protocol]] — `uses` MCP 本身的定义与 runtime 落点
- [[agent-harness]] — `extends` 第一方绑定 vs 多模型适配
- [[harness-engineering]] — `extends` 把 harness 从工程实践议题延伸到产品战略层：引擎和车要不要同厂造
- [[agent-loop-architecture]] — `uses` turn/round/run 三层 tool-calling 循环是 harness 的内核结构，VS Code 与 Claude Code 已收敛
- [[reinforcement-learning]] — `uses` agentic RL 使"模型在自家 harness 里训练"（训练分布对齐）成为第一方优势的技术根基（候选）

## 来源日记

- [[Agent=Model+Harness]] — 核心来源：harness 三职责、per-model 适配成本清单、第一方绑定推论、MCP 治理成本、五个反方论点
- [[2026-07-10-周五]] — ChatGPT Work 发布调研：Codex 并入 ChatGPT 桌面 app，Work/Codex 双模式，印证第一方绑定判断
- [[Graph-Engineering的三重含义]] — 显式图 vs 隐式图路线对垒、"图的运维才是护城河"教训、模型写图的新特征
- [[Codex-Desktop系列05：模型条目里的Harness]] — gpt-6-astra 条目九层解剖：per-model harness 实例化的直接证据
- [[Codex-Desktop系列06：ModelInfo字段手册]] — rust-v0.153.1 源码逐字段核实：alias 化石、tool_mode 光谱、Ultra 语义、审批模型常量
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 推理端循环与训练端内化五维对照、验证器在谁手里决定 harness 的留存价值
- [[Computer-Use与Browser-Use系列10：从轮询到流式]] — 流式形态下模型不可插拔、开源 harness 的时间差

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 model-harness-codesign `extends` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 35ec59cb
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[model-harness-codesign]] `uses` [[model-context-protocol]]｜—｜批准关系 [[model-harness-codesign]] `uses` [[model-context-protocol]]：协同设计把 MCP 当治理面（2026-12-25 第三轮）｜校验 35ec59cb
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 model-harness-codesign `contrasts` meta-harness｜—｜改为候选 [[model-harness-codesign]] `contrasts` [[meta-harness]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e49b717e
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜批准关系 [[model-harness-codesign]] `uses` [[agent-loop-architecture]]｜—｜批准关系 [[model-harness-codesign]] `uses` [[agent-loop-architecture]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 e49b717e
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 model-harness-codesign `uses` reinforcement-learning｜—｜改为候选 [[model-harness-codesign]] `uses` [[reinforcement-learning]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 2f8c89bf
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 model-harness-codesign `contrasts` meta-harness｜—｜退役 [[model-harness-codesign]] `contrasts` [[meta-harness]]：用户判断层面不同：Meta-Harness 在一个 harness 上搜索组合求最好效果，codesign 是模型与 harness 一起训练和推理，同为让 harness 更好但方法不同，不是二选一（2026-12-28 /evolve-wiki 逐条确认）｜校验 14405433
