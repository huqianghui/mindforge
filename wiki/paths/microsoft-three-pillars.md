---
title: "学习路径：微软 AI 三支柱"
created: "2026-11-07"
updated: "2026-12-23"
tags:
  - wiki
  - path
  - github-copilot
  - copilot-studio
  - foundry
path_id: "microsoft-three-pillars"
audience: "自己 + CSA 团队"
gap_topics:
  - agent-memory
  - model-harness-decoupling
  - agent-tooling
  - agent-authorization
signals:
  - "GitHub Changelog（github.blog/changelog）"
  - "Microsoft Foundry Blog 与 Foundry What's new"
  - "Copilot Studio What's new"
  - "Microsoft Entra Agent ID 与 Agent 365 文档更新"
---

# 学习路径：微软 AI 三支柱

GitHub Copilot、Copilot Studio、Foundry Agent Service 是微软 AI 技术栈的三个支柱，学微软技术栈绕不过去。图谱里这些知识是网状的，这条路径把它们排成一个顺序：先建立全景，再补三个产品共用的底座（harness、三层划分、身份），然后逐个支柱，最后回到"怎么组合"。

**怎么用**：按站点顺序读，每站读完对照「算会」逐条自查，都能说出来、判断出来才进下一站。「算会」也是自测题库的出题来源。标 ⚠️ 的站点依赖的 Claim 里有 stale 的，读的时候以复核行为准，或先跑 `/revalidate` 对应页面。

**预计总用时**：约 13~16 小时（按读 wiki 页 + 关键原文估算，不含动手实验）。

## 第 1 站 · 全景：三个支柱怎么分工

- **读**：[[microsoft-ai-ecosystem]]（领域根节点，三个支柱与共用底座的归口）、[[azure-copilot-ecosystem]]（Claim「微软 AI 技术栈有三个支柱」「生态里补上了低代码构建与应用托管两层」）、[[Foundry-Agent与Copilot-Studio的选型]]（「两个平台加一层语音」「技术差异」两节）
- **前置**：无
- **用时**：约 45 分钟
- ⚠️ [[azure-copilot-ecosystem]] 里讲三支柱的 c09~c11 三条是 stale（待验证、只有推断），结论仍可读；这三条讲的是整个微软生态，2026-12-23 起归口改为 [[microsoft-ai-ecosystem]]，原节点只讲 Azure 自带的 Copilot 一层
- **算会**：
  - 能说出三个产品各自面向谁、怎么计费、治理建在什么地基上（GitHub Enterprise / Power Platform / Azure 订阅）
  - 能说出把三者连起来的两样东西：同一套 Copilot harness，治理面的 Entra Agent ID 与 Agent 365
  - 能解释为什么"Copilot Studio 和 Foundry 选哪个"是个错问题——两者不在同一层，真实问题是每一层用谁

## 第 2 站 · 底座：harness 与三层划分

- **读**：[[harness-engineering]]（Claim「选 harness 就是选行为语义」）、[[agent-harness]]（Claim「harness 按归谁、能不能改分三类」「Agent framework 是 dev-time 概念，harness 是 run-time 实体」「Copilot Studio 把 harness 与 runtime 打包出售」）、[[agent-infra-three-layers]]
- **前置**：第 1 站
- **用时**：约 1 小时
- ⚠️ [[agent-infra-three-layers]] 三条和 [[agent-harness]] 的 c02、c05 都是待验证（只有推断）；三层划分是一组 PoC 文章的归纳，读时把它当框架，不当官方定义
- **算会**：
  - 能用一句话区分 framework、harness、runtime、platform，并各举一个微软的例子
  - 能把三个支柱放进"harness 自己搭还是现成 × runtime 自己运营还是托管"矩阵，说出各自落在哪一格
  - 能解释为什么 Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面，两者不冲突

## 第 3 站 · 身份：Entra Agent ID

- **读**：[[entra-agent-id]]、[[Entra-Agent-ID的双层身份模型]]、[[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]]（Claim「blueprint 与 tenant 有两个互相独立的维度」「微软自己的产品用法不同」）
- **前置**：第 2 站
- **用时**：约 1.5 小时
- ⚠️ [[entra-agent-id]] 的 c13（两个维度）是 stale，c04、c15、c17 是待验证；其余 13 条可用或已验证
- **算会**：
  - 能画出 blueprint 与 agent identity 的 1:N 关系，说清凭据在哪、为什么 agent identity 自己没有凭据，并说出这是 multi-instance 模式的说法——single-instance 模式直接用共享的 client ID
  - 能说出三个产品里"Agent ID"对应的粒度不同：Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint；比较或审计前先看是哪个 blueprint、几个实例
  - 能复述 token 流程的三个阶段
  - 能说清 Entra OAuth 授权与 Azure RBAC 是两套体系，以及 Foundry 里发布前后身份怎么变、RBAC 为什么要重新分配
  - 能说出接 Agent 365 SDK 的前提：不绑定 Copilot Studio，但租户里至少一个用户有 E7 或 Agent 365 许可，否则遥测被静默丢弃

## 第 4 站 · 支柱一：GitHub Copilot

- **读**：[[github-copilot]]、[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **前置**：第 2 站
- **用时**：约 1.5 小时
- **算会**：
  - 能说出 GitHub Copilot 的四层（入口、harness、执行位置、治理），以及五个入口为什么共享同一个 session
  - 能解释 Fusion 的 effort 三档与 Single / Cascade / Critique 三种工作方式，以及代价是什么
  - 能说出二次开发的三层，指出哪一层和 Foundry 是同一个 harness
  - 能对客户说清和 Codex、Claude Code、Cursor 比的长板与短板，以及选型先问的两个问题

## 第 5 站 · GitHub Copilot 的记忆：Memory 与 Dreaming

- **读**：[[agent-memory-lifecycle]]、[[GitHub-Copilot系列02：Memory、Dreaming与自我改进]]、[[GitHub-Copilot系列03：Memory与Dreaming的分层配置]]；[[agent-memory-lifecycle]]（「记忆不授予任何权限」）
- **前置**：第 4 站
- **用时**：约 1.5 小时
- ⚠️ 「记忆不授予任何权限」（c09）与 c06 是 stale，其余 7 条可用
- **算会**：
  - 能讲清一条记忆的生命周期：产生、写入过滤、检索与 citations 核对、投票、过期，以及为什么只有 upvote 续期
  - 能说出 Dreaming 三类能力各自的生效方式，以及"关掉不等于回滚"
  - 能按企业 → 组织 → 个人账号 → 个人仓库四层，从个人页面的 Disabled 反推卡在哪一层
  - 能说出为什么跨任务的记忆不能当作"上次已经批准过"，可变事实使用前要重新核对

## 第 6 站 · 支柱二：Copilot Studio

- **读**：[[copilot-studio]]、[[Copilot-Studio系列01：产品全景与环境]]、[[Copilot-Studio系列02：Connector与连接]]、[[Copilot-Studio系列05：Agent的存储与标识]]
- **前置**：第 2 站
- **用时**：约 2 小时
- ⚠️ [[copilot-studio]] 的 c01~c03（地基、环境、连接池）是 stale，对应「算会」前两条读时以原文为准；c04~c10 都已验证
- **算会**：
  - 能说清 Power Platform 与 Copilot Studio 的关系：agent、workflow、app 共享什么、不共享什么
  - 能解释环境、连接池、DLP 的作用，以及企业租户里 Connector 选型为什么先查允许列表
  - 能说出 agent 在 Dataverse 里的存储方式（`bot` / `botcomponent`），以及程序化修改为什么不能模拟键入
  - 能说出发布、渠道、认证三者的依赖关系

## 第 7 站 · Copilot Studio 的 harness 选型

- **读**：[[copilot-studio-harness-selection]]、[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Copilot-Studio系列07：如何确认是Agent在回答]]
- **前置**：第 6 站
- **用时**：约 1 小时
- **算会**：
  - 能说出官方现列的三种 harness（Microsoft Copilot、Customer Conversation、Standard）各管什么，以及为什么 harness 是建 agent 时唯一的不可逆选择；选型页已按三种改写，系列 03 的正文是 2026-10 的四种口径（Standard、GitHub Copilot、Copilot Chat、Customer Conversation），开头有更新说明：Microsoft Copilot harness 的职责对应原来的 GitHub Copilot harness，Copilot Chat 已不单列（官方页面没有写明改名）
  - 能按任务重量给出选型建议，并说出"能否被应用同步调用"对当时实测的四种都是否
  - 能设计一个"确认真是 agent 在回答"的对照实验（指纹 + 两组对照）

## 第 8 站 · Copilot Managed Runtime

- **读**：[[copilot-managed-runtime]]、[[Copilot-Managed-Runtime系列01：托管环境对比与选型]]、[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]；[[copilot-managed-runtime]]（「创作入口再多，产物都是同一种静态 SPA」「SharePoint 和 Managed Runtime 不在同一层」）
- **前置**：第 6 站
- **用时**：约 1.5 小时
- ⚠️ 指定读的两条（c11「创作入口再多……」、c12「SharePoint 和 Managed Runtime 不在同一层」）和 c01 是 stale，c08 待验证；其余 8 条已验证
- **算会**：
  - 能用"是否需要知道你是谁、是否需要一把不能放前端的凭据"判断一个功能该不该放进 managed app
  - 能说出在 managed app 里调 AI 走得通和走不通的路，以及原因（宿主中介沙箱、只能经 Connector）
  - 能说出 App state 与 Dataverse 的分工，以及 perUser 为什么要手改 schema
  - 能说出 Copilot Studio 生成的应用和手写 React 应用为什么能力和限制没有本质差别，以及 SharePoint 的两种角色

## 第 9 站 · 支柱三：Foundry Agent Service

- **读**：[[foundry-agent-service]]、[[agent-sandbox]]、[[Foundry-Agent三种形态对比与选型]]、[[Foundry-Toolbox与Skills解析]]；[[foundry-agent-service]]（「Hosted Agents 已包了自建 agent runtime 里最费劲的几块」）
- **前置**：第 2、3 站
- **用时**：约 2 小时
- ⚠️ [[foundry-agent-service]] 的 c01（运行时归谁）、c02（运行模型）、c04（接缝硬约束）是 stale，等级仍是可用 / 待验证，结论可读，产品细节以官方文档为准
- **算会**：
  - 能说出 Prompt Agent 与 Hosted Agent 的"运行时归谁"差异，以及 Workflow Agent 去了哪里
  - 能说出 Hosted Agent 的运行模型：每 session 一个 VM 级沙箱、闲置超时（默认 15 分钟、可配置，两篇官方文档给的上限不一致）、三种调用协议各自适合什么
  - 能解释 skill 在 Foundry 里怎么交付（toolbox + MCP Resources），以及为什么只有用 Copilot harness 的 Prompt Agent 能直接挂 skill

## 第 10 站 · Foundry 的选型

- **读**：[[foundry-agent-type-selection]]；[[foundry-agent-type-selection]] 后加的两条（「按 loop 归谁分三类 agent」「在 AKS 上自建的理由只剩三类」）
- **前置**：第 9 站
- **用时**：约 45 分钟
- ⚠️ c07（Workflow Agent 退役）与 c09（反向判据）是 stale；Workflow 退役的公告日期 2026-12-01 已过，退役后的状态没有再核对；c11、c12 待验证
- **算会**：
  - 能按三档（Prompt / Prompt + Copilot harness / Hosted）给出选型判断，并说出每档的触发信号
  - 能说出 Voice Live 与 Prompt、Hosted 两类 agent 的组合方向为什么相反
  - 能说出 Hosted 的成本模型：container compute 买的是什么
  - 能按"loop 归谁"把 agent 分成 A、B、C 三类，并说出只有哪一类值得放到 AKS 上自建

## 第 11 站 · 汇合：分层组合与接缝

- **读**：[[microsoft-ai-pillars-selection]]、[[Foundry-Agent与Copilot-Studio的选型]]（「必须遵循的硬约束」「决策树」两节）、[[foundry-agent-service]]（Claim「硬约束集中在接缝上」）、[[agent-platform]]（Claim「一个完整的 agent 方案要七层」）、[[ai-gateway]]（Claim「网关有两种定义」）、[[Agent基础设施系列05：完整Agent方案的三条路线]]、[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
- **前置**：第 5、7、8、10 站
- **用时**：约 1.5 小时
- ⚠️ [[microsoft-ai-pillars-selection]] 七条都是待验证，c03、c04、c06 还是 stale；[[Foundry-Agent与Copilot-Studio的选型]]「必须遵循的硬约束」一节写的"managed app 同步调用只能用 Standard harness"已被已验证的 Claim 推翻（四种 harness 实测都调不到，见 [[copilot-studio-harness-selection]] c03），以 Claim 为准
- **算会**：
  - 给一个客户场景（如"员工在 Teams 里用、要接内部系统、要语音"），能按"入口 → 大脑要不要自己控制 → 语音 → 治理"给出组合方案
  - 能说出三处接缝上的硬约束，以及哪些是可以任选、只有 trade-off 的地带
  - 能说出 2026 年三条产品线的汇合方向
  - 能说出微软栈拼齐完整 agent 方案七层时出了 Azure 的边界：第三方平台的 agent 只能只读同步进 Agent 365，网关拆成 AI Gateway、APIM、AGC 三个产品，托管运行时只在 Azure 上
  - 能区分两种"网关"：AI Gateway 只管调了它端点的模型和工具流量，Agent Grid 在沙箱外截获已登记成员的全部流量
  - 能说出和客户第一次沟通先问的三个问题，以及为什么"谁来长期维护"往往比功能差异更决定选哪个平台

## 前沿站 · 正在发生的变化

三支柱变化很快，这一站放还没完全进 wiki、或刚被复核改过的变化。「算会」统一是：**能说出它改变了上面哪一站的哪条结论**。2026-W47 周报建议 Ignite 之后重走第 8~10 站。2026-12-23 刷新时核对：下面前三条仍未进 wiki。

- **Foundry hosted agent 可以跑在客户自己的 AKS 上**（2026-W47 Ignite 预览，W51 周报再次列出）→ 影响第 9、10 站：Hosted 与"在 AKS 上自建"之间多了"托管控制面 + 自有集群"这一档，"自建的理由只剩三类"要重评
- **Hosted agent 出站控制 GA、内存快照预览，Foundry 语音 agent GA**（2026-W47）→ 影响第 9、10 站：Hosted 的治理与冷启动描述要更新；语音 agent 可接 Teams Phone、Twilio、Genesys
- **Copilot Studio agent 可本地构建并托管到 Copilot Managed Runtime，Agent 365 加成本管理**（2026-W47，第三方整理，未核对官方原文）→ 影响第 6~8 站：Copilot Studio 与 Managed Runtime 的边界在收拢
- **Microsoft Agent Framework 的 Durable Task 扩展 GA**（2026-W50 周报）→ 影响第 2、9 站：agent 会话与工作流可以跨重启跑几天，Hosted 之外多了一种持久执行的选项
- **MAI Realtime 1：微软第一个自研语音到语音模型，Voice Live 同步上了 Realtime Flash 1**（W48~W51 周报）→ 影响第 10、11 站：语音层除 GPT-Realtime / GPT-Live 外多了微软自家的模型
- **换 harness，安全评测结论也会变**（arXiv 2612.09954，2026-12-23 差距报告）→ 影响第 2、7 站：同一模型在不同 harness 上安全相关行为最多差 46 个百分点，"选 harness 就是选行为语义"也适用于安全；客户拿模型的安全评测结论时，要问是在哪个 harness 上测的

已经进 wiki 的变化（2026-12-23 移出前沿站）：Copilot Studio harness 现行三种口径（第 7 站）、Microsoft Copilot harness 进入 Foundry（第 9、10 站）、Foundry 发布模型迁移（第 3 站）。

## 毕业标准

不看资料，能对一个陌生客户场景在 15 分钟内画出"三支柱怎么组合"的草图，每个选择都能说出依据和一条风险；说不出依据的那一层，回到对应站点。

## 这条路径暴露的缺口

排路径时发现缺这些页，补上后路径会更完整：

- **概念页缺失**：Power Platform 地基（环境、Dataverse、DLP 目前散在 [[copilot-studio]] 里）、M365 Copilot 本体与声明式 agent、Agent 365、Microsoft Agent Framework、Work IQ；2026-12-23 新建了领域根节点 [[microsoft-ai-ecosystem]]，但讲三支柱的三条 Claim 还挂在 [[azure-copilot-ecosystem]] 名下，宜改由根节点作主节点
- **决策页缺失**：员工侧与客户侧入口的选择（"三支柱怎么选与组合"已补为 [[microsoft-ai-pillars-selection]]，"语音 agent 的构建方式"已补为 [[voice-agent-build-approach]]）
- **stale 回升**：2026-12-23 证据迁移后 stale 改由脚本按时效计算，路径上 18 个节点共 49 条 stale，集中在 [[microsoft-ai-pillars-selection]]、[[copilot-studio]]、[[foundry-agent-service]]、[[copilot-managed-runtime]]，这四页宜先 `/revalidate`
- **原文与 Claim 冲突**：[[Foundry-Agent与Copilot-Studio的选型]] 的"硬约束"与问题 9 仍写 managed app 只能同步调 Standard harness，和已验证的 [[copilot-studio-harness-selection]] c03 矛盾，原文待改
- **harness 口径**：[[copilot-studio-harness-selection]] 已按官方三种加现行口径说明（2026-11-24），但选项分析仍按四种展开，素材更新后可重写成三种
