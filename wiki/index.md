---
title: Personal Knowledge Wiki
created: 2026-04-13
updated: 2026-12-23
stats: "164 concepts, 31 methods, 14 decisions, 1315 claims"
tags:
  - wiki
  - index
---

# Personal Knowledge Wiki

> 从日记中提炼的个人知识库——基于 Karpathy LLM Wiki 理念，由 Claude Code + OMC 协助维护。
>
> "Compiled once and kept current, not re-derived on every query."

## 导航

### Concepts（概念页）

概念页是知识库的核心单元。每个概念页包含：

- **摘要**——概念的 1-2 段定义性描述
- **Claims**——来自日记 / 文章的论断，附带结构化证据项、按证据算出的等级和生命周期状态
- **关联概念**——与其他概念页的 `[[wikilinks]]`
- **来源日记**——知识的原始出处

浏览所有概念：`wiki/concepts/`

**周报**（`wiki/weekly/`）：每周日 `/loop-weekly` 生成的公开周报，含新文章、wiki 变化、知识复核、重磅热点与下周推荐。最新一期：[[2026-W45]]。

**学习路径**（`wiki/paths/`）：把网状的图谱排成有先后顺序的路径，每站标出要读的页、前置站点和「算会」标准，也是自测题库的出题来源。

- [[microsoft-three-pillars]] — 微软 AI 三支柱：GitHub Copilot、Copilot Studio、Foundry Agent Service，11 站，63 题，约 13~16 小时（2026-12-23 刷新：归口改到 microsoft-ai-ecosystem，补身份实例模式与七层边界）
- [[voice-agent]] — 语音 Agent 与实时交互：技术栈 → 级联与端到端 → VAD / EOU → turn-taking → Speech Out → 传输 → ICE → 数字人工程 → 大脑接入 → 企业网络，10 站 + 前沿站，45 题，约 14~18 小时
- [[harness-agent-architecture]] — Harness 工程与 Agent 架构：agent loop → context → harness → 控制论 → 扩展机制 → 协议 → 多 agent → 模型与 harness → 基础设施 → 外循环，10 站 + 前沿站，49 题，约 16~20 小时
- [[rl-post-training]] — 强化学习与后训练：Bitter Lesson → advantage 与四种形态 → 学习与 harness 分界 → reward → APO/SFT/RL 阶梯 → SFT → agent-lightning → VERL/Slime → 实跑，9 站 + 前沿站，38 题，约 16~20 小时
- [[agent-self-improvement]] — Agent 自我改进：RSI 框架 → prompt 层 APO → skill 层 SkillOpt → harness 层 Meta-Harness → 产品记忆与 Dreaming → Dream-RSI → 凭什么说变好了，7 站 + 前沿站，30 题，约 12~15 小时
- [[pkc]] — 个人知识编译（PKC）：问题 → 编译式 wiki 而非 RAG → Claim 存储 → 日记到概念页 → 记忆与规则 → 内外循环 → 知识图，7 站 + 前沿站，31 题，约 10~12 小时
- [[agent-runtime-platform]] — Agent Runtime 与 Agent Platform：四概念总图 → harness 怎么被托管 → 隔离与沙箱编排 → 暂停与快照 → 会话控制面 → 持久执行与高可用 → 出站网关与凭据 → 逐请求授权 → 身份 → 定义与发现 → 常驻实例与会话调度 → 管控台、模型网关与追溯 → 自建 vs 托管，13 站 + 前沿站，58 题，约 19~23 小时
- [[embodied-intelligence]] — 具身智能：全景 → 分层多频率控制回路 → 空间层 → 世界模型是角色 → 路线与风险 → 扩散与 flow matching → VLA 输出架构 → 动作块与频率口径 → 数据与分层选型，9 站 + 前沿站，36 题，约 11~13 小时

## 知识工作流

| 命令                   | 用途                        | 触发频率  |
| -------------------- | ------------------------- | ----- |
| `/daily-review`      | 每日审核：复核待审 → 冲突 → 边 → 提取候选，一条一条审完写回（参数见 `_scoring.md`「复核节奏」） | 每天 |
| `/extract-knowledge` | 从日记/文章中提取概念、方法和论断到 wiki   | 每日或按需 |
| `/evolve-wiki`       | 按证据重算等级与状态、生成摘要、检查关联   | 每周    |
| `/detect-conflict`   | 扫描 wiki 发现冲突论断            | 每周或按需 |
| `/learning-path`     | 生成 / 刷新学习路径与题库，无参数时推荐候选领域 | 按需 |
| `/revalidate`        | 按证据复核 stale Claims：追加或标记证据项（确认 / 修订 / 降级 / 退役）；无人值守版 `loop-revalidate` 每晚 22:40 跑一小批 | 按需 |
| `/knowledge-gap`     | 分析知识库差距，生成学习建议报告          | 每周或按需 |
| `/wiki-query`        | 跨切面查询：关系图谱、Claims 检索、决策查询 | 按需    |
| `/weekly-review`     | 每周知识回顾与统计报告               | 每周    |

## Schema 说明

**Claim 生命周期**：

状态由 `claims.py score` 按证据项和日期计算，只有 outdated 由人裁决写入：

- active → stale：最近核实超过所属时效类别的复核周期（产品与服务 60 天、实测经验 120 天；理论与方法不按日期过期）
- stale → active：`/revalidate` 或 Loop⑥ 追加了本次查到的证据
- 任意 → conflicting：追加了未处理的「反对」证据，等人裁决（改写为限定、或退役）
- 任意 → outdated：人裁决退役或被新 Claim 取代，正文保留

**Claim 存储**（2026-12-21 起）：每条 Claim 一个文件 `wiki/claims/<ID>.md`（模板 [[_template_claim]]）。ID 为 `<最初所属页面>-cNN`，全库唯一、不复用、分配后永不修改，退役改状态不删除；重复 Claim 合并后直接删除，被删 ID 记入 `wiki/scripts/retired-claim-ids.txt` 永不复用。「关于」列出它所关于的概念 / 方法 / 决策页（第一个是主页面），所以一条 Claim 可以同时关于多个页面；Claim 在说明某条关联时用「关于关系」写明是哪条边（`[[A]] `类型` [[B]]`），页面索引里会列出"说明本页关联的 Claim"，图谱里这条边带上 evidence；Claim 之间有四种关系——支持、反驳、限定、取代（只在源 Claim 一侧声明）。概念 / 方法 / 决策页的 `## Claims` 小节是 `wiki/scripts/claims.py index` 生成的索引，勿手改。`claims.py` 不带参数即校验（缺 ID、文件名与 ID 不符、「关于」或关系指向不存在的目标、取代对象未退役、索引过期、HEAD 里有而工作区消失的 ID），`assign` 给新 Claim 分配 ID。

**证据与等级**（2026-12-23 起，规则见 [[_scoring]]）：每条 Claim 记结构化证据项（类型｜日期｜立场｜出处｜说明）。脚本按顺序判定等级——有未处理的反对证据为**待验证**；有本人实测、实践或写了依据的人工审定为**已验证**；有一手出处（官方文档、规范、读过全文的论文、著作）或两个以上独立来源为**可用**；其余为待验证。置信度由等级派生（0.5 / 0.75 / 0.9），只为兼容旧界面。所有修改经 `claims.py edit / page-edit` 写入并在文件末尾留下修改记录；新边要么有 Claim 支撑、要么标「（候选）」等人批准（见 [[_relations]]「审批、依据与审计」）。

**关联类型（Relation Types）**：

wiki 节点之间的关联使用类型化前缀标注，格式：`- [[page]] — \`relation-type\` 描述`

完整定义见 [[_relations]]（11 种类型 + 判断标准 + 示例 + 扩展指南）。

速查：`implements` / `grounds` / `extends` / `constrains` / `contrasts` / `part-of` / `uses` / `produces` / `addresses` / `is-a` / `belongs-to`

## 概念索引

<!-- 由 /evolve-wiki 自动维护，也可手动添加 -->

### AI Agent 理论与架构

- [[harness-engineering]] — Harness Engineering：Prompt < Context < Harness 同心圆范式
- [[loop-engineering]] — Loop Engineering：Harness 的时间维度切片，内/外循环双高度 + verifier 谱系
- [[graph-engineering]] — Graph Engineering：一词三义（编排图/循环网络/类型化知识图），模型写图 + 循环网络锚点论 + typed edges
- [[agent-loop-architecture]] — Agent Loop 核心架构：30 行代码的 while 循环
- [[computer-use]] — Computer Use ⊃ Browser Use（广义包含；狭义原生桌面与 Browser Use 并列）：操作 UI 层的 agent 能力，action loop 协议 + Skill/Runtime 分离 + 执行位置决定补位形态
- [[codex-desktop-architecture]] — Codex Desktop 架构机制：三元组合 runtime distribution、逐层可撬性、Computer Use 发力方向——harness 路线选择的活体实验（伞形索引页）
- [[harness-portability-spectrum]] — Harness 可移植性分层："离模型越近越可移植"，skill/MCP 高、hook/command 低，可发现性≠可执行性
- [[agent-infra-three-layers]] — Agent 基础设施三层：Framework / Runtime / Platform 按三问划分，Harness 是被托管的进程不单列一层；本页为总图（托管产品分层、锁定矩阵、层间接口），各层见下面四页
- [[agent-framework]] — Agent 框架：开发期的材料（MAF / LangGraph / ADK / OpenAI Agents SDK / Dapr Agents），管逻辑不管设施；比的是生产运行时能力，正变成协议后可互换的 backend
- [[agent-harness]] — Agent = Model + Harness：运行期实体，framework 搭出的成品或现成 CLI；按归谁分三类，面向模型、runtime 把它当可替换进程
- [[agent-runtime]] — Agent 运行时：在哪跑、怎么隔离、崩了怎么续；四子层与三平面，会话、模型接入、A2A、沙箱、授权等概念的枢纽
- [[agent-platform]] — Agent 平台：广义是整套产品（Copilot Studio / Foundry / Managed Runtime / AKS 自建），狭义是注册、身份、合规台账（Agent 365），不运行 agent
- [[agent-registry]] — Agent 注册与发现：agentregistry 六类制品目录兼部署、开源版无认证只能藏在网关后、AKS 接通的版本锁
- [[agent-fleet-management]] — Agent 舰队管理：platform 管造和跑、fleet 跨平台运营；分界看不看得到别家 agent、在不在请求路径上；换模型演练
- [[workload-identity]] — 工作负载身份：SPIFFE / SVID 短期证书 + mTLS，网络层与 Entra 资源层是两套身份
- [[agent-sandbox]] — Agent 沙箱：隔离原语 / 环境分配回收 / 出站与凭据三件事，Kata 隔离单位是 pod、凭据不进沙箱、冷启动拆开量
- [[kata-containers]] — Kata Containers / AKS Pod Sandboxing：两层开关、只做计算隔离、v2 模板克隆固定 2GiB/2vCPU、资源按 VM 规格先占住、VMM 是 Cloud Hypervisor
- [[aca-sandboxes]] — ACA Sandboxes：sandbox group 是信任边界（组级身份共享）、镜像/规格/快照三层模板、出站默认放开、无 SLA 无可用区、exec 延迟在网络
- [[harness-terminal-sandbox]] — harness 终端沙箱：本机策略级不是 VM、默认不拦出站、Linux 依赖 /dev/net/tun，住进云沙箱时要关掉
- [[agent-session-control-plane]] — Agent 会话控制面（harness 的 harness）：调用单位是会话、幂等键与落盘才 ACK、适配器驱动多种编码 CLI、Ephemeral / Durable、会话队列 + lease / fencing 多副本
- [[credential-out-of-sandbox]] — 凭据不进沙箱：四个平台的出口注入，网关认证书不认请求头、授权通过后才取凭据、令牌只在控制面与网关之间流转
- [[ai-gateway]] — AI 流量网关：按调用方分 agent 网关 / 模型网关 / 出站网关三套部署，和 LLM proxy 按"会话身份在哪一跳认出来"分工，token 限流在响应后结算，MCP 聚合一个目标失败拖垮整个入口
- [[relationship-based-access-control]] — 关系型授权（ReBAC）：有效权限 = 申请 ∧ 批准 ∧ 发布，与 RBAC / 策略引擎的分工，查询缓存让撤销延迟一个 TTL，条件缺参数返回错误要当拒绝，模型不可变的升级顺序
- [[durable-execution]] — 持久执行：先写意图再执行，结果不确定按副作用分流（整轮重发 vs 等原快照），高可用比的是少重做
- [[actor-snapshot-scheduling]] — actor 与执行单元分离：空闲快照换出、按同时在忙的实例数备执行单元；快照范围决定恢复后剩什么
- [[agent-paradigms]] — Agent 经典三范式：ReAct / Plan-and-Solve / Reflection
- [[context-engineering]] — Context Engineering：从 Prompt Engineering 的正式演进
- [[context-explosion]] — Context 爆炸：GSD/Superpowers/OpenSpec 的共同 scaling 瓶颈
- [[skill-runtime]] — Skill Runtime：从 document-centric 到 capability-centric 的范式迁移
- [[skill-pattern]] — Google 五种 Skill Pattern 认知架构
- [[autoresearch]] — AutoResearch：受控搜索空间中的自动化爬坡
- [[code-reuse-in-agent-era]] — Agent 时代的代码复用：四层防线；gstack 已把复用检查做进规划流程
- [[cybernetics-agent-design]] — 控制论 Agent 设计：负反馈 + 共轭变换 + 随机探索的结构同构
- [[meta-harness]] — Meta-Harness：用 Harness 优化 Harness 的递归搜索架构
- [[model-harness-codesign]] — Model-Harness Codesign：第一方绑定 vs 多模型适配的路线之争
- [[one-person-team]] — One Person Team：AI 重新定义技术角色边界
- [[forward-deployed-engineer]] — FDE：调节器非老师、三资产乘法、2-3 人精英组 + Agent 编队
- [[requisite-variety]] — 必要多样性定律：V_Regulator ≥ V_Disturbance，Harness 与 FDE 的存在条件
- [[bitter-lesson]] — The Bitter Lesson：计算胜过人类知识的 70 年规律
- [[continual-self-improving-ai]] — 持续自我改进 AI：EntiGraph、SBP
- [[recursive-self-improvement]] — 递归自我改进（RSI）：S_t=(M,H,D,T)+改进机制 I_t，三种"变好"、两套五级分级、APO/SkillOpt/RRSI 多属 L3、五个验证问题
- [[hermes-agent]] — Hermes Agent：自我改进 Agent 框架（Skill 自动生成 + Curator 生命周期管理）
- [[agent-zero]] — Agent Zero：极端自主 Agent 框架，从反面论证 Harness 必要性
- [[human-ai-collaboration]] — 人机协作（伞形页）：组合平均不如单方更强者、越信 AI 批判思考越少；评价看质量、成本、人的能力发展（认知经济学）；分清交付与训练；AI 从纠错里学会何时把决定权交还给人
- [[ai-skill-formation]] — AI 对技能形成的影响：放大器而非均衡器；测到的多是新能力没长出来；健脑房——脚力可放手、核心力量自己练，AI 当教练不当代练，先做后看
- [[negative-feedback]] — 负反馈：error = goal - current_state，Agent 收敛的核心机制
- [[conjugate-transformation]] — 共轭变换：表示层设计，90% 的 Agent 失败是表示问题
- [[feedback-loop]] — 反馈闭环：区分线性工具链和控制系统的关键判据
- [[reconciliation-loop]] — 调和循环：读真实状态比对期望再修偏差；回收要从记录往外与从实际资源往里两个方向，对账删除要刻意保守
- [[generation-evaluation-separation]] — 生成-评估分离：三家公司独立演化的行业共识
- [[react-paradigm]] — ReAct 范式：Thought-Action-Observation，Agent Loop 最小完备形式
- [[scaling-laws]] — 缩放定律：Bitter Lesson 的定量化证明
- [[reinforcement-learning]] — 强化学习：Search + Learning 统一，Harness 是学习能力缺失的补偿
- [[advantage-function]] — 优势函数：$Q-V$ 减基线的相对好坏，variance reduction，Harness/RL 分水岭
- [[online-learning]] — 在线学习：双回路混合系统（改行为+改参数），自适应控制，区别 Harness 看"改没改参数"
- [[context-projection]] — 上下文投影：context ≠ state，按需投影解决 Context 爆炸
- [[claim-based-schema]] — 基于论断的知识模式：知识存论断、事实也带着来源和条件存的知识系统设计
- [[system-one-model]] — System One 模型：输出原语从 token 换成 typed decision（Choice/Score/Noul + confidence），与 reasoning 模型组合非替代，"为什么不是 LLM 换分类头"四点

### LLM 推理与训练

- [[llm-serving]] — LLM 推理服务：模型架构 / 单机引擎 / 分布式编排 / 托管 API / 硬件五层，缓存是贯穿主线；服务架构在拆分（控制面与引擎、Prefill 与 Decode）；选型带日期、读数先定工作点
- [[inference-routing]] — 推理路由：InferencePool + EPP 两层选副本；v1.6 起规范与 llm-d 实现分开；EPP 在请求路径上、默认 FailClose；AGC 托管入口与 BBR、挂上 InferencePool 后失去一批网关能力；收益在尾部延迟
- [[hybrid-linear-attention-architecture]] — Hybrid 线性注意力架构：Transformer/Mamba/GDN/Hybrid 的"记忆怎么存"差异
- [[prefix-caching]] — 前缀缓存：两条隐含假设，及循环状态为何让 Hybrid 命中归零
- [[automatic-prompt-optimization]] — APO：文本梯度 + Beam Search，不动权重的 prompt 优化
- [[rejection-sampling-finetuning]] — 拒绝采样微调（RAFT/STaR）：用 reward 造标签的自蒸馏式 SFT
- [[rlvr]] — RLVR（可验证奖励强化学习）：解题难判题易的不对称、验证器的边界就是能力的边界、目标即监督（CodingDINO）、仿真器即验证器
- [[skillopt]] — SkillOpt：把 agent skill 当 frozen agent 的可训练外部状态，把 SGD 纪律搬进文本空间
- [[agent-lightning]] — Agent Lightning：method-agnostic 训练框架，APO→SFT→RL 三级阶梯换槽位不换框架
- [[method-agnostic]] — 方法无关设计：换优化方法只换 algorithm 槽位、agent 与 reward 不改；store 控制平面是其物理基础
- [[environment-agnostic]] — 环境无关设计：任务环境隔离到 EnvAdapter 接缝之后，接新任务不改 trainer；method-agnostic 的环境侧孪生
- [[verl]] — VERL（Volcano Engine RL）：HybridFlow 调度系统，Agent RL 事实标准基础设施
- [[slime-rl-framework]] — Slime：数据流式 RL 框架（Training-Buffer-Rollout），Megatron+SGLang 强绑定
- [[distributed-training-parallelism]] — 分布式训练并行：FSDP 切存储 vs TP/PP 切计算、Megatron/PyTorch 分层
- [[llm-as-a-judge]] — LLM-as-a-Judge：Judge×Strategy×Criteria 三层正交评估模型与 Judge Reliability 八偏差
- [[rubric]] — Rubric（评分细则）：维度+等级+锚点，judge 的配置而非 judge 本身；Rubric as Reward 趋势线
- [[process-reward-model]] — PRM vs ORM：结果打分 vs 步骤打分，专家标注不可替代性的所在
- [[global-workspace-llm]] — J-space：LLM 残差流中涌现的全局工作空间，J-lens 读"准备说什么"
- [[confidence-calibration]] — 置信度校准：相对参照物的统计性质（proper scoring rule）、RLCD 参照物=前沿模型分布、probability≠confidence、企业两层校准与验证→校准→后训练顺序

### Claude Code 与扩展生态

- [[claude-code-agent-subagent]] — Agent/Subagent 架构：进程隔离即上下文隔离
- [[claude-code-extension-system]] — Claude Code 扩展体系：Command → Skill → Plugin 三次演进
- [[oh-my-claude-code]] — oh-my-claude-code（OMC）多 Agent 编排框架
- [[skill-creator-orchestration]] — Skill Creator 智能编排层：编排而非合并
- [[skill-hub-ecosystem]] — Coding Agent Skill/Plugin 生态调研
- [[openclaw-agent-gateway]] — OpenClaw / claw0 Agent 网关五阶段架构

### Vibe Coding 框架与工作流

- [[framework-selection]] — Vibe Coding 框架选型：规范驱动 vs 方法论
- [[three-layer-plugin-architecture]] — GSD + Superpowers + gstack 三层插件架构
- [[spec-driven-development]] — SDD：Power Inversion（代码服务于规格）+ 规格/验证双轨演进
- [[spec-kit]] — Spec Kit：十命令四阶段的 SDD 官方工具链，checklist 是"英文的单元测试"

### Context 与工具集成

- [[mcp-vs-cli]] — MCP vs CLI：两条工具集成路线的权衡
- [[context7]] — Context7：实时文档 MCP Server
- [[agent-search-tools]] — AI Agent 搜索三剑客：Exa / Tavily / Context7
- [[opencli]] — OpenCLI：CLI 的 OpenAPI 标准化接口描述
- [[ag-ui-protocol]] — AG-UI：Agent 三大协议的最后一环（MCP 向下、A2A 横向、AG-UI 向上连 UI）
- [[agent-protocol-stack]] — Agent 协议栈：MCP 向下、A2A 横向、AG-UI / A2UI 向上；协议面要适配到会话 API；四个协议都只管连接不管授权
- [[model-context-protocol]] — MCP：N×M 变 M+N，三种原语三个控制者；标准化观察与行动不是决策；runtime 里的三个落点（会话 API 包成 MCP、网关聚合、暂停后重连）
- [[a2a-protocol]] — A2A 协议：Agent 互操作层，补语义层（Agent Card / Task 生命周期 / Part·Artifact）复用微服务治理，0.3→1.0 破坏性改名，无统一 Registry API
- [[a2ui-protocol]] — A2UI 协议：传界面描述而非界面代码，Surface / Catalog / Data Model，Renderer 是协议运行时，展示 ≠ 授权

### 语音与实时交互

- [[voice-live-agent]] — Voice Live Agent：级联管线 vs 端到端架构
- [[voice-activity-detection]] — 语音活动检测：Server VAD vs Semantic VAD
- [[speech-technology-stack]] — 语音技术栈：Speech In / Core Processing / Speech Out
- [[turn-taking]] — 话轮转换：语音 Agent 最被低估也最关键的技术
- [[cascaded-pipeline]] — 级联流水线：VAD → STT → LLM → TTS 的模块化架构
- [[grapheme-to-phoneme]] — G2P（Grapheme-to-Phoneme）：TTS 流水线的字素到音素转换
- [[intelligent-dictation]] — 智能听写：从 Speech Recognition 到 Speech Writing 的范式转移
- [[realtime-protocol-selection]] — 实时通信协议选型：Control Plane vs Data Plane 分离
- [[ice-nat-traversal]] — ICE NAT 穿透：候选两端对称、五件事、ICE-lite 判定与 webrtc-internals 验证、relay 保底的隐含前提（同一端口可达多个对端）
- [[compute-locus-spectrum]] — 计算位置光谱：内容复杂度 × 实时性来源决定画面计算发生在哪里（文档内 → 本地 JS/GPU → 云端 GPU 推流）
- [[frame-driven-rendering]] — 帧号驱动渲染：进度 =（帧号 ÷ fps）÷ 时长，离线导出的时间源，推出帧段并行与确定性；时钟驱动库可经 seek 收编
- [[clock-driven-rendering]] — 时钟驱动渲染：以系统时钟算进度，实时场景（设备帧率不一、无总帧数、需与真实世界同步）的正确解，离线导出时失效
- [[retained-vs-immediate-mode]] — 保留模式 vs 立即模式：SVG 记住图形、Canvas 只留像素，推出动画/交互/规模/清晰度/可携带性五项差别与对 AI 的友好度
- [[viseme]] — Viseme（视觉音素）：phoneme 多对一收敛的最小口型单位，TTS→数字人口型驱动的时间轴协议
- [[end-of-turn-detection]] — EOU（话轮结束检测）：介于 VAD 与 turn-taking 之间的独立层，三代方法谱系（静音阈值→文本语义→音频原生）

### 具身智能（Embodied AI）

- [[embodied-ai]] — 具身智能（域锚点）：感知→理解→规划→行动→反馈学习闭环，与软件 Agent 同构、根源差异是物理世界不可回滚
- [[world-model]] — 世界模型：角色非架构（P(s'|s,a)），像素/潜空间/显式3D/物理方程四条实现路线，与 RL/策略/评估器/LLM 的分界
- [[vision-language-action-model]] — VLA：把动作变成一种模态，动作 token→扩散动作头演进，π 系列演进样本
- [[spatial-intelligence]] — 空间智能：状态 vs 状态转移分层栈，显式/隐式空间表达的选用边界
- [[action-chunking]] — 动作块：块内并行去噪+块间闭环重规划，RTC 与三个频率口径
- [[diffusion-model]] — 扩散模型/Flow Matching：高维连续多峰选型判据，同一框架两种参数化

### AI 硬件与推理基础设施

- [[ai-inference-asic]] — AI 推理 ASIC：四层联合优化分类、benchmark 工作点读数法（1.9× 与 104× 不矛盾）、部署≠量产

### AI FinOps 与经济学

- [[cost-per-task]] — 任务完成花费：模型调用 + 人工验证 + (1−成功率)×错误成本；验证成本×错误成本两变量分界与迁栏阈值；ROI 站接收方；Copilot→Cowork→Super App = 人在环位置三次后移
- [[data-flywheel]] — 数据飞轮：与 RSI 同一循环两视角（人在不在环/积累什么/时间常数），三层嵌套循环（经济飞轮/工程数据飞轮/RSI）与一个贯穿刻度，右栏先当验证器再迁栏，金字塔 doing the right task

### Azure 与云平台

- [[microsoft-ai-ecosystem]] — 微软 AI 生态领域根节点：三个支柱（GitHub Copilot、Copilot Studio、Foundry Agent Service）与共用底座（Entra Agent ID、Managed Runtime）的归口
- [[azure-copilot-ecosystem]] — Azure 自带的 Copilot 一层：Azure Copilot Agents、Azure Skills、Azure MCP Server
- [[microsoft-iq]] — Microsoft IQ：给 agent 供上下文的一层，Work IQ / Fabric IQ / Foundry IQ / Web IQ 四块
- [[rag-architecture-comparison]] — RAG 根页：三个边界与三个前提、七种架构都是基础 RAG 加一个部件、四环节定位三种方案并叠加；个人级 qmd vs 企业级 Foundry IQ
- [[agentic-rag]] — Agentic RAG：Router 与 Multi-Agent 两种结构，AI Search agentic retrieval 是托管形态，只改查询环、知识没变
- [[pike-rag]] — PIKE-RAG：四种缺失对应四种离线手段、原子问题消融、还不是知识图谱、知识感知分解、失败可从中间产物诊断（开源仓库已归档）
- [[graphrag]] — GraphRAG：关系无类型的实体图、为全局型与关联型问题设计、索引六步与四种查询、开源库进入维护模式、LazyGraphRAG 把理解推迟到查询时、与本体"栏目与便条"之分、按问题类型分工
- [[og-rag]] — OG-RAG：本体当抽取模板、超边即"描述同一事实的键值对集合"、贪心覆盖检索无查询语言、实验无消融测的是整条管线；与 GraphRAG、PIKE-RAG 同出微软但互不引用
- [[oa-rag]] — OA-RAG：Agent 用简化 SPARQL 查 OWL 推理闭包与概念卡片、四档依据强度与正确率挂钩、瓶颈是检索不是推理、与 Text2SQL 差在规则由谁执行
- [[entra-agent-id]] — Entra Agent ID：Blueprint 管认证、Agent Identity 管授权与审计的 1:N 双层身份模型
- [[global-secure-access]] — Global Secure Access（微软 SSE）：TCP 中心的 Web 网关、UDP 端口钉死、Private Access 的 /etc/resolver 规则残留与父域名截获、经通道每个新连接多约 1 秒
- [[foundry-agent-service]] — Foundry Agent Service（Azure AI Agent）：Azure 上的 PaaS agent 运行时；Prompt（Foundry 帮你运行）/ Hosted（你运行、Foundry 托管）两类，Workflow 已移出官方类型（定于 2026-12-01 退役）；每 session VM 级沙箱 + 三种调用协议；Copilot harness 托管进 Foundry；与另两个支柱的接缝
- [[github-copilot]] — GitHub Copilot：五个入口共享 session、统一 harness 与 Fusion 多模型路由、二次开发三层（定制 / SDK 嵌入 / Foundry 托管 harness）、治理默认值与度量盲区、Memory 与 Dreaming 的四层策略叠加
- [[copilot-studio]] — Copilot Studio：Power Platform 上的 agent / workflow / app 构建产品；agent 是 Dataverse 行、配置在 YAML、浏览器 app 只能同步调 Standard agent、指纹 + 对照验证、知识库 agent 的 Fallback 拒答与分批上传
- [[copilot-managed-runtime]] — Copilot Managed Runtime：M365 企业内 SPA 托管；宿主中介沙箱、调 AI 只能经 Connector、App state perUser、Connector 七关、按路径缓存与深链不传入

### 数据本体论（Ontology）

- [[enterprise-ontology]] — 企业本体论：存储上即外键、意思写在哪的语义层、关系两层维护、五条执行路线、语义模型 vs 本体、三层企业本体（语义 / 映射 / 本体层）、四层分工与何时需要哪层、同叫约束执行者不同；Palantir Ontology
- [[semantic-layer]] — 语义层 / 语义模型：回答"怎么算"——粒度、连接、口径；`COUNT(*)` 数行不数订单、扇出把 ¥170 算成 ¥530；微软语境内外所指不同；Ossie 核心规范 / dbt MetricFlow / Power BI 语义模型与语义视图三列对照；OntologyBench 的 S 层
- [[apache-ossie]] — Apache Ossie：交换语义模型、本体与映射的开放 YAML 格式（前身 OSI）；函数依赖式约束不参与推理；唯一正式版 0.1.1、0.3.0.dev0 不兼容改名、各家版本碎片；转换器方向与损失不对称（OWL 经 LinkML 丢推导规则与映射、SHACL 只出不进）
- [[owl]] — OWL（Web 本体语言）：模型论与开放世界语义、译名、公理与注释、OWL 2 QL 为可译成 SQL 砍掉传递关系、EL 子集、推论物化成三元组供 SPARQL 查询
- [[ontology-learning]] — 本体学习：LLMs4OL 六步只测了三步判断题、三年后扩展比从零容易、公理全找回仅 2.1%；OntologyBench 核验本体人人受益、自建本体无显著收益且会负迁移、修复只修见过的题
- [[fabric-iq]] — Fabric IQ 新版本体：数据不动的虚拟层、agent 按绑定选 KQL / SQL / DAX / GQL、规则只存不执行、无多态查询、按需物化图、Plan / Act、键只能单值与一表一绑定、从语义模型生成本体的边界
- [[ontology-philosophy]] — 本体论哲学根基：从 Parmenides 到 Aristotle

### 媒体生成（Media Generation）

- [[video-generation-model]] — 视频生成模型：研发、后训练、推理服务、接入平台四个角色，Foundry 经 fal 的五个模型、参数与价格不线性、保住长相的差别

### 沟通与表达

- [[communication]] — 沟通与表达（领域根页）：说与写两条线——听众不能回翻所以结构先行，读者会被模板腔劝退所以先像人在说话；准备顺序是先想清楚再动手
- [[presentation]] — 演讲：听众只能一棵树一棵树地看森林，所以先定结构；16 种叙述结构按用途分四组、7 种开场白、外部串词与图表串联，与技术写作的对照
- [[ai-writing-fingerprint]] — AI 味：内容、语言、风格、交流四类语言指纹，四个成因，提示、后处理、agent、模型四层去除

### 思考与认知

- [[critical-thinking]] — 批判性思考（领域根页）：缺的不是输入而是训练思考过程的机制；能力按领域分布、读书七问、合理化陷阱、觉察与思辨互不替代、对人下判断时判断与取证分开
- [[is-ought-problem]] — 实然与应然：从事实走到"应该"中间总藏着一条原则；休谟原文与强读法、七条常用中间原则、冲突时四步权衡、谁更懂与谁有权决定

### 工程质量与测试

- [[architecture-testing]] — 架构测试：可执行架构约束系统（ArchUnit/dependency-cruiser/Tach）
- [[fitness-functions]] — 架构适应度函数：将架构关注点转化为可自动执行的检查
- [[testcontainers]] — 用真实容器替代 mock 的集成测试框架
- [[ephemeral-environment]] — 临时环境：PR 级全栈隔离（vCluster/Signadot/Bunnyshell）
- [[contract-testing]] — 契约测试：消费者驱动的服务间 API 验证（Pact）
- [[harness-quality-gate]] — Harness 质量门禁体系：从五维到四层

### 知识管理与工具

- [[llm-wiki]] — LLM Wiki 与 Personal Knowledge Compiler 范式
- [[personal-knowledge-compiler]] — 个人知识编译器（PKC）：日记到知识库
- [[notion-as-ai-layer]] — Notion 在 AI Agent 生态中的定位
- [[ai-native-design-tools]] — AI 原生设计工具：Pencil / Excalidraw / Draw.io
- [[terminal-multiplexer-for-ai]] — 终端复用器：tmux / cmux 与 AI 工作流
- [[claude-code-memory-system]] — Claude Code 六层记忆与持久化体系
- [[agent-memory-lifecycle]] — Agent 记忆生命周期：写入过滤、citations 核对、投票、未被强化即过期（只有 upvote 续期），子 agent 只读
- [[rtk-token-compression]] — RTK（Rust Token Killer）：AI Coding Agent 的 Token 压缩中间件
- [[caveman-token-compression]] — Caveman：Prompt Engineering 工程化的 LLM 输出 Token 压缩
- [[model-routing]] — 模型路由：降 token 单价的正交优化轴（CodexSaver/MCP），昂贵模型判断+廉价模型执行
- [[brevity-constraints]] — 简洁约束：逆转大小模型性能层级的反直觉现象

## 方法索引

方法页是知识库的程序性知识单元。每个方法页包含：

- **摘要**——方法解决什么问题、适用场景
- **适用条件**——前置依赖、适用/不适用场景
- **步骤**——有序的执行步骤，每步含输入/输出/判断标准
- **决策点**——条件分支和选择理由
- **Claims**——与方法相关的论断

浏览所有方法：`wiki/methods/`

### Pipeline（顺序流程）

- [[video-model-test-plan]] — 视频模型的测试方案：确认接口 → 同一 Prompt 拉齐基线 → 分项测能力 → 统一记录、端到端计时、按抽卡率折算可用片成本
- [[ai-native-five-layer-pipeline]] — AI-Native 五层开发流水线
- [[openclaw-five-stage-gateway]] — OpenClaw Agent 网关五阶段建设
- [[sft-rejection-sampling-hands-on]] — SFT 拒绝采样微调实战流程（Azure GPU VM + unsloth）
- [[rag-staged-rollout]] — RAG 分阶段演进：问题分级 → 黄金集与上线标准 → Hybrid + 重排基线 → 查询侧路由 → 知识侧字段 → GraphRAG 路由分支，每步写明停下的条件

### Decision Framework（决策框架）

- [[gsd-project-scale-selection]] — GSD 项目规模分级与工具选择
- [[pre-run-three-number-accounting]] — 先算账再开跑：σ_d / δ_min / δ_remain 三个数判断式，几分钟算术省一次无效训练
- [[prompt-optimization-maturity-ladder]] — Prompt 优化成熟度阶梯：L0 vibe check → L1 LLM-judge → L2 数据闭环的迁移判定
- [[throughput-latency-operating-point]] — 工作点读数法：解读推理 benchmark 先定位工作点、还原口径基线、区分内核级与端到端，换算到自己负载

### Workflow（工作流）

- [[agent-in-sandbox-remote-control]] — 把 coding agent 装进沙箱、本地只遥控：固化基线 → 凭据 → 起沙箱送代码 → 发任务 → 取回收尾；脚本与 Agents window 两种遥控器
- [[judgment-ledger]] — 判断账本：看结果前写预测 → 打类型 → 记改判 → 按类型季度汇总预测命中率、首查命中率、下场比例 → 换场景复测；不进 Claim
- [[gsd-five-step-workflow]] — GSD 五步开发工作流
- [[reward-design-three-inputs]] — Reward 设计三份输入与两本账分家：验收分不动、优化 reward 按信噪比设计、盲选反推权重
- [[programmatic-video]] — 程序化视频：Remotion / HyperFrames 选型 + agent 工作流（帧和顺序写分镜 → 五层功能 → 内置浏览器预览闭环 → 选渲染位置导出 → WebP 嵌入）
- [[regulation-first-design]] — Regulation-First 设计：先定被调节量（需求对齐度、功能可见性）→ 扰动 → 反馈 → 调节器 → 封装 harness；附启动清单与失败诊断表
- [[presentation-preparation]] — 演讲准备：四个关键问题 → 头脑风暴归成罗马石柱 → 选叙述结构 → 开场 → 串联 → 逐页大纲；做成 PPT 前置讨论 skill（Inversion 模式）
- [[six-layer-thinking-loop]] — 六层思考循环：观察 → 定义 → 质疑 → 建模 → 推演 → 反思，L6 回到 L1；L3 专项练"对方认可的反方"，"所以应该"写成三句话；做成 deep-thinking skill
- [[llm-ontology-construction]] — LLM 辅助构建本体：已有资产优先扩展 → 编码 Agent 闭环起草 → 先做准物理层（连接精确率 ≥ 0.8）→ 人审四类高风险项 → 可执行核验 → 下游测负迁移 → 按失败修局部、概念模型由人主导（尚无实践）

### Layered Strategy（分层策略）

- [[code-reuse-four-layer-defense]] — Agent 时代四层代码复用防线
- [[four-layer-architecture-quality-gate]] — 四层架构质量门禁（Lint → 约束 → 分析 → AI Review）
- [[four-layer-test-environment-strategy]] — 四层测试环境策略（Unit → Integration → E2E → Ephemeral）

### Quality Gate（质量门禁）

- [[cybernetics-harness-design-sheet]] — 控制论 Harness Design Sheet：五层设计维度检查表
- [[ontology-coverage-testing]] — 本体覆盖测试：覆盖清单 → 绑定检查 → 按关系路径出题 → 硬规则确定性检查 → 线上查询记录 → 多跳两条路对照（尚无实践）

### Pipeline（顺序流程）— 补充

- [[ai-adoption-six-step-evolution]] — AI 工具采纳六步进化（Mitchell Hashimoto）

### Layered Strategy（分层策略）— 补充

- [[three-layer-token-optimization]] — 三层 Token 优化策略：compact / RTK / Caveman 全链路压缩
- [[weak-network-adaptive-degradation]] — 弱网自适应降级阶梯：先测 UDP 门 + RTT / 丢包 / 下行定 A~E 起始形态、免阈值主触发关画面保声音、不对称冷却恢复、UDP 封锁兜底

### Architecture Pattern（架构模式）

- [[orchestrator-pattern-multi-agent]] — Orchestrator Pattern：多 Agent 编排模式（OpenClaw sessions_spawn）
- [[decision-policy-executor-split]] — 决策-策略-执行三分：typed 判断（System One 模型）/ 确定性策略（阈值·兜底·绑定·锁·验收）/ 执行（LLM 或执行器），两个 Jev 实践归口

## 决策索引

决策页记录关键技术选型和架构决策的"为什么"。每个决策页包含：

- **背景**——什么问题触发了决策
- **选项分析**——各方案的优劣势和适用条件
- **决策结论**——选了什么、为什么、放弃理由、前提假设
- **验证状态**——决策是否经过实践验证

浏览所有决策：`wiki/decisions/`

- [[cascaded-vs-e2e-voice]] — 级联管线 vs 端到端：Voice Agent 架构选择
- [[microsoft-ai-pillars-selection]] — 微软 AI 三支柱怎么选与组合：按入口、维护者、大脑控制权三刀切，接缝硬约束与三种常见组合
- [[voice-agent-build-approach]] — 语音 Agent 的构建方式：按"每一轮由谁控制"选 Foundry 语音 agent / Hosted + Voice Live / 直接调 API，电话与数字人入口单独判断
- [[architecture-constraint-over-agent-learning]] — 架构约束优于 Agent 自主学习：代码复用策略
- [[spec-driven-vs-methodology-framework]] — 规范驱动 vs 方法论框架：Vibe Coding 工具选型
- [[wiki-over-rag-for-personal-knowledge]] — LLM Wiki 优于 RAG：个人知识管理架构
- [[prompt-optimization-tool-selection]] — Prompt 优化工具选型：DSPy vs agent-lightning
- [[hybrid-inference-framework-selection]] — Hybrid 模型推理框架选型：llama.cpp vs vLLM vs SGLang
- [[rl-infra-framework-selection]] — Agent RL 基础设施框架选型：VERL vs Slime vs OpenRLHF vs TRL
- [[foundry-agent-type-selection]] — Foundry Agent 选型：Prompt / Prompt + Copilot harness / Hosted 三档，Runtime 与 harness 归属主线 + 治理分层
- [[video-production-route-selection]] — 视频的三种生产方式怎么选：先看画面主体，必须精确的放进代码或 3D，只要好看的交给视频模型；三者把世界放在代码、3D 场景、模型权重里
- [[resident-vs-session-agent-runtime]] — AKS 自建 agent runtime 的两种形态：常驻实例 vs 会话调度 vs 混合，三问决策 + 深入对比清单 + 客户场景识别
- [[aks-vs-aca-sandbox]] — AKS Pod Sandboxing vs ACA Sandboxes：同一个 VMM，ACA 产品化最高、AKS 可控最高；五问决策树分流到 dynamic sessions / AKS / ACA
- [[copilot-studio-harness-selection]] — Copilot Studio harness 选型：现列三种（Microsoft Copilot / Customer Conversation / Standard），按任务重量选，建后不能互转，都不能被浏览器 app 同步调用
