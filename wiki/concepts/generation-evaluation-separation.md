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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[generation-evaluation-separation-c01]] 三家公司独立演化出同一个分离原则（可用 · active）
- [[generation-evaluation-separation-c02]] Guides 与 Sensors 的前馈/反馈分法里，Sensors 是分离原则在 harness 控制面的落点；Meta-Harness 的"proposer 生成、评估集打分"是同一分离（可用 · active）
- [[generation-evaluation-separation-c03]] 写作去AI味的 Humanizer multi-pass 是分离原则在文本生成域的实例（待验证 · active）
- [[generation-evaluation-separation-c04]] SDD 的"AI 起草，人类拍板，脚本验证"是分离原则在合规/规格验证域的实例（待验证 · active）
- [[generation-evaluation-separation-c05]] rubric 时代的 reward hacking 防御与分离原则同构——训练循环域实例（待验证 · active）
- [[generation-evaluation-separation-c06]] Orca 人机异步分工——编写权给 Agent、手机保留指挥+审阅+提交，是评估环节的移动化实例（可用 · active）
- [[generation-evaluation-separation-c07]] 内容工程师是人肉评估侧编译器——"你就是 reward model"（待验证 · active）
- [[generation-evaluation-separation-c08]] 验证报告的两条陈述纪律——"有能力执行"与"本次确实执行"分开陈述、每个数字绑定它的测量对象（待验证 · active）
- [[generation-evaluation-separation-c09]] 缓存 benchmark 测量纪律——只认 usage、失败不算 miss、缺失不补 0、"机制预期 vs 真异常"两层剥离（缓存域续证）（已验证 · active）
- [[generation-evaluation-separation-c10]] 延迟排查的分解测量方法学——确定性常数与随机变量分开对账；测量口径受架构限制时构造对照组（延迟域续证）（已验证 · active）
- [[generation-evaluation-separation-c11]] 验证陈述纪律家族的表征域/合成数据域/自我改进域三实例——潜空间验证五步法（探针要弱）、生成与判官分立、"改了之后敢不敢信"（待验证 · active）
- [[generation-evaluation-separation-c12]] judge 与 speaker 分离的第四域实例——语音轮次：判断与说出在同一 response 内则无人能否决（待验证 · active）
- [[generation-evaluation-separation-c14]] 语音轮次域续证——judged 模式把 LLM 放在后端出结构化 verdict（允许集合由代码给、有序检查再结论、不给 rubric），speaker 是 `pre_generated` TTS，否决权在校验代码；"受约束生成档模型说什么就播什么"的短板因此消失（待验证 · active）
- [[generation-evaluation-separation-c15]] 测量工具的可观测性纪律（弱网域续证）——六轮里五轮无效全在测试工具而非被测逻辑；转向点是让工具报告它测到了什么而不只是通过或失败；限速范围要与生产拓扑一致；实测锚点与推导区间分开标；"有没有声音"用瞬时量不用累积计数器（已验证 · active）
- [[generation-evaluation-separation-c16]] agent 路由域实例——"调用成功、格式正确、参数回显"都不能证明某个 agent 接手了；要用只有它才会产生的指纹、问裸问题、设两组对照，且测试题要先确认不在被测方的资料里（待验证 · active）
- [[generation-evaluation-separation-c17]] 工程优化域实例：生成设计变快变便宜后，瓶颈转到评估——高保真仿真每个设计要几天到几周，评估的可信度和速度决定了能优化到哪（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[cost-per-task-c03]] ROI 必须站在接收方算——"成功"的判定归接收方，验收口径与优化口径分开（待验证 · active）

**说明本页关联的 Claim**

- [[ai-writing-fingerprint]] `uses` 本页：[[generation-evaluation-separation-c03]]
- 本页 `grounds` [[cost-per-task]]：[[cost-per-task-c03]]
- [[meta-harness]] `implements` 本页：[[generation-evaluation-separation-c02]]
- [[recursive-self-improvement]] `constrains` 本页：[[cost-per-task-c03]]
- [[rubric]] `uses` 本页：[[generation-evaluation-separation-c05]]
- [[spec-driven-development]] `implements` 本页：[[generation-evaluation-separation-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c17）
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
- [[feedback-loop]] — `uses` 分离出的评估结果要回灌进闭环、驱动修正才有意义

## 来源日记

- [[Vibe-Coding系列01：Harness-Engineering的来龙去脉|Vibe Coding系列01]] — Section 四 三家公司独立演化的共同设计原则
- [[2026-04-16-Meta-Harness]] — 论文的 proposer 生成、评估集打分外循环；笔记里转述的 Guides/Sensors 分法（出自 Böckeler 文章）
- [[去除AI味]] — Writer→Humanizer→Reviewer 三者分离（文本生成域实例）
- [[Spec-Kit系列00：SDD、TDD与V-Model融合]] — "AI 起草，人类拍板，脚本验证"（合规/规格验证域实例）
- [[从Evaluator到Reward-Function]] — judge ≠ policy 分离是 reward hacking 第一道防线（训练循环域实例）
- [[Orca使用笔记01：多Agent编排与远程互动]] — 编写权给 Agent、手机保留指挥+审阅+提交（人机异步分工实例）
- [[与AI相处之道系列02：内容工程师]] — 人肉 gen-eval 系统、"你就是 reward model"（人机协作角色纪律实例）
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

## 修改记录

- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[generation-evaluation-separation]] `grounds` [[harness-engineering]]｜—｜批准关系 [[generation-evaluation-separation]] `grounds` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d61b4e1e
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[generation-evaluation-separation]] `uses` [[negative-feedback]]｜—｜批准关系 [[generation-evaluation-separation]] `uses` [[negative-feedback]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d61b4e1e
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜新增关系 generation-evaluation-separation `uses` feedback-loop｜—｜批准关系 [[generation-evaluation-separation]] `uses` [[feedback-loop]]：用户裁决反向：原 feedback-loop uses generation-evaluation-separation（2026-12-28 /evolve-wiki 逐条确认）｜校验 3589e9ff
