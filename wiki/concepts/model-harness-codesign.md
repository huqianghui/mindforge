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

### Claim: Agent = Model + Harness——模型是引擎，harness 是整辆车
- **ID**：model-harness-codesign-c01
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 2026-05-15 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode ："The model is the engine. The harness is the car."

> VS Code 官方博客（2026-05-15）："The model is the engine. The harness is the car."——语言模型只会产出文本，不会编辑文件、执行命令、跑测试。Harness 承担三大职责：① Context assembly（模型能看见什么完全由 harness 决定）；② Tool exposure（声明可调用的工具，工具集按请求动态变化）；③ Tool execution（校验参数、真正执行、格式化结果喂回下一轮）。内核是 turn / round / run 三层的 tool-calling 循环，与 Claude Code 的内循环结构几乎一一对应——行业在 harness 架构上已经收敛。

### Claim: 多模型适配成本是 per-model prompt × tool × 会话管理的笛卡尔积——"The harness is the product"
- **ID**：model-harness-codesign-c02
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode：Claude 用 replace_string_in_file、GPT 用 apply_patch、Gemini 需提醒用 tool-calling、Sonnet 4/4.5/Opus 各有不同 system prompt

> VS Code 第一手清单：Claude 系列用 `replace_string_in_file`、GPT 系列用 `apply_patch`；Gemini 需要专门提醒"用 tool-calling 而不是口头描述"；甚至同一家族内部（Claude Sonnet 4 / 4.5 / Opus）都拿到不同 system prompt。每接入一个新模型都要校验 tool schema、重调参数、完整重跑 agent session 评测。VS Code 团队自述 harness 才是他们花掉大部分工程时间的地方。GPT-5.5 发布后还要拉上 OpenAI 花两周、动用生产流量 A/B 才把这一个模型的 prompt 调到位——"A model release is not the end of the tuning loop"。

### Claim: 第一方绑定的结构性优势在训练时对齐——接口层差异可推理时适配，能力层差异不能
- **ID**：model-harness-codesign-c03
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-07-14
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> per-model 差异分两层：**接口层**（tool 格式、prompt 偏好）harness 可以推理时适配；**能力层**（规划深度、工具选择直觉）由训练分布决定，prompt 工程只能缓解不能补齐。第一方组合的优势不在"适配做得快"而在"根本不需要适配"：① 训练分布对齐——拿自家 harness（真实工具集、system prompt、agent loop）作 RL 环境训模型；② 发布节奏同步——模型和 harness 在同一 release train 上联合调优（对照 VS Code 的乙方姿态：依赖 provider 提前给 checkpoint）；③ 零适配矩阵——省下的工程预算投入单一路径深度。"model 厂商向下做 harness，比 harness 厂商向上做 model 容易得多"。

### Claim: ChatGPT Work 发布印证第一方 harness 泛化路线——Codex 从开发者工具变成通用工作 harness
- **ID**：model-harness-codesign-c04
- **来源**：[[2026-07-10-周五]]
- **首次出现**：2026-07-10
- **最近更新**：2026-11-24
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)、[Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app)、[ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog)

> OpenAI 自 2026-07-09 起把 Codex 桌面 app 并入新的 ChatGPT 桌面 app：左上角菜单分 ChatGPT 与 Codex，ChatGPT 下再用开关切 **Chat**（快速对话）与 **Work**（面向多步任务和成品交付的 agent，能用连接的应用、文档、表格、演示与定时或事件触发任务，对标 Claude Cowork）；**Codex** 是独立视图，保留开发者 agent 体验，历史与 ChatGPT 分开。旧 ChatGPT 桌面 app 改名 ChatGPT Classic，继续收到模型更新，但部分新 agent 功能只在新 app 里。Work 也在网页和手机上运行（云端执行），用量结构与 Codex 相同；GPT-6.1 Sol / Terra、GPT-6 Sol / Luna 这几款模型只在 Work 与 Codex 里提供，普通 Chat 用不到。产品含义：agent 入口和 chat 入口被拆开，Codex harness 从"开发者工具"泛化为"通用工作 harness"，模型与 harness 深度绑定作为第一方产品推出——这是"每家 lab 都想通了同一件事"（OpenAI/Anthropic/Google 均推第一方 harness）的产品级证据。（2026-11-24 修订：原记录写的是 Work / Codex 两个模式、Work 由 GPT-5.6 驱动、Classic 用 GPT-5.5；现行是 Chat / Work / Codex 三种体验，GPT-5.5 已于 2026-10-14 从 ChatGPT、Work 与 Codex 退役。）

### Claim: MCP 把工具异构的接入成本转换为治理成本，而治理恰是第一方占优的领域
- **ID**：model-harness-codesign-c05
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-07-14
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> "MCP 降低适配税"的论点要打折扣：MCP 不是免费的，只是把成本换了形态。① Context 膨胀——每个 server 的 JSON schema + description 注入 prompt，工具异构税变成 context 税；② 描述冲突——协议只标准化了"怎么调用"，没有标准化"怎么描述"，多 server 命名撞车（`search`/`fetch`/`query`）使模型选择准确率下降；③ 治理负担转嫁用户（选装、排查、认证、控量）。第一方内置工具集可做训练时对齐 + 统一文案治理，MCP 工具在任何 harness 里都是"客座"待遇。

### Claim: 垂直一体化与水平生态将长期共存——多模型路线的生态位是选择权、路由红利与评测护城河
- **ID**：model-harness-codesign-c06
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-07-14
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 反方论点至少五个：① 企业采购天然要求 BYOK 和多 provider（渠道属性决定的产品需求）；② 模型竞争红利只有多模型 harness 能兑现（按任务路由）；③ 评测税可转化为护城河（"每个模型在真实工作流里的确切表现"连 model 厂商自己都未必知道）；④ 头部渠道可用流量换 provider 深度合作（GPT-5.5 实验：OpenAI 出 expertise、VS Code 出 harness 数据与生产流量），信息不对称被部分对冲。类比框架：Apple vs Windows/Android 在 agent 层重演。开放问题：随着 agentic RL 把"模型在自家 harness 里训练"变成标配，水平生态能否维持"体验足够接近"——差距拉大则多模型框架被挤压到"企业合规渠道"单一生态位。

### Claim: 多 agent 编排的路线对垒是"显式图 vs 隐式图"——图的运维才是护城河，历史经验站在显式一边
- **ID**：model-harness-codesign-c07
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-11-24
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[Orchestrate subagents at scale with dynamic workflows](https://code.claude.com/docs/en/workflows)（脚本落盘、可编辑重跑、可暂停续跑，脚本内禁用 `Date.now()` / `Math.random()` 以保证重跑时重复同样的 `agent()` 调用）；[Multi-agent | OpenAI API](https://developers.openai.com/api/docs/guides/responses-multi-agent)（multi-agent 已成为 Responses API 托管能力，`agent_message` 以加密内容传递，指南写明"需要固定、确定性执行图"时不适用）；两份都是官方一手文档，置信度 +0.1

> 两家第一方 harness 在多 agent 编排上路线截然相反：**Claude Code dynamic workflows 走显式图**——模型现写 JavaScript 编排脚本由运行时确定性执行，脚本可检查、可 git 提交、可重跑、可断点 resume，人能看到、改、重放整张图；**Codex Multi-agent V2 走隐式图**——图存在于运行时动态委派中（Symphony 规范："给 agent 目标而非严格转移"），且 2026-07 OpenAI 把 agent 间指令**加密**，本地 rollout 历史、trace、父侧审计面全部失去人类可读文本（The Register 报道）。上一轮框架竞争的教训直接适用：AutoGen vs LangGraph 的胜负手不在图的表达力（都能表达），而在生产运行时——LangGraph 赢在 durable execution、类型化状态、human-in-the-loop、可观测性四件与"图"无关的事。**图好画，图的运维才是护城河**；Codex V2 的加密恰在牺牲上一轮的获胜要素，是其战略风险。另一共同新特征：图的作者从开发者变成模型本身（graph-max 技巧、模型现写编排脚本），图从"软件资产"变成"随用随弃的中间产物"——画图成本坍缩到接近零，生命周期从项目级缩到任务级。

### Claim: co-design 下沉到硅层——模型+软件栈+芯片同司联合优化；服务端工具全家桶是第一方绑定的隐性福利
- **ID**：model-harness-codesign-c08
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-12
- **置信度**：0.8
- **状态**：stale

> 两条独立证据延伸第一方绑定路线的边界：① **硬件层**（Jalapeño）——模型、推理软件栈（continuous batching/KV Cache/prefill-decode 分离）、芯片架构由 OpenAI 一家联合优化，官方原话 "design the full system together"；头部模型厂商自研 ASIC 成趋势后，co-design 的纵深从 model+harness 拉长到 model+软件栈+硅。② **服务端工具层**（Computer Use 系列六/七实证）——web search、code execution、computer use runtime 都长在第一方服务端：Claude Code 换到 Bedrock/Vertex/Databricks 代理后 `web_search` 声明无人执行、Codex CLI 无 `@oai/sky` runtime；第一方闭环产品"天然自带"这些能力，多模型适配路线省下绑定、付出的是每个服务端工具都要在客户端重新长一遍（Tavily MCP/Orca 补位）。连微软给自家 Copilot agent 层补搜索都走"Tavily+用户自带 key"，坐实了平台不为开放工具层垫付成本的商业逻辑。

### Claim: 搜索挂载点决定覆盖面——挂推理 API 随模型走、挂应用入口只随入口走；能力归属跟请求落点走、不跟产品形态走
- **ID**：model-harness-codesign-c09
- **来源**：[[Computer-Use与Browser-Use系列七：搜索与浏览器操作的分界]]
- **首次出现**：2026-08-30
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[Responsible use of GitHub Copilot Chat in your IDE](https://docs.github.com/en/copilot/responsible-use/chat-in-your-ide)（IDE 里经 `@github` 参与者才能用 Bing，且需管理员开启）；[Improved web search in Copilot on github.com](https://github.blog/changelog/2026-02-25-improved-web-search-in-copilot-on-github-com)（github.com 上部分模型改用模型自带搜索，其余仍走 Bing）

> Copilot 同一产品内演示了四种搜索挂载点：`@github #web`（应用层，Bing 执行器钉死在 chat participant 服务端管道，agent 循环够不着）→ "Web Search for Copilot" 扩展（客户端工具层补裂缝，微软自家出品却由 Tavily 驱动、用户自带 key）→ model-native search（推理层，2026-02 起对 GPT-5.x 系启用，agent 循环天然继承）→ Azure Grounding with Bing（执行在服务端、账单在用户侧的第三计费形态）。规律：**挂载点越靠上层覆盖面越窄**，同一产品内部越容易出现"这里有、那里没有"的裂缝；`#web`→Tavily 扩展→model-native 的时间线就是挂载点一路下移、覆盖面扩大的过程。Microsoft Scout 提供第三形态镜像：本地 harness 整体挂靠 GitHub Copilot 闭环（烧 Copilot credits、继承模型目录），web research 开箱即用——与 Codex + Azure 把请求指出闭环、工具随之断供恰成镜像，**能力归属跟请求落点走、不跟产品形态走**在两个方向都成立。

### Claim: 多模型阵营内部按"可分解程度"再分层——插件化/自改源码/SDK 分层/协议标准化四种"可拆"实现
- **ID**：model-harness-codesign-c10
- **来源**：[[Agent-Harness五平台对比]]
- **首次出现**：2026-08-31
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)（仍是 developer preview、everything-is-a-plugin、基于 Cordis）；[earendil-works/pi](https://github.com/earendil-works/pi)（原 badlogic/pi-mono 迁来，"minimal, extensible"，不内置子 agent 与 plan mode、让 pi 自己造或装包）；[OpenHands/software-agent-sdk](https://github.com/OpenHands/software-agent-sdk)（SDK 与远程 agent server 分层）；[aaif-goose/goose](https://github.com/aaif-goose/goose)（已迁入 Linux 基金会下的 Agentic AI Foundation，拆出可复用组件库 oi-kit，扩展仍走 MCP、对外走 ACP）。四种"可拆"方式不变，只有归属变了，置信度不动

> 五平台横评给绑定光谱补了第二维：绑定 × 可分解的十字定位。Codex 绑定深 + 不可拆（体验最完整、控制权最少，loop 与 session 存储不可替换）；多模型阵营内部按可分解方式分四型——**dsh** 插件化（Cordis 内核 + capability seams，loop 也是插件，sub-agent seam 五 provider 含 Codex/Claude Code）；**pi** 极简内核可自改（primitives not features，空 system prompt + 四工具，self-modifying 一等公民）；**OpenHands** SDK 分层（agent 逻辑/远程沙箱/接口层解耦，拆的粒度是架构层而非能力件）；**Goose** 协议标准化（extension 即 MCP server，把拆解外包给 MCP/ACP 标准）。选型核心判据不是功能清单，而是"你要对 harness 拥有多大控制权、控制发生在哪一层"。

### Claim: Codex 的 harness 是按模型条目实例化的——Model/Harness 边界不是一条线而是一张按模型索引的表，co-design 证据从论断层升级到字段层
- **ID**：model-harness-codesign-c11
- **来源**：[[Codex-Desktop系列05：模型条目里的Harness]]、[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-29
- **置信度**：0.8（九层解剖与 alias 归一化为 rust-v0.153.1 源码逐字段核实；alias"化石"的历史归因为推测、shell_type 例证与官方源存在快照不一致——2026-09-12 按系列05/06 事实性修订降级）
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-29 确认——依据：openai/codex main（8b2a4a4）[`codex-rs/models-manager/models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json) 中 gpt-6-astra 仍是 `multi_agent_version: v2`、`multi_agent_reasoning_effort: xhigh`、`tool_mode: code_mode_only`，`model_messages` 仍带 collaboration_modes / auto_review / multi_agent / guardian_v2 / confirmation_policies 等 harness 层；[`core/src/session/multi_agents.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/session/multi_agents.rs) `effective_multi_agent_mode()` 首行仍判 V2、Ultra 时取 Proactive；Ultra 的 effort 回退现位于 [`protocol/src/openai_models/reasoning_effort.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models/reasoning_effort.rs) `resolve_reasoning_effort()`（原 client.rs:188-200 已迁移，逻辑不变）；当前 models.json 所有条目 shell_type 均为 `shell_command`，与"alias 已归一化"一致

> `gpt-6-astra` 的 catalog 条目九层解剖：真正属于 Model 的只有能力层（context window、modalities、reasoning levels）；完整系统提示词、工具形态（`shell_type`/`tool_mode`/`apply_patch_tool_type`）、治理四件套（auto_review / guardian_v2 / confirmation_policies / collaboration_modes）、多 agent 编排协议（root/subagent 角色 prompt）、上下文管理机制 prompt（truncation/auto-compact）、持久模式规范、商业分发矩阵（22 个 plan）全部是 harness 行为，全部随模型条目分发。推论三条：① Codex"每个模型自带一套 harness 切片"vs Claude Code"一套全局 harness 配多个模型"，是第一方绑定在数据结构层的两种架构哲学；② schema serde 严格校验的本质是**拒绝启动行为未定义的 agent**——条目是行为定义不是元数据，缺字段等于某层行为未定义；③ Ultra 不是更深的推理档，也不是委派开关——选 Ultra 时实际推理档回退到 `multi_agent_reasoning_effort`（client.rs:188-200，astra 配 `xhigh`），且仅当模型 `multi_agent_version=V2` 时才把委派策略从 ExplicitRequestOnly 切到 Proactive（multi_agents.rs `effective_multi_agent_mode()` 首行判 V2）——**委派能力的开关是 `multi_agent_version`，Ultra 是 V2 之下的 effort 回退 + 策略切换器**。关于 `shell_type`：`shell_command`/`local`/`default` 是 `UnifiedExec` 的 serde alias、运行时行为已归一化（源码事实）——co-design 的证据不是"两个模型用两种 shell 工具"；但两点证据边界要守住：mini `shell_command` 的例证出自本机 Azure catalog 快照，官方 rust-v0.153.1 models.json 中 mini 已是 `unified_exec`（快照取值来源待考）；"字段值差异记录各模型当年训练的工具形态、alias 是咬合史化石"是**推测**，无源码注释或文档直接证实。这也回答了"为什么第三方模型接进第一方 harness 总差口气"：接上的只是推理端点，接不上的是九层里剩下的八层。

### Claim: 工具调用形态是一条 Direct → CodeMode → CodeModeOnly 光谱——能力做成「更多的工具」vs 做成「一种语言」
- **ID**：model-harness-codesign-c12
- **来源**：[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[openai/codex `openai_models.rs`](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/openai_models.rs)（`ToolMode { Direct, CodeMode, CodeModeOnly }` 仍在）；[openai/codex `models.json`](https://github.com/openai/codex/blob/main/codex-rs/models-manager/models.json)（内置目录里 GPT-5.6 及之后的 Sol / Terra / Luna / Astra 全部是 `code_mode_only`，只剩 gpt-5.5 不设 tool_mode）

> Codex `tool_mode` 有三个值：`direct`——每个工具独立 function call；`code_mode_only`——工具**只能**通过写 JavaScript 在 node_repl（App bundle 内置的真 Node.js 24 运行时）里 `await` 调用，连 shell 也是被编排者（`await functions.exec(...)`，node_repl 是编排者、exec 是被编排的工具）。设计动机是 CodeAct 论点：JSON function call 只能表达扁平调用串、表达不了控制流，代码一次完成"调 A→过滤→喂 B"省 round-trip 与 token（中间结果留在 JS 变量不进上下文）、`Promise.allSettled` 即原生并行；把 shell 也包进 JS 是为了**单一治理入口**——所有危险操作统一表现为"一段代码"，审批模型只需盯一个咽喉（`node_repl_auto_review_required` 的设计动机）。Claude Code 站在 Direct 端：几十个专用离散工具点名直调、per-tool 权限天然清晰，代价是复杂编排费 round-trip。两端不是对错而是取舍：**Claude Code 把能力做成「更多的工具」，Codex 给最新模型把能力做成「一种语言」**——工具调用形态本身也是 per-model co-design 的对象。分布在变：2026-09 时只有最强的 gpt-6-astra 是 `code_mode_only`、mini 类老模型走 `direct`；到 2026-11，Codex 内置模型目录里 GPT-5.6 及之后的当代模型（Sol / Terra / Luna / Astra 各代）全部标 `code_mode_only`，`direct` 只留给不设 tool_mode 的旧模型（gpt-5.5）——OpenAI 是整代切到 CodeModeOnly 端，而不是只给最强模型开。

### Claim: 评测开始把 harness 当受控变量——同一个模型换通用 harness，成功率差十个点、成本差几倍；连评测适配层本身都能把成绩拉低一大截
- **ID**：model-harness-codesign-c13
- **来源**：[Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks](https://arxiv.org/abs/2606.12344)（v2）、[harness-hub/Qwen3.8-27B-pi-adapted 模型卡](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论

> Claw-SWE-Bench 用 350 个真实 issue（8 种语言、43 个仓库）和一套统一的适配协议，把通用 harness 放在同样的提示、运行预算、工作区约定和补丁提取方式下比较；v2 是 7 个 harness × 3 个模型、每个配置跑三遍取平均（v1 只有 5 个 harness × 2 个模型、单次运行，引用时注意版本）。以 GLM 5.1 为例，Pass@1 从 GenericAgent 的 62.9% 到 Hermes Agent 的 73.1%，总成本从 86 美元到 525 美元；DeepSeek-V4.1-Flash 下 Hermes Agent 以 36 美元做到 81.7%。适配层的影响更大：同一个 GLM 5.1，裸适配器 Pass@1 只有 19.3%（69.1% 的补丁打不上），完整适配器是 71.2%。HF 上同期出现反方向的证据：针对 pi harness 用强化学习训的 LoRA，关掉思考时 Terminal-Bench 2.1 从 39.5% 到 55.8%、SWE-bench Pro 难题集从 39.2% 到 64.7%，但模型卡的数字全部在 pi harness 下测得，换 harness 是否保留收益没有给。两边合起来：模型和 harness 的成绩是成对的，单报一个模型的分数不说 harness，信息是残缺的。与 [[meta-harness]] 里"同一模型换一层 harness 排名可跳 28 位"一致。

### Claim: 会被后训练吃掉的推理端循环，是验证器便宜、公开、厂商也拿得到的那部分（编译、单测、渲染比对、物理仿真）；留下来的是验证器在自己手里的部分——业务口径、客户数据、专家判断、私有评估集
- **ID**：model-harness-codesign-c14
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.5
- **状态**：active
- **证据类型**：理论

> 推理端多轮循环（harness）和训练端内化（后训练）的差别：搜索成本前者每次调用的用户付、后者训练一次所有用户摊；验证器前者每次推理都跑、后者只在训练时跑；能力前者存在 harness 代码和 prompt、后者存在权重；换模型后前者循环还在但要重调、后者能力随权重走、harness 可以变薄；前提前者是验证器能在线跑得起、后者是能大规模离线跑。CodingDINO 证明渲染比对这类循环能压进 27B 模型（单次保留 85.4%，见 [[rejection-sampling-finetuning]]），厂商更有理由做。由此本页"第一方绑定的优势在训练时对齐"会继续扩大；对做 harness 的人，评估集是唯一不会被下一个模型版本抹掉的资产。解读视频给的"简单 harness 窗口期 6~12 个月"是推断，未采信具体时长；哪些循环会先被内化也是作者判断，待后续模型版本验证。

### Claim: 流式 computer use 让模型变得不可插拔——截图式 harness 换哪家模型都能跑，流式形态要原生吃视频流、吐动作 token 的模型；在开源流式模型出现前，多模型 harness 路线跟不上
- **ID**：model-harness-codesign-c15
- **来源**：[[Computer-Use与Browser-Use系列十：从轮询到流式]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.4
- **状态**：active
- **证据类型**：理论

> Skydive 由 GPT-6.1 Terra 驱动；"只能用 Terra、不开放换模型"出自文章转述，2026-12-18 在 Meet Skydive 正文里没有找到这句（可能在 Help Center，未核对）。本页"第一方绑定的结构性优势在训练时对齐"又推进一格：能力层差异推理时适配不了，而流式输入输出本身就是能力层。作者估计开源 harness 有一年上下的时间差，这是推测；Realtime API 当前只有音频，没有公开模型能吃视频流出动作流。

## 冲突与演进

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
- [[meta-harness]] — `contrasts` 选择性评测门禁（人肉标签挑敏感改动）vs 全量评测体制（每个变体都评）；门禁守护 harness vs 门禁驱动 harness
- [[reinforcement-learning]] — `uses` agentic RL 使"模型在自家 harness 里训练"（训练分布对齐）成为第一方优势的技术根基

## 来源日记

- [[Agent=Model+Harness]] — 核心来源：harness 三职责、per-model 适配成本清单、第一方绑定推论、MCP 治理成本、五个反方论点
- [[2026-07-10-周五]] — ChatGPT Work 发布调研：Codex 并入 ChatGPT 桌面 app，Work/Codex 双模式，印证第一方绑定判断
- [[Graph-Engineering的三重含义]] — 显式图 vs 隐式图路线对垒、"图的运维才是护城河"教训、模型写图的新特征
- [[Codex-Desktop系列05：模型条目里的Harness]] — gpt-6-astra 条目九层解剖：per-model harness 实例化的直接证据
- [[Codex-Desktop系列06：ModelInfo字段手册]] — rust-v0.153.1 源码逐字段核实：alias 化石、tool_mode 光谱、Ultra 语义、审批模型常量
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 推理端循环与训练端内化五维对照、验证器在谁手里决定 harness 的留存价值
- [[Computer-Use与Browser-Use系列十：从轮询到流式]] — 流式形态下模型不可插拔、开源 harness 的时间差

