---
title: "Agent Harness"
created: "2026-11-16"
updated: "2026-12-13"
tags:
  - wiki
  - concept
  - agent
  - harness
  - agent-runtime
aliases:
  - "Harness"
  - "agentic harness"
  - "Agent = Model + Harness"
  - "编码 harness"
  - "coding harness"
related:
  - "[[codex-desktop-architecture]]"
  - "[[harness-engineering]]"
  - "[[agent-framework]]"
  - "[[agent-runtime]]"
  - "[[harness-portability-spectrum]]"
  - "[[model-harness-codesign]]"
  - "[[agent-session-control-plane]]"
  - "[[agent-sandbox]]"
  - "[[agent-infra-three-layers]]"
  - "[[agent-platform]]"
  - "[[claude-code-memory-system]]"
  - "[[copilot-studio-harness-selection]]"
  - "[[meta-harness]]"
---

# Agent Harness

## 摘要

`Agent = Model + Harness`。Harness 是把模型变成能干活的 agent 的那套软件：agent loop、工具路由、上下文管理、权限、重试与验证。它是**运行期的实体**——用 framework 搭出来（LangGraph 写完 loop、规划、工具调用和审批就得到一个 harness），或者拿别人搭好的成品（Claude Code、Codex、GitHub Copilot、OpenCode、Pi）。

Harness 面向模型，决定 agent 怎么思考和行动；framework 面向开发者，是造 harness 的材料（[[agent-framework]]）；runtime 面向基础设施，把 harness 当成一个被托管、可替换的进程（[[agent-runtime]]）。三者常被混用，本页讲 harness 是什么、归谁、和另外两层的边界在哪；怎么把 harness 做好（评测、控制论、五大支柱）归 [[harness-engineering]]，资产换 harness 能否存活归 [[harness-portability-spectrum]]，第一方绑定还是多模型归 [[model-harness-codesign]]，平台怎么从外面驱动 harness 归 [[agent-session-control-plane]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-harness-c01]] OpenForge 给出 harness 的正式学术定义——orchestration scaffold，Agent = Model + Harness + Environment 三元结构（可用 · active）
- [[agent-harness-c02]] Agent framework 是 dev-time 概念，harness 是 run-time 实体——framework 是"造 harness 的工具包"（待验证 · active）
- [[agent-harness-c03]] Harness 面向 model，Agent Runtime 面向 infra——runtime 是同心圆外侧的正交承载层（待验证 · active）
- [[agent-harness-c04]] Harness 不单列一层——Framework 是材料、Harness 是成品，Runtime 把它当作可替换的进程托管（待验证 · active）
- [[agent-harness-c05]] harness 按"归谁、能不能改"分三类，选 framework 还是直接选 harness 看任务形态——harness SDK 把能干活的 agent 放进应用，framework 让你用 agent 搭出应用（待验证 · active）
- [[agent-harness-c06]] Copilot Studio 把 harness 与 runtime 打包出售——选 harness 即选 runtime，依赖管理被扩展点取代（可用 · active）
- [[agent-harness-c07]] 编排接入别家 agent 的镜像两式——dsh "loop 内挂 sub-agent" vs OpenHands "loop 外包住执行体"（可用 · active）
- [[agent-harness-c08]] harness 的职责边界——单轨执行器不含搜索编排：并行候选、分支比较、预算分配在 harness 之外（待验证 · active）
- [[agent-harness-c09]] Claude Code 的设计潜台词是"强模型、弱规则"——loop 不做决策、Memory / Rules / Skills 都只是递到模型面前的建议，hooks 是唯一绕过模型的确定性控制点，permission 留给高风险动作的人工确认（待验证 · active）
- [[agent-harness-c10]] 经 ACP 接入宿主的外部 Agent 带着自己的模型、工具、权限和账号进来——宿主提供上下文、对话界面和改动审查，但管不住 Agent 自己的审批设置：本身不做工具确认的 Agent，宿主怎么设都直接执行（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[advantage-function-c03]] 用不用 advantage 是 Harness 与 RL 的分水岭——reward 用法光谱（可用 · active）
- [[agent-framework-c04]] 编排正从平台上的可视化产品回到 framework 的代码层——Foundry Workflows 退役后官方指引移回 Microsoft Agent Framework 的代码级 workflow；framework 搭外层确定性流程，开放式的那一步交给 harness（可用 · active）
- [[agent-infra-three-layers-c02]] 每种选择都在三层上定死了几格——锁定看两个维度：harness 自己搭还是现成的、runtime 自己运营还是平台托管（待验证 · active）
- [[agent-loop-architecture-c03]] TodoWrite 是 harness 的 planning 机制（可用 · active）
- [[agent-loop-architecture-c07]] agent loop 不是什么——exploration policy/搜索编排不在现有 coding agent 的 harness 里（待验证 · active）
- [[agent-platform-c08]] 一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外（可用 · active）
- [[agent-sandbox-c09]] 多租户平台上 harness 自身也当不可信——编码 harness 连同工具与工作区整个放进 Kata、沙箱内免确认运行；判断标准不按命令分，而按"内容是否由模型 / 不可信数据决定 + 能碰到什么"（待验证 · active）
- [[agent-sandbox-c24]] coding agent 身边同时有四种"沙箱"，墙的位置与归属完全不同、彼此不替代——harness 终端沙箱（本机策略级）、桌面应用内置 VM、厂商托管的云端沙箱、自己掌控的云上沙箱（可用 · active）
- [[agent-session-control-plane-c03]] 控制面靠每个 harness 一个适配器驱动多种编码 CLI——拼命令行、解析输出成统一事件流、记住原生会话 ID；弹出确认即判本轮失败（待验证 · active）
- [[agent-session-control-plane-c05]] 自己写一个最小控制面只需四块——会话 API、状态库、runner、一个 harness 适配器；难的是贯穿所有组件的"先落盘再执行、重启能接着做、结果不确定不盲目重放"（待验证 · active）
- [[agent-session-control-plane-c10]] 控制面和沙箱后端之间只约定一个 provider 接口——必选分配与执行一轮，可选 checkpoint / 暂停 / 恢复 / 重建 / 中止 / 改出站权限，每个操作带持久操作 ID 可重放；后端可换，harness 适配留在控制面（可用 · active）
- [[agent-session-control-plane-c11]] 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A（待验证 · outdated）
- [[agent-session-control-plane-c13]] harness 弹出的确认不转发到渠道——先分清是 harness 自带的交互提示（配置关掉）还是真缺能力（授能力后重跑），再用权限档位、计划阶段一次性审批、预检和带检查点的失败把权限问题挪到执行前（可用 · active）
- [[agent-zero-c03]] Agent Zero 的核心问题是 Harness 太弱——自由 ≠ 稳定（待验证 · active）
- [[computer-use-c07]] 服务端工具断供要分两层判断——端点层有无执行器 × harness 层肯不肯发声明，断供点越上游可补位层越少（可用 · active）
- [[computer-use-c11]] 断供框架的第三层是治理层——harness 的隐藏模型调用跟 provider 走，接第三方要盘点全部模型调用而非只主模型（已验证 · active）
- [[computer-use-c23]] 流式之后 harness 五处变、三处不变——变的是接口（请求应答变双向流）、时钟归属、harness 收缩为采集注入驱动 + 低延迟传输 + 同步安全门、观察策略消失（按时间计费）、模型不可插拔；不变的是执行器在本地要两项系统权限、动作成功不等于效果达成、上限在被操作的应用（待验证 · active）
- [[context-projection-c02]] Selection Layer 是当前 Harness 工具生态的最大瓶颈（待验证 · active）
- [[copilot-studio-c06]] 浏览器里的 managed app 能同步调标准 harness 的已发布 agent（ExecuteCopilotAsyncV2 + 占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用、Copilot Chat 未测；反方向——人在 Teams / M365 Copilot 里直接问 agent——仍是常规用法（已验证 · active）
- [[copilot-studio-harness-selection-c01]] harness 建后不能互转，是建 agent 时唯一的不可逆选择——官方现列 Microsoft Copilot、Customer Conversation、Standard 三种（可用 · active）
- [[copilot-studio-harness-selection-c02]] 按任务重量选——简单任务用重 harness 会"想太多"，能用的 Standard 不必迁移；重活放 Microsoft Copilot harness（原 GitHub Copilot harness）在后台跑，经共享数据与前台 Standard 解耦（可用 · active）
- [[copilot-studio-harness-selection-c03]] "能否被应用同步调用"又是区分 harness 的一维——标准 harness 经 Copilot Studio Connector 的 ExecuteCopilotAsyncV2 能同步拿回答（占位 notificationUrl），Microsoft Copilot harness 官方不支持 Connector 调用；10-28 的"对所有 harness 都是否"是漏填参数的误判（已验证 · active）
- [[copilot-studio-harness-selection-c04]] 各 harness 放进"harness 自己搭还是现成 × runtime 自己运营还是托管"矩阵并不在同一格——Microsoft Copilot harness（原 GitHub Copilot harness）是现成 harness + 平台托管沙箱；2026-10 列出的 Copilot Chat 严格说不是独立 harness，官方现已不单列（待验证 · active）
- [[cybernetics-agent-design-c08]] Cybernetics 与 Kubernetes 同出"舵手"，Harness 出自"马具"——前者讲调节一个可观测的系统，后者讲利用一股不完全可控的力量；所以 harness 是柔性控制，要多层防线叠加（待验证 · active）
- [[cybernetics-agent-design-c10]] 判断一个机制属于控制还是学习看四条——改不改参数、时间尺度、有没有稳定性保证、目标是当前任务还是模型本身；落到工程上的优先级是 Harness-First，离线训练次之，在线学习和 RL 最后（待验证 · active）
- [[feedback-loop-c02]] Meta-Harness 的四步闭环是自动化 Harness 优化的核心（可用 · active）
- [[foundry-agent-service-c03]] 2026 年 Foundry 的路线是"先把运行时做完、编排下沉到代码、再开放托管 harness"——Copilot harness 进入 Foundry 后多了"Microsoft 跑 loop、你只声明"的第三种做法（可用 · active）
- [[foundry-agent-service-c05]] Foundry 的 skill 是文本而不是可执行代码，能不能用 skill、怎么装进上下文取决于 harness 归谁——换上 Copilot harness 的 Prompt Agent 才能直接挂 skill（可用 · active）
- [[foundry-agent-type-selection-c05]] Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权（可用 · active）
- [[foundry-agent-type-selection-c06]] 成本模型——调用侧计费两类相同，container compute 买的是"改 harness 的权力"（可用 · active）
- [[foundry-agent-type-selection-c11]] 按"loop 归谁"分三类 agent——B 类（基于现成编码 harness）在作者眼里像 A、在运行时眼里像 C；真正的成本分界在 A 与 B 之间，Foundry 的 Prompt ≈ A、Hosted ≈ C，B 没有直接对应（待验证 · active）
- [[generation-evaluation-separation-c02]] Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的"proposer 生成、评估集打分"是同一分离（可用 · active）
- [[github-copilot-c01]] GitHub Copilot 已是四层系统而非编辑器插件——入口、harness、执行位置、治理；竞争上 Codex / Claude Code 强在 agent 本身，Copilot 强在 agent 之外的代码平台（可用 · active）
- [[github-copilot-c03]] 二次开发分三层——定制 Copilot、用 SDK 嵌进自己的程序、用托管 harness 做与编码无关的业务 agent；同一个 harness 成了可复用的产品（可用 · active）
- [[harness-engineering-c01]] Harness Engineering 是 Prompt Engineering 和 Context Engineering 的超集（待验证 · active）
- [[harness-engineering-c02]] 三家公司独立演化出同一套 Harness 设计范式（待验证 · active）
- [[harness-engineering-c04]] 级联失败是 Harness Engineering 出现的核心驱动力（待验证 · active）
- [[harness-engineering-c05]] OpenAI 的 Harness Engineering 五大支柱（可用 · active）
- [[harness-engineering-c06]] Agent 的智能来自 model，可靠性来自 harness（待验证 · active）
- [[harness-engineering-c10]] 控制论是 Harness Engineering 的理论根基——三层控制模型（待验证 · active）
- [[harness-engineering-c12]] 多模型 harness 必须自建三层评测体系——离线 benchmark → PR 门禁 → 生产 A/B（可用 · active）
- [[harness-engineering-c14]] InkOS 在 AI 小说创作领域独立发现了 Harness Engineering 的核心范式——跨领域验证（待验证 · active）
- [[harness-engineering-c15]] AI Agent 创作存在三种范式——纯多 Agent / Agent+微调 / Harness 驱动（可用 · active）
- [[harness-engineering-c17]] 选 harness 就是选行为语义——Copilot Studio 三 harness 并存；扩展机制"离模型越近越可移植"（待验证 · active）
- [[harness-engineering-c18]] 外层 Harness 框架 Skill 化收敛——复杂度没有消失，而是沉到宿主与模型两端（可用 · active）
- [[harness-engineering-c19]] Agentic Engineering 是学科，Harness Engineering 是其中"怎么控制 agent"的技术方法；harness 不是 agent、prompt 或 workflow，而是持续回答五个问题的系统（待验证 · active）
- [[harness-portability-spectrum-c02]] skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证（可用 · active）
- [[harness-portability-spectrum-c06]] harness 与 runtime 是否绑死只看一条——harness 是不是平台自己的代码；不是的话一个 runtime 可托管多种 harness、一种 harness 可跑在多个 runtime（待验证 · active）
- [[harness-portability-spectrum-c08]] harness 跑进无人值守的沙箱前要逐项排它自己的自保检查——Claude Code 在 root 下拒绝跳过权限确认、需显式 `IS_SANDBOX=1`；不认识的模型名按默认上下文窗口算，会影响压缩时机（已验证 · active）
- [[loop-engineering-c04]] Loop Engineering 横切了 Harness 的边界——一半是旧（内循环），一半是新（外循环）（待验证 · active）
- [[meta-harness-c01]] Meta-Harness 给出了比业界主流更精确的 Harness 定义（可用 · active）
- [[meta-harness-c02]] 实际存在两层 Harness——Platform Harness 和 User Harness（可用 · active）
- [[meta-harness-c04]] Harness 优化本质上是一个搜索问题（可用 · active）
- [[meta-harness-c05]] Meta-Harness 落地存在三种路径（可用 · active）
- [[meta-harness-c06]] 全量评测体制溶解"哪些改动敏感"的判断题——门禁从守护 harness 变为驱动 harness（待验证 · active）
- [[microsoft-ai-pillars-selection-c04]] 大脑控制权分三档——不自控走 Copilot Studio 或 Prompt Agent，要 skill 不想持有 harness 加 Copilot harness，要改 loop 才上 Hosted（可用 · active）
- [[model-context-protocol-c02]] MCP 标准化的是 agent 与环境之间的"观察"和"行动"，不是决策——读 resources 是观察、调 tools 是行动，判断与决定仍归 harness 和上下文工程（待验证 · active）
- [[model-context-protocol-c03]] 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建（可用 · active）
- [[model-harness-codesign-c01]] Agent = Model + Harness——模型是引擎，harness 是整辆车（可用 · active）
- [[model-harness-codesign-c02]] 多模型适配成本是 per-model prompt × tool × 会话管理的笛卡尔积——"The harness is the product"（可用 · active）
- [[model-harness-codesign-c04]] ChatGPT Work 发布印证第一方 harness 泛化路线——Codex 从开发者工具变成通用工作 harness（可用 · active）
- [[model-harness-codesign-c11]] Codex 的 harness 是按模型条目实例化的——Model/Harness 边界不是一条线而是一张按模型索引的表，co-design 证据从论断层升级到字段层（可用 · active）
- [[model-harness-codesign-c13]] 评测开始把 harness 当受控变量——同一个模型换通用 harness，成功率差十个点、成本差几倍；连评测适配层本身都能把成绩拉低一大截（可用 · active）
- [[model-harness-codesign-c15]] 流式 computer use 让模型变得不可插拔——截图式 harness 换哪家模型都能跑，流式形态要原生吃视频流、吐动作 token 的模型；在开源流式模型出现前，多模型 harness 路线跟不上（待验证 · active）
- [[online-learning-c01]] 在线学习是双回路混合系统，不能归为 Harness（待验证 · active）
- [[online-learning-c02]] 区分 Harness 与学习的硬标准——有没有改模型参数（待验证 · active）
- [[online-learning-c03]] 行业选择 Harness-First，因为在线学习有三个致命问题（待验证 · active）
- [[online-learning-c04]] 真正前沿的问题是用 Harness 模拟 learning（待验证 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[agent-sandbox]]：[[agent-sandbox-c09]]
- 本页 `contrasts` [[agent-infra-three-layers]]：[[agent-infra-three-layers-c02]]
- 本页 `contrasts` [[agent-runtime]]：[[agent-harness-c03]]
- 本页 `grounds` [[harness-engineering]]：[[harness-engineering-c02]]、[[harness-engineering-c06]]、[[harness-engineering-c17]]、[[harness-engineering-c19]]
- 本页 `part-of` [[agent-platform]]：[[agent-platform-c08]]
- 本页 `uses` [[agent-framework]]：[[agent-framework-c04]]、[[agent-harness-c02]]
- [[agent-infra-three-layers]] `contrasts` 本页：[[agent-infra-three-layers-c02]]
- [[agent-runtime]] `contrasts` 本页：[[agent-harness-c03]]
- [[agent-session-control-plane]] `uses` 本页：[[agent-session-control-plane-c03]]、[[agent-session-control-plane-c05]]、[[agent-session-control-plane-c13]]
- [[copilot-studio]] `uses` 本页：[[agent-harness-c06]]
- [[copilot-studio-harness-selection]] `uses` 本页：[[copilot-studio-harness-selection-c01]]、[[copilot-studio-harness-selection-c02]]、[[copilot-studio-harness-selection-c03]]、[[copilot-studio-harness-selection-c04]]
- [[cybernetics-agent-design]] `grounds` 本页：[[cybernetics-agent-design-c08]]、[[cybernetics-agent-design-c10]]
- [[foundry-agent-service]] `uses` 本页：[[foundry-agent-service-c03]]
- [[github-copilot]] `uses` 本页：[[github-copilot-c01]]、[[github-copilot-c03]]
- [[harness-portability-spectrum]] `extends` 本页：[[harness-portability-spectrum-c02]]、[[harness-portability-spectrum-c06]]、[[harness-portability-spectrum-c08]]
- [[harness-terminal-sandbox]] `part-of` 本页：[[agent-sandbox-c24]]
- [[loop-engineering]] `extends` 本页：[[loop-engineering-c04]]
- [[meta-harness]] `extends` 本页：[[meta-harness-c01]]、[[meta-harness-c02]]、[[meta-harness-c04]]
- [[model-context-protocol]] `uses` 本页：[[model-context-protocol-c03]]
- [[model-harness-codesign]] `extends` 本页：[[model-harness-codesign-c01]]、[[model-harness-codesign-c02]]、[[model-harness-codesign-c04]]、[[model-harness-codesign-c11]]、[[model-harness-codesign-c13]]、[[model-harness-codesign-c15]]
- [[online-learning]] `contrasts` 本页：[[online-learning-c01]]、[[online-learning-c02]]、[[online-learning-c03]]、[[online-learning-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：修订 1（c07）
- 2026-12-13：/extract-knowledge 收入 PKC 系列 03：新增经 ACP 接入时权限随 harness 走一条（Huabu 手册 + 本机实测）。ACP 本身目前只在各文章中被提及、没有专文讲协议，不单独建页。
- 2026-11-16：独立建页。本页 8 条 Claim 全部从既有页搬来，原文与置信度不变：7 条来自 [[harness-engineering]]（定义、与 framework / runtime 的边界、三类归属、托管平台打包、编排接入、职责边界），1 条来自 [[agent-infra-three-layers]]（不单列一层）。[[harness-engineering]] 保留"怎么把 harness 做好"的工程方法类 Claim。
- harness 定义谱系三档：泛指"模型之外的一切"（LangChain）> 编排脚手架（OpenForge）> 信息管道（Meta-Harness），见 [[harness-engineering]] 与 [[meta-harness]]。
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（OpenForge 定义，全文核对后标理论长效）；"编排接入别家 agent 的镜像两式"拟修订（dsh 现为六个 provider），进 LOOP_STATE 待审

## 关联概念

- [[harness-engineering]] — `grounds` harness 的概念基础；怎么把它做好见 harness-engineering
- [[agent-framework]] — `uses` harness 是用 framework 搭出来的运行期成品，framework 是开发期的工具包
- [[agent-runtime]] — `contrasts` harness 面向模型，runtime 面向基础设施；runtime 把 harness 当可替换进程托管
- [[agent-sandbox]] — `constrains` 多租户平台上 harness 自身也当不可信，整个放进沙箱免确认运行
- [[agent-infra-three-layers]] — `contrasts` harness 不单列一层，是 framework 搭出的成品、runtime 托管的进程
- [[agent-platform]] — `part-of` harness 是完整 agent 方案七层里的一层

## 来源日记

- [[Claude-Code系列01：核心概念与设计哲学]] — 强模型弱规则、hooks 是唯一确定性控制点
- [[Agent=Model+Harness]] — Harness 的职责、per-model 差异与评测体系
- [[Foundry-Toolbox与Skills解析]] — OpenForge 定义、Copilot Studio harness 产品证据
- [[2026-08-10-周一]] — framework / harness / runtime 三层链条与两个边界测试
- [[Agent-Harness五平台对比]] — 编排接入别家 harness 的两种方式
- [[Agent基础设施系列01：三层划分与自建路线]] — harness 不单列一层
- [[Agent基础设施系列04：Framework层与三层串联]] — 三类归属、何时直接选 harness
- [[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]] / [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]] — 编码 harness 进沙箱与被控制面驱动
- [[PKC系列03：Huabu与知识库的研究工作台]] — 经 ACP 接入 Huabu 的 Copilot 与 Codex：权限随 harness 走

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-harness `part-of` codex-desktop-architecture｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 21a5f123
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-harness `part-of` claude-code-memory-system｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 62ae6d08
- 2026-12-23 22:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-harness `extends` meta-harness｜—｜方向写反：按边上的说明（harness 优化被自动化为搜索问题），是 meta-harness 把 agent harness 延伸到自动搜索，不是反过来（2026-12-23 本体实验第二轮发现，用户裁决）｜校验 bb1989da
- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 agent-harness `part-of` agent-platform；去掉关系 agent-harness `contrasts` agent-platform｜—｜改类型 contrasts → part-of，新增关系 [[agent-harness]] `part-of` [[agent-platform]]：agent-platform-c08 说 harness 是七层之一｜校验 e0781e16
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜新增关系 agent-harness `uses` agent-framework｜—｜冲突检测边层面问题裁决（2026-12-28）：framework 与 harness 是上下游层次，不是二选一；改为 agent-harness uses agent-framework（依据 agent-harness-c02、agent-framework-c04）｜校验 b7b781e8
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜去掉关系 agent-harness `contrasts` agent-framework｜—｜冲突检测边层面问题裁决（2026-12-28）：去掉 contrasts，已由 uses 表达｜校验 7db8c11f
