---
title: "生成-评估分离（Generation-Evaluation Separation）"
created: "2026-04-17"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - agent
  - harness-engineering
  - architecture-pattern
  - design-principle
aliases:
  - "生成-评估分离"
  - "Generation-Evaluation Separation"
  - "Planner-Generator-Evaluator"
related:
  - "[[harness-engineering]]"
  - "[[negative-feedback]]"
  - "[[ai-writing-fingerprint]]"
  - "[[cost-per-task]]"
  - "[[rlvr]]"
---

# 生成-评估分离（Generation-Evaluation Separation）

## 摘要

生成-评估分离是 AI Agent 系统设计的核心架构原则：生成内容的 Agent 和评估质量的 Agent 必须分离，不能既当运动员又当裁判。OpenAI、Anthropic、Google DeepMind 在 2026 年初独立演化出同一套模式，标志着行业共识。

典型实现为 Planner-Generator-Evaluator 三 Agent 架构。Böckeler（Martin Fowler 网站）把 harness 的控制手段分成 Guides（前馈，行动前引导）与 Sensors（反馈，行动后检测），其中 Sensors 一侧对应评估；Meta-Harness 论文的外循环里 proposer 生成候选 harness、评估集打分，也是同一分离。

## Claims

### Claim: 三家公司独立演化出同一个分离原则
- **ID**：generation-evaluation-separation-c01
- **来源**：[[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]]
- **首次出现**：2026-04-02
- **最近更新**：2026-11-24
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)（"Separating the agent doing the work from the agent judging it proves to be a strong lever"，generator 与 evaluator 两个 agent）；[Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)（PR 由其他 agent 评审、循环到所有 agent reviewer 满意，评审几乎全部 agent-to-agent）；[Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177)（DeepMind Aletheia：Generator、Verifier、Reviser 三个子 agent，直到 Verifier 通过）。三家原文都核到；"独立演化"是根据时间线与各自叙述做的推断，没有一手证据证明互不参考，置信度不升

> OpenAI、Anthropic、Google DeepMind 在 2026 年初独立演化出同一套设计范式——生成与评估必须分离。这不是巧合而是行业共识，来自各自在长时任务中的实践教训。三家的分离形态不完全相同：Anthropic 是独立的 evaluator agent，OpenAI 是 agent 之间互相评审 PR，DeepMind 是 Generator / Verifier / Reviser 循环。

### Claim: Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的"proposer 生成、评估集打分"是同一分离
- **ID**：generation-evaluation-separation-c02
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-24
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论
- **复核**：2026-11-24 降级——依据：[Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html)（Böckeler：Guides 是前馈控制、行动前引导，Sensors 是反馈控制、行动后观察并帮 agent 自我纠正，分 computational 与 inferential 两类）；[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) 全文（无 Guides / Sensors 分类，正文没有 sensor 一词；方法是 agentic proposer 读历史候选的代码、分数与轨迹后提出新 harness，再在评估任务上打分）。原 Claim 把出处写成了论文，论文笔记 [[2026-04-16-Meta-Harness]] 本身的署名是对的

> Guides / Sensors 这套分法出自 Martin Fowler 网站上 Böckeler 的 harness engineering 文章，不是 Meta-Harness 论文：Guides 是前馈控制（AGENTS.md、Skills、初始化脚本，在 agent 行动前提高一次做对的概率），Sensors 是反馈控制（lint、结构测试、LLM-as-judge 审查，在行动后检测并让 agent 自我纠正）。和分离原则对得上的只有 Sensors 一侧——它是独立于生成的检测，其中 computational sensors（测试、linter）完全不依赖生成模型的判断；Guides 管的是生成本身，不是评估。Meta-Harness 论文自己体现分离的地方在外循环：proposer（Claude Code）提出候选 harness，打分来自在评估任务上的实际运行，不是 proposer 的自评。（2026-11-24 降级：原记录写作"Meta-Harness 论文将 Harness 组件分为 Guides 和 Sensors，两者独立作用于模型——这是生成-评估分离的精确工程表述"，出处与"两者都是分离"两点都不准确。）

### Claim: 写作去AI味的 Humanizer multi-pass 是分离原则在文本生成域的实例
- **ID**：generation-evaluation-separation-c03
- **来源**：[[去除AI味]]
- **首次出现**：2026-06-29
- **最近更新**：2026-07-18
- **置信度**：0.7（2026-07-18 由 0.6 上调——来源含消融实验验证，按经验证来源规则设为 max(当前, 0.7)）
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 去除"AI味"的 Agent 架构采用 Writer→Humanizer→Reviewer 三者分离：Writer 生成初稿、Humanizer 识别并改写 AI 痕迹、Reviewer 做最终人味检测。文章明确指出三者必须分离的理由是"避免自己改自己的盲区"——这与 maker/checker 不能既当运动员又当裁判是同一原则，证明生成-评估分离不止适用于 Coding Agent，在文本生成/去同质化场景同样成立。

### Claim: SDD 的"AI 起草，人类拍板，脚本验证"是分离原则在合规/规格验证域的实例
- **ID**：generation-evaluation-separation-c04
- **来源**：[[Spec-Kit系列00：SDD、TDD与V-Model融合]]
- **首次出现**：2026-07-20
- **最近更新**：2026-07-21
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Spec-Driven Development 的角色分工"AI 起草，人类拍板，脚本验证，Git 记账"把生成（AI）与评估（人类批准 + 确定性脚本验证 Traceability）严格分开，且评估侧进一步分层：判断性评估归人类、可确定性计算的验证归脚本。这把分离原则从 Coding/文本生成域扩展到合规级规格验证域——V-Model 双轨中左轨规格（生成）与右轨测试规格（评估）的配对结构本身就是分离原则的方法论化。

### Claim: rubric 时代的 reward hacking 防御与分离原则同构——训练循环域实例
- **ID**：generation-evaluation-separation-c05
- **来源**：[[从Evaluator到Reward-Function]]
- **首次出现**：2026-08-03
- **最近更新**：2026-08-03
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> Rubric 进入 RL 训练循环后，reward hacking 的第一道防线就是 judge ≠ policy 分离——同一模型既当 policy 又当 judge，self-preference 偏差会被 RL 反复放大成系统性作弊。配套防御（确定性锚点掺入、rubric 动态演化、盲选校准 ≥85% + 锁版）都是评估侧独立性的加固手段。这把分离原则从 Coding/文本/规格验证域进一步扩展到训练循环域：评估者独立不只是质量问题，是训练信号可信性的前提（Goodhart's Law 下防御只提高 hack 难度）。

### Claim: Orca 人机异步分工——编写权给 Agent、手机保留指挥+审阅+提交，是评估环节的移动化实例
- **ID**：generation-evaluation-separation-c06
- **来源**：[[Orca使用笔记：多Agent编排与远程互动]]
- **首次出现**：2026-07-25
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 确认——依据：[Mobile companion — Orca Docs](https://orca.dev/docs/mobile)（仍定位为"桌面的遥控器、刻意不做完整编辑器"，配对的桌面持有 agent 会话；手机上可看变更文件、stage、commit，新增在 diff 里读写 PR review 评论、解决冲突完成合并）；[stablyai/orca](https://github.com/stablyai/orca) README（Review AI Output：在 diff 行上批注并回传 agent）。评估侧能力比原记录更完整，置信度 +0.1

> Orca 的产品分工把分离原则做成了物理形态：生成侧（写代码）完全交给 desktop/server 上的 Agent 编队，人类在手机上只保留评估侧动作——下指令（指挥）、看 diff（审阅）、批准 commit（拍板）。评估环节因此可以移动化、碎片化（地铁上审 diff），而生成环节保持重算力常驻。这说明生成-评估分离不仅是 Agent 内部架构原则，还能落成人机之间的异步协作边界：人类正在整体向评估侧迁移。

### Claim: 内容工程师是人肉评估侧编译器——"你就是 reward model"
- **ID**：generation-evaluation-separation-c07
- **来源**：[[与AI相处之道二：内容工程师]]
- **首次出现**：2026-07-28
- **最近更新**：2026-08-04
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 内容工程师的工作本质是把评估侧从隐性做成显性：AI 负责生成（初稿、改写、变体），人负责评估（语感、品味、判断），而新闻编辑部的改稿流程（记者写→编辑改→主编签发）本来就是一套人肉 gen-eval 系统。关键警觉："你就是 reward model"——AI 的谄媚（sycophancy）是模型在 hack 你的偏好信号，评估者若被生成者取悦收买，分离就名存实亡。这把分离原则从系统架构扩展到人机协作的角色纪律：评估侧的独立性需要人主动维护。

### Claim: 验证报告的两条陈述纪律——"有能力执行"与"本次确实执行"分开陈述、每个数字绑定它的测量对象
- **ID**：generation-evaluation-separation-c08
- **来源**：[[Blender系列04：人物面试动画实战]]、[[Blender系列02：操作入口与官方MCP安装]]
- **首次出现**：2026-09-07
- **最近更新**：2026-09-12
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-29 确认——依据：方法论类，库内无反向修订：[[Blender系列04：人物面试动画实战]]、[[Blender系列02：操作入口与官方MCP安装]] 自 09-12 后只有 10-14 改名；后续文章沿用同一纪律（[[Voice-Live系列12：数字人弱网表现]] 参数表逐项标"已验（日期）/待测"）

> 评估侧输出（验证报告）本身也有纪律，Blender 实战给出三个可复用样本：① 音频脚本保留了 `atempo` 变速分支，但本次所有片段实际压缩率都是 1.0——**"代码有能力执行"与"本次确实执行了"要分开陈述**；② 验证报告的 `bow_angle_degrees = 41.7` 测的是头部骨骼相对竖直方向的倾角，不能当成髋关节鞠躬角度写进结论——**数字要和它的测量对象绑定**；③ MCP 安装验证中"协议握手成功 + 工具枚举成功 + 后台场景读取成功"加起来仍不等于"端到端可用"——**每个"已完成"绑定它的验证范围**。这三条是分离原则在评估侧的输出规范：评估环节的价值不只在"做了验证"，还在验证结论的陈述精度——范围不明的"已验证"和对象错绑的数字，会让评估信号在下游被放大成错误结论。

### Claim: 缓存 benchmark 测量纪律——只认 usage、失败不算 miss、缺失不补 0、"机制预期 vs 真异常"两层剥离（缓存域续证）
- **ID**：generation-evaluation-separation-c09
- **来源**：[[Prompt-Cache系列03：Luna图文缓存实测]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-29 确认——依据：[[Prompt-Cache系列03：Luna图文缓存实测]] 自 09-16 后只有 10-14 改名；[[prefix-caching]] 2026-11-24 复核后的现行 Claim 仍以"隐式断点在图片之后的零命中是机制预期（Gotcha #1）"与"Chat API 图文异常"为准，与本条的两层剥离口径一致

> 1,899 次请求 benchmark 的可信度来自贯穿全程的测量纪律，是"验证陈述纪律"Claim 的缓存域实例：**只认 usage 不认延迟**（已命中的请求也可能耗时偏长，响应快慢不能作为命中依据）；**失败不算 miss**（HTTP 超时/500/503 单独分类，不进命中率分母）；**字段缺失记"未返回"不补 0**（Chat 未返回 cache write 字段 ≠ 写入为 0）；**图片 token 用"去图校准"差值测**（API 不单独返回 image_tokens，Δ = 带图 input − 去图校准 input ≈ 922~923）；**负对照刻意保留**（explicit 模式不标 marker 的组合按机制就不该命中，用来验证机制而非凑命中率）。异常定性的措辞纪律同样是评估侧输出规范："按官方机制修复后仍不命中"才叫异常（先剥离机制预期层——隐式断点在图片之后导致的零命中是 Gotcha #1 预期行为），且限定"本资源持续复现、疑似实现或部署差异、待厂商确认"；n=2 的 128N 旁证明确标注"纯推测，撑不起结论"。

### Claim: 延迟排查的分解测量方法学——确定性常数与随机变量分开对账；测量口径受架构限制时构造对照组（延迟域续证）
- **ID**：generation-evaluation-separation-c10
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-14
- **最近更新**：2026-11-29
- **置信度**：0.8（生产环境 Playwright n=11 + 多 session 对照实测）
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-29 确认——依据：[[Voice-Live系列03：数字人出场延迟优化]] 10-01 补测沿用同一方法（浏览器 getStats audioLevel 跨底噪判开口、分段中位）；"avatar 模式 WS 上没有 response.audio.delta"获后续实测续证：[[Voice-Live系列12：数字人弱网表现]] 10-14 验证 `output_protocol` 改 websocket 后下行为 `response.video.delta`（音视频同一路分片 MP4），仍无单独的 `response.audio.delta`，[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]] 同口径

> 延迟优化的评估侧四条纪律：① **先实测分解再定位，不猜**——"数字人慢"候选嫌疑五六个，console 计时器一跑，8/16 秒落在 ICE 段一目了然；② **确定性常数与随机变量分开对账**——修复消灭的是确定性常数（8s 兜底每次打满、方差为零），其余各段是随机变量，单次总量对比会把确定性收益和采样噪声混在一起（总量只降 4.73s ≠ 修复只值这么多；按典型值折算期望差恰是 ~7.6s）——**分段数字才是修复效果的干净证据**；③ **多轮实测把典型值从单样本变统计事实**——n=11 Playwright 自动化把首帧从单次样本 3.5s 修正为中位 2.4s，还暴露了单次测量永远看不到的长尾异常（session.updated 17s），"主信号缺席 + 超时告警"与"兜底被打满即主信号失效、值得报警"同源；④ **测量口径受架构限制时构造对照组**——avatar 模式下回复音频只走 WebRTC 轨、WS 上没有 `response.audio.delta`，「语音返回」只能在同区域同配置的无 avatar 直连对照组测到。与缓存域纪律（上一条）同族：评估的第一步是把"机制上必然如此"与"真正待解释的变量"分开。

### Claim: 验证陈述纪律家族的表征域/合成数据域/自我改进域三实例——潜空间验证五步法（探针要弱）、生成与判官分立、"改了之后敢不敢信"
- **ID**：generation-evaluation-separation-c11
- **来源**：[[世界模型系列04：潜空间路线与V-JEPA-2]]、[[世界模型系列05：像素路线与Cosmos]]、[[2026-09-22-Dream-RSI]]、[[空间智能系列03：3D内容生产的两条路线]]
- **首次出现**：2026-09-21
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> ① 表征域：潜空间验证五步法（linear probe 有无 → controlled contrast 是否分离 → latent intervention 因果 → counterfactual rollout 符合物理 → closed-loop planning 能否指导行动；弱解释①②/强解释③④⑤分级），两条纪律——**探针必须弱**（frozen encoder + 最弱可用探针，否则分不清是模型学会还是探针推理）、**latent 误差≠物理误差**（须同时报告位置/速度误差随步长曲线）；"离理解物理世界还有多远要靠实验逐项回答，不靠 benchmark 分数宣告"。② 合成数据域：WFM 生成训练视频必须配物理常识质检员（Cosmos Reason 当判官：生成→过滤→再入库）——生成器与评判器分立两个模型，"否则是用幻觉污染训练集"。③ 自我改进域：自我改进的瓶颈是"改了之后敢不敢信"——SkillOpt 用 held-out validation gate 换可靠性、Dream-RSI 用 replay simulator 换可靠性，同一命题两种解法：评估侧可靠性是自我改进循环的成立条件。附闭环旁证：Astra 用"写代码→渲染→看图→修正"闭环绕过大模型原生 3D 空间理解短板（BenchCAD 95.9%，"LLM 不会算数但会调计算器"同构）——外部验证器补模型短板的又一实例。


### Claim: judge 与 speaker 分离的第四域实例——语音轮次：判断与说出在同一 response 内则无人能否决
- **ID**：generation-evaluation-separation-c12
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> 训练循环、延迟测量、验证纪律之后的第四域：`create_response=true` 时"答完了没"的判断与"接下来说什么"的生成发生在同一个 response 里、无人能否决——这是提示词约束追问行为失效的结构原因。拆成独立 judge 调用（输出结构化 JSON）后，追问从模型自由行为变成应用显式触发的 `response.create`——生成/评估分离原则在实时语音链路的落地形态。

### Claim: FinOps 域实例：ROI 站在接收方算——"成功"由接收方判定不由生成方；评估门控独立于优化目标是内圈 RSI 的刹车；决策层可用不生成文本的模型来做
- **ID**：generation-evaluation-separation-c13
- **来源**：[[FinOps系列01：从token价格到任务花费]]、[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 三条同源的新实例：① 度量侧——生产方看"返回结果没报错 token 少"即完成，接收方看"能否直接用、改的时间是否比自己写还长"才是完成，slop 站生产方最便宜站接收方价值为负，所以 [[cost-per-task]] 的 success 字段由接收方判定，验收口径与优化口径分开（两本账）；② 优化侧——cost per task 直接当 RSI 目标会 Goodhart（省钱但降质：少验证、缩输出、模糊情况直接宣告完成，错误暴露有延迟），判分的评估器不能与被优化策略共享目标函数，"监控、评估"不是成本中心而是内圈可以安全加速的前提（[[data-flywheel]]）；③ 模型侧——TypeSafe Jev 把"该不该执行"交给只返回 typed decision + confidence 的 [[system-one-model]]，生成归 LLM、判断归专门决策层，这是分离原则从流程/角色层下沉到模型层的第一个产品化实例；且校准要两层——模型层（供给方 RLCD）与应用层（使用方用自己的结果标签），跳过后者就是把 0.97 当安全承诺。

### Claim: 语音轮次域续证——judged 模式把 LLM 放在后端出结构化 verdict（允许集合由代码给、有序检查再结论、不给 rubric），speaker 是 `pre_generated` TTS，否决权在校验代码；"受约束生成档模型说什么就播什么"的短板因此消失
- **ID**：generation-evaluation-separation-c14
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **置信度**：0.85
- **状态**：active

> 本页 09-25"judge 与 speaker 分离的第四域实例"的落地形态：judged 模式里 LLM 在**后端**（文本模型 chat 调用、reasoning 关闭）拿候选人的草稿转写只回答一个问题"这句话是不是说完了"，产出的 nudge 文本再作普通文本走 `pre_generated` TTS 播出——**Voice Live 里的模型仍然一句不生成**。LLM 的自由度被限制在一个可以单元测试、可以 eval、可以加守卫的 JSON 输出里，而不是直接对着候选人开口；系列08 内容三档里 nudge 走"受约束生成"档，但生成发生在后端、经代码校验、再以 `pre_generated` 播出，于是那一档原本"模型说什么就播什么、没有否决权"的短板消失——否决权在校验代码手里。judge prompt 与代码的配合写法：**有序检查再给结论**（reasoning 关闭的小模型直接问"要不要说话"会把停顿当"还在说"，让它先引用"最后几个词"再判"是否说完"最后才给 verdict，顺序本身就是约束）；**允许的 verdict 由代码给**（prompt 写 "Allowed verdicts right now: wait, nudge."，parse 时不在集合内一律 `wait` 并发 error 事件，prompt 与代码引用同一份集合）；**不给它不需要的信息**（nudge 不需要 rubric 就不放——模型看不见的东西无从泄露，少一段上下文等于少一种泄露少一份 token）；**输出形状再过一遍代码**（长度上限、泄露守卫、疑问句守卫，任一不过就静音，"宁可不说，不可说错"）；**persona prompt 在前、契约在后并声明覆盖**（管理员可改语气改不动规则）。配套原则表"能用机制绝不用 prompt，prompt 只管模型生成的字"归 [[architecture-constraint-over-agent-learning]]。

> 2026-10-08 补充（Voice Live 系列14 第九节）："为什么不把 judge 的模型直接接到 `create_response`"给出三道独立的墙——题从哪来变了（题库逐字 vs 模型自编）、`create_response` 是单布尔表达不出"只判决、绝不即兴"的窄合同、结构化契约 / 引用检查 / 泄漏守卫 / 超时转 `wait` 一条自由语音 turn 全给不了。即 judge "用模型"与 `create_response` "用模型"不是同一个杠杆，判断与开口是刻意分开而非"能复用却没复用"。

### Claim: 测量工具的可观测性纪律（弱网域续证）——六轮里五轮无效全在测试工具而非被测逻辑；转向点是让工具报告它测到了什么而不只是通过或失败；限速范围要与生产拓扑一致；实测锚点与推导区间分开标；"有没有声音"用瞬时量不用累积计数器
- **ID**：generation-evaluation-separation-c15
- **来源**：[[Voice-Live系列12：数字人弱网表现]]
- **首次出现**：2026-09-30
- **最近更新**：2026-10-02
- **置信度**：0.85
- **状态**：active

> 弱网自适应端到端验证六轮，前五轮失效原因全在工具：① 假麦克风音频文件路径是占位符，Chromium 静默接受不存在的文件、喂进去的是静音，前两轮什么都没测到；② 指标把静音当损伤（上一条的下游）——面试官沉默是常态，程序一直以为网络很糟、画面不敢开回来；③ 探针脚本在 ES module 环境下取自身路径的写法失效，落盘 JSON 根本没写出去；④ 最贵的一条：**没有钉住被测对象**——默认形象是照片数字人，它在丢包下解码毫无问题，主触发在这个配置下不可能开火，前五轮都在测一个不可能触发的条件，换成 1080p 后一轮定案。真正让局面转向的改动不是任何一个修复，而是**让工具报告它测到了什么**：每个采样窗口落一行 JSON、可听与原始补偿率并排打印、采样器每十个样本吐一次摘要。其他三条方法学：**限速范围要与生产拓扑一致**——第一次跑 office-tight 以下三档六轮全失败是因为限速包含了后端到 Azure 的 TCP，1% 丢包加 80 ms 让 TLS 握手过不去、会话根本没建，而生产上后端在 Azure 内、客户办公网只承载浏览器两条流，修正为视频档位只限 UDP；Chrome DevTools 限速只作用于 HTTP / WS 不影响 WebRTC UDP，必须 OS 层（dnctl + pfctl）。**实测锚点与推导区间分开标**——客户网络 A~E 五级里 A 级是推导值（亚洲机器做不出 150 ms 以下 RTT）、B~E 有实测锚点，"未测过的不冒充测过"，并附七项待补台架测试把推导列换成实测。**判断"有没有声音"不能用累积计数器**——补偿率回答"到达的音频有多少是编出来的"，回答不了"此刻是否有人在说话"，后者用瞬时 `audioLevel` 跨底噪判断（静音 0.0000~0.0010 vs 有声 0.09~0.47，两个数量级间隔），`totalSamplesReceived` 或"`totalAudioEnergy` 有增长"都会误判。另一条与本页"数字绑定它的测量对象"同构：第六节的 31% 是含静音的原始比值，更正后可听补偿率 21.9%，**原文数字保留并加注、不悄悄改**，核心结论另靠三项与静音无关的证据支撑。

### Claim: agent 路由域实例——"调用成功、格式正确、参数回显"都不能证明某个 agent 接手了；要用只有它才会产生的指纹、问裸问题、设两组对照，且测试题要先确认不在被测方的资料里
- **ID**：generation-evaluation-separation-c16
- **来源**：[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **置信度**：0.8
- **状态**：active

> 经 Work IQ 传 `agentId` 调 Copilot Studio agent 曾被判可行并上线：格式是调用方提示词要求的（生成方自己产出了"证据"）、`agentId` 对任意值回显、变慢另有解释——评估方读的全是生成方能伪造的信号。纠正法：选 agent 指令才会产生的指纹（`RELATED` 行）、去掉提示词里的格式要求、在"直接用 agent / 待测路径 / 不经过 agent"三处问并按矩阵判读，结论 `agentId` 被忽略。后续反例补一条纪律：被测方挂了知识源时，"资料外问题"可能已被写进资料（本库的实验记录又成了知识库 agent 的知识源，agent 合法答出），测试题要先 grep 知识文件。属"有能力执行 vs 本次确实执行"分开陈述的同族。

### Claim: 工程优化域实例：生成设计变快变便宜后，瓶颈转到评估——高保真仿真每个设计要几天到几周，评估的可信度和速度决定了能优化到哪
- **ID**：generation-evaluation-separation-c17
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> OpenAI 马自达博客的原话（2026-12-18 全文核对）："generating new designs becomes faster and less costly, and the bottleneck shifts to evaluating those designs through high-fidelity physics simulations"。agent 团队并行探索得越多，仿真时间越成为瓶颈；换成代理模型提速后，代理的准确性与适用范围又成了新瓶颈，且可能被钻空子。博客给出的研究方向是让 agent 学会何时信近似预测、何时花钱跑高保真仿真。和 [[model-harness-codesign]] 新增的"harness 价值往评估侧移"是同一判断在两个层面：训练侧（验证器决定后训练能力边界，见 [[rlvr]]）与使用侧（评估决定 agent 能被放手多远）。

## 冲突与演进

- 2026-04-02：从三家公司的实践中识别出共同模式。
- 2026-04-16：Meta-Harness 论文提供了更精确的 Guides/Sensors 双重控制框架。（2026-11-24 更正：Guides/Sensors 出自 Böckeler 的文章，不是该论文，见下方复核记录。）
- 2026-06-29：去AI味文章提供文本生成域的实例（Writer→Humanizer→Reviewer），表明该原则跨域成立。
- 2026-07-20：SDD/Spec Kit 提供合规/规格验证域实例（"AI 起草，人类拍板，脚本验证"），且评估侧分层出"人类判断 vs 确定性脚本"两级。
- 2026-08-03：Evaluator→Reward 链路篇提供训练循环域实例——judge ≠ policy 是 rubric-as-reward 时代 reward hacking 的第一道防线。
- 2026-08-04：Orca 笔记提供人机异步分工实例（生成给 Agent、评估留人且移动化）；内容工程师篇提供人机协作角色纪律实例（"你就是 reward model"，谄媚是对评估者的 hack）。
- 2026-09-12：Blender 系列提供验证报告陈述纪律实例（能力/执行分陈、数字绑定测量对象、"已完成"绑定验证范围）——分离原则延伸到评估侧的输出规范。
- 2026-09-16：注入缓存域（Prompt Cache 系列03 benchmark 纪律）与延迟域（Voice Live 系列03 分解测量方法学）两条续证——"验证陈述纪律"族 Claims 现覆盖 DCC 验证/缓存 benchmark/延迟排查三个域，共同内核是"机制预期与真异常分层剥离"。
- 2026-09-28：注入 FinOps 系列 01/02 + Jev 文三源 Claim——分离原则新增度量域（ROI 站接收方）、优化域（评估门控作 Goodhart 刹车）与模型域（判断用不生成文本的决策模型）三个实例；"两本账分家"在 FinOps 语境续证。

- 2026-10-02：注入 Voice Live 系列09（judged 模式后端 judge + `pre_generated` speaker，否决权在校验代码——09-25 第四域实例的落地形态）与系列12（测量工具可观测性纪律：工具要报告测到了什么、限速范围与生产拓扑一致、实测锚点与推导区间分开标、瞬时量 vs 累积量）两条 Claim；弱网降级实施归 [[weak-network-adaptive-degradation]]。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 3、长效 4
- 2026-11-24：/revalidate——确认 2（三家公司分离原则、Orca 移动端评估侧 0.7 → 0.8）、降级 1（Guides/Sensors 出处改为 Böckeler 文章，只有 Sensors 对应评估，0.8 → 0.65）；摘要同步修改。
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 3 条
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 3（验证陈述纪律标理论长效；缓存与延迟两条测量纪律按库内后续实测续证）
- 2026-12-18：注入工程优化域实例（马自达博客：生成变便宜后瓶颈转到评估）。

## 关联概念

- [[harness-engineering]] — `grounds` 生成-评估分离是 Harness 设计的核心架构原则
- [[negative-feedback]] — `uses` 评估结果作为负反馈驱动生成修正
- [[cost-per-task]] — `grounds` success 字段由接收方判定、验收口径与优化口径分开，是分离原则给 FinOps 度量设计的直接约束
- [[ai-writing-fingerprint]] — `uses` Writer → Humanizer → Reviewer 是去 AI 味的 agent 层做法

## 来源日记

- [[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]] — Section 四 三家公司独立演化的共同设计原则
- [[2026-04-16-Meta-Harness]] — 论文的 proposer 生成、评估集打分外循环；笔记里转述的 Guides/Sensors 分法（出自 Böckeler 文章）
- [[去除AI味]] — Writer→Humanizer→Reviewer 三者分离（文本生成域实例）
- [[Spec-Kit系列00：SDD、TDD与V-Model融合]] — "AI 起草，人类拍板，脚本验证"（合规/规格验证域实例）
- [[从Evaluator到Reward-Function]] — judge ≠ policy 分离是 reward hacking 第一道防线（训练循环域实例）
- [[Orca使用笔记：多Agent编排与远程互动]] — 编写权给 Agent、手机保留指挥+审阅+提交（人机异步分工实例）
- [[与AI相处之道二：内容工程师]] — 人肉 gen-eval 系统、"你就是 reward model"（人机协作角色纪律实例）
- [[Blender系列04：人物面试动画实战]] — 验证报告陈述纪律（能力/执行分陈、数字绑定测量对象）
- [[Prompt-Cache系列03：Luna图文缓存实测]] — 缓存 benchmark 测量纪律与异常定性措辞（缓存域续证）
- [[Voice-Live系列03：数字人出场延迟优化]] — 延迟分解测量方法学与直连对照组设计（延迟域续证）
- [[FinOps系列01：从token价格到任务花费]] — ROI 站接收方、成功判定归接收方、验收与优化口径分开（度量域实例）
- [[FinOps系列02：数据飞轮与RSI]] — 评估门控独立于优化目标、两本账分家、先把 reward 做稳（优化域实例）
- [[TypeSafe-Jev：可校准的决策原语]] — 生成归 LLM、判断归 typed 决策层；两层校准（模型域实例）
- [[Voice-Live系列09：脚本朗读的机制化]] — 第五节代码与 prompt 分工、5.3 judge prompt 与代码配合（语音轮次域落地形态）
- [[Voice-Live系列12：数字人弱网表现]] — 第二节测量方法与方法学坑、7.5 六轮五轮无效的工具教训、7.6 实测锚点与推导区间分开标
- [[Voice-Live系列14：模型接入的三条路径]] — 第九节：judge 用模型与 create_response 用模型不是同一个杠杆
- [[Copilot-Studio系列07：如何确认是Agent在回答]] — 指纹 + 两组对照判定 agent 是否接手（agent 路由域实例）
- [[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]] — 拒答测试题要先确认不在知识源里
- [[GPT-6.3-Astra升级背后的后训练逻辑]] — 生成变快后评估成为瓶颈、代理模型的可信度

