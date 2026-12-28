---
title: "Computer Use"
created: "2026-08-30"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - agent
  - computer-use
  - browser-use
aliases:
  - "Browser Use"
  - "桌面控制"
  - "浏览器操作"
related:
  - "[[agent-loop-architecture]]"
  - "[[model-harness-codesign]]"
  - "[[skill-runtime]]"
  - "[[harness-portability-spectrum]]"
  - "[[vision-language-action-model]]"
  - "[[system-one-model]]"
---

# Computer Use

## 摘要

Computer Use 是 agent 直接操作 UI 层（而非 API 层）的能力：观察屏幕/页面状态（截图、DOM、Accessibility Tree），执行点击、输入、滚动等人类动作。广义的 Computer Use 是一切 GUI 控制，浏览器也是 GUI，因此它**包含** Browser Use——Browser Use 是 Computer Use 在浏览器域的子集；狭义的"原生桌面 Computer Use"特指通过操作系统接口控制桌面，此时它与 Browser Use 是**并列的两条执行路径**。Chrome integration 是接入用户浏览器的方式，不是两者之间的一层；产品栏目、操作能力、接入方式、观察方式另作正交维度理解（2026-10-13 系列一重写的澄清）。这条能力路线的价值在于绕开 API 对接（SaaS 接口变更、跨部门审批），把"用户已经会用的业务界面"直接当作 agent 的操作对象；代价是维护对象从 API 契约变成页面语义。

本概念的核心工程认知有三条主线：① **action loop 协议**——模型提议动作、handler 翻译执行、重新观察验证的循环，是 agent loop 在 GUI 操作域的实例化；② **Skill 是说明书、Runtime 才是手脚**——工具/Skill 声明处处可见，但执行 runtime 决定能力归属（Codex CLI vs App 的能力分界实证）；③ **执行位置决定补位形态**——能力越贴近用户本地状态（登录态、桌面、系统权限），缺位时越只能在客户端补。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[computer-use-c01]] 广义 Computer Use ⊃ Browser Use——操作 UI 层而非 API 层；Chrome integration 是接入方式而非中间层，狭义"原生桌面 Computer Use"与 Browser Use 是并列执行路径（待验证 · active）
- [[computer-use-c02]] 包含关系之外的正交维度——产品栏目、操作能力、接入方式、观察方式分开理解，产品设置里的归类不等于技术层级；headless/headed 与 Profile 也是两个独立维度（待验证 · active）
- [[computer-use-c03]] action loop 是 agent loop 在 GUI 操作域的实例化——协议层/翻译层/执行层分离，官方只给协议不给执行器（可用 · active）
- [[computer-use-c04]] 语义操作优先、坐标操作兜底——Codex 与 Orca 两个独立实现同构收敛（待验证 · active）
- [[computer-use-c05]] Skill 是说明书、Runtime 才是手脚——CLI/App 共享 Skill 发现机制但执行 runtime 不对等（已验证 · active）
- [[computer-use-c06]] 执行位置决定能力归属——Computer Use / Browser Use / Web Search 三例同构，能力越贴近本地状态补位越只能在客户端（已验证 · active）
- [[computer-use-c07]] 服务端工具断供要分两层判断——端点层有无执行器 × harness 层肯不肯发声明，断供点越上游可补位层越少（可用 · active）
- [[computer-use-c08]] 判定工具执行位置的五条指纹需多条交叉——弹本地权限恰证执行器在本地；管道决定能力下限、模型性格决定实际走几级梯（已验证 · active）
- [[computer-use-c09]] UI 层天然残缺、数据层天然完整——DOM 虚拟化是页面性质而非工具缺陷（已验证 · active）
- [[computer-use-c10]] 产品化路线是"可审计智能 RPA"——模型提议、策略放行、执行器落地三权分立（待验证 · active）
- [[computer-use-c11]] 断供框架的第三层是治理层——harness 的隐藏模型调用跟 provider 走，接第三方要盘点全部模型调用而非只主模型（已验证 · active）
- [[computer-use-c12]] Computer Use 的分发链——分发态在 App bundle、运行态 reconcile 到用户目录；feature flag ≠ payload、签名/权限/进程树疑似紧耦合（推测）（已验证 · active）
- [[computer-use-c13]] DCC 域实证——Computer Use 适合做"眼睛"不适合做"手"，批量制作交给应用 API（已验证 · active）
- [[computer-use-c14]] structured output 的收益模型在物理控制域翻转——格式合法性收益不成立、物理合法性才是诉求；FAST 修正：离散可行但代价在推理侧；同一权衡三次跨尺度重现（待验证 · active）
- [[computer-use-c15]] 单变量受控对照：同一执行器只换判断模型，DOM 型网页任务判断延迟约为 LLM 的 1/8、任务耗时 −58~66%、公开价费用 −90~96%、成功率同为 4/4——但探索轮曾因三处口径不一致得出相反结论（已验证 · active）
- [[computer-use-c16]] Jev skill 是"条件默认"不是"优先选择"——DOM 可观察/目标明确/有程序化验收/动作可逆的网页任务默认 jev-browser；纯视觉、跨 App、有 stakes 动作与用户点名各有归口；桌面 Computer Use 尚无有效数据（可用 · active）
- [[computer-use-c17]] 三条执行路径没有固定的速度与 token 排名——总耗时常由模型判断与循环轮次主导，token 由观察策略而非接入方式决定；"Chrome 扩展更省"、"Computer Use 最费"都不能预设（已验证 · active）
- [[computer-use-c18]] 账号身份与 model provider 要分开配置——Chrome Browser Use 访问远程网址前有一次以 ChatGPT 身份发起的站点预检，纯 API key / custom provider 模式下会在页面加载前失败；登录 ChatGPT 账号（Free 档即可）并保留 Azure OpenAI provider 后实测恢复（已验证 · active）
- [[computer-use-c19]] 给 CLI agent 接外部 Computer Use 后端，是引入一个有系统权限的执行器——信任边界落在后端 runtime 而不是 agent 本体；元素索引是短生命周期句柄，每次界面变化后要重新取状态（可用 · active）
- [[computer-use-c20]] 桌面操作的"动作成功"不等于"效果达成"——能读回值的写入才算已验证，合成键盘输入只报未验证；Tree 管语义、截图管视觉，坐标是窗口局部坐标且要按截图缩放换算（已验证 · active）
- [[computer-use-c21]] 给 agent 操作网页后台，"桌面客户端 + 浏览器扩展"是常见分工——客户端做长驻的大脑，扩展做手和眼、复用用户已登录的会话、操作对用户可见（待验证 · active）
- [[computer-use-c22]] 从轮询到流式：同一个模型，换掉"截图、思考、动作、再截图"的循环，反应时间快 17~26 倍、OSWorld 2.1 每任务从约 11 分钟降到约 2 分钟，准确率相近——速度来自取消轮次等待，不来自模型变强（可用 · active）
- [[computer-use-c23]] 流式之后 harness 五处变、三处不变——变的是接口（请求应答变双向流）、时钟归属、harness 收缩为采集注入驱动 + 低延迟传输 + 同步安全门、观察策略消失（按时间计费）、模型不可插拔；不变的是执行器在本地要两项系统权限、动作成功不等于效果达成、上限在被操作的应用（待验证 · active）
- [[computer-use-c24]] 连续流没有停顿点，按轮检查的安全机制要重做成两级同步监控——快探针加推理复核，跑在动作发生之前；新系统召回率在多数类别持平或更高，第一级生物风险探针是唯一明显低于旧系统的一项（可用 · active）
- [[computer-use-c25]] "桌面上的流式感知加动作"在 Skydive 之前分散在三个互不往来的社区——流式视频理解做"边看边说"、GUI agent 做"看懂界面"、机器人 VLA 做"边做边想"；GUI agent 停在回合制，主因是基准是回合制的（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[codex-desktop-architecture-c03]] gpt-6-astra 条目显示 Computer Use 是最强模型档的发力方向——治理与运行时围绕最新模型配齐（可用 · active）
- [[model-harness-codesign-c15]] 流式 computer use 让模型变得不可插拔——截图式 harness 换哪家模型都能跑，流式形态要原生吃视频流、吐动作 token 的模型；在开源流式模型出现前，多模型 harness 路线跟不上（待验证 · active）
- [[turn-taking-c09]] 截图式 computer use 是半双工在 GUI 域的翻版——"截图、思考、动作、再截图"就是轮次状态机；流式之后轮次判断内化进模型，用户一动鼠标就接管则意味着客户端有一条独立于模型的仲裁逻辑，与语音 barge-in 同构（待验证 · active）

**说明本页关联的 Claim**

- [[codex-desktop-architecture]] `uses` 本页：[[codex-desktop-architecture-c03]]
- 本页 `extends` [[agent-loop-architecture]]：[[computer-use-c03]]
- 本页 `grounds` [[model-harness-codesign]]：[[model-harness-codesign-c15]]
- 本页 `uses` [[system-one-model]]：[[computer-use-c16]]
- [[turn-taking]] `contrasts` 本页：[[turn-taking-c09]]
- [[vision-language-action-model]] `contrasts` 本页：[[computer-use-c25]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 3 条：修订 2（c16 c19）、确认 1（c20）
- 2026-11-24：/extract-knowledge 厚度补抽第二批：Orca 笔记二 +1（动作成功不等于效果达成）、Accio Work +1（客户端加浏览器扩展的分工）。
- 2026-11-16：完备性补抽 [[Orca使用笔记02：Computer-Use与Codex-CLI]]，新增 1 条 Claim。
- 2026-08-30：建页。系列一~七 + Orca 使用笔记二共 8 篇（2026-08-29~30 成文）提供完整素材；browser-use 不单独建页（包含关系即本页第一条 Claim）；action-loop、semantic-first-coordinate-fallback 按"避免同批次碎片化"作页内 Claims 收入。
- 2026-09-04：注入系列七 08-30/08-31 三波修订的两条新 Claim——两层判断框架（端点层×harness 层，Codex+Azure 断供解剖 + Scout 镜像）与五条执行位置判定指纹（三模型对照实验）。"执行位置决定能力归属"从单层判断细化为两层判断。
- 2026-09-06：注入 Codex Desktop 系列02/03/04/06 两条新 Claim——治理层断供（审批链路是第二条隐藏模型调用链，断供框架从两层扩展为工具层/目录层/治理层序列，源码常量实锤 + 实测修复闭环）与分发链解剖（分发态 App bundle / 运行态用户目录、feature flag ≠ payload、签名权限进程树不可拆整体）。confirmation_policies 源码原文为"四级确认分类"Claim（系列四）提供第一方源码印证。
- 2026-09-12：按 Codex 系列事实性评审修订（09-07，commit 5768895）更正两处——分发链 Claim 的"签名/TCC/进程树不可拆整体"软化为"疑似紧耦合（推测，未直接验证）"并降置信度 0.8→0.75；治理层 Claim 补证据边界（修复为推断确认非抓包、404 归因为两证据推理）。同日注入 Blender DCC 域实证 Claim（三入口分工、Computer Use 三故障、"眼睛不做手"）。
- 2026-09-28：注入系列八两条 Claim——首次把"下一步做什么"的判断从通用 LLM 换成 typed 决策模型做单变量受控对照，并给出 Jev skill 的条件默认路由规则；系列五场景路由表因此新增"判断模型"这一维。方法层归口 [[decision-policy-executor-split]]。
- 2026-10-14：系列一 10-13 重写澄清包含关系的口径——首条 Claim 一度被误判为"撤回包含关系"而标 outdated，经用户纠正恢复 active（0.8）：重写否定的是"Chrome integration 作中间层"的三层树和"从产品设置推技术层级"，广义 Computer Use ⊃ Browser Use 仍成立；狭义原生桌面 Computer Use 与 Browser Use 并列。新增"正交维度"Claim 作补充；摘要同步改写。同日注入系列九两条 Claim：三条执行路径无固定性能/token 排名（测量纪律）与账号身份/model provider 分开（Browser Use 站点预检依赖 ChatGPT 身份，"认证三链路相互独立"修正为"用途不同、实现可能耦合"）。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 5、待定 1、长效 1
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 3 条
- 2026-11-24：/revalidate——修订 3（Codex web_search 声明改为按 provider 能力位、#3851 引错改引 #40256 / #33250；治理层补审批回退主模型、记忆提取与整合两路隐藏调用、Guardian 可单独指定 provider；Computer Use 分发链改为 unified-computer-use + cua_repl + Codex Computer Use.app）、确认 1（DCC 域眼睛不做手）。
- 2026-12-18：注入系列十四条 Claim——轮询到流式的速度来源（Meet Skydive 核对）、流式后 harness 五变三不变、两级同步安全监控（系统卡 Table 15 核对，补正网络安全第一级也略低）、三个社区与回合制基准。`streaming-perception-action-loop` 判 HOLD。

## 关联概念

- [[agent-loop-architecture]] — `extends` action loop 是 agent loop 在 GUI 操作域的实例化：同一循环范式，观察对象换成屏幕状态、动作换成 UI 事件
- [[model-harness-codesign]] — `grounds` CLI 无原生 Computer Use 的产品边界推断与服务端工具全家桶现象，为第一方绑定路线提供实证
- [[skill-runtime]] — `grounds` "Skill 可见但 runtime 缺失"是 skill 声明与执行环境分离的又一实证（与 scripts 断层同构）
- [[harness-portability-spectrum]] — `grounds` Skill 跨 CLI/App 可发现但 runtime 不可移植，是可移植性分层的第 3 处独立论证
- [[system-one-model]] — `uses` action loop 里"选下一步动作"这一判断可交给 typed 决策模型（DOM 元素编号表 → Choice），执行与验收仍在执行器

## 来源日记

- [[Orca使用笔记02：Computer-Use与Codex-CLI]] — Orca 作为 Codex CLI 的外部 Computer Use 后端：状态读取、动作选择、安全边界
- [[2026-08-29-周六]] — 系列一~六成文 + Orca 补位实测（网易云音乐）
- [[2026-08-30-周日]] — 系列七成文（web search 分界）+ 社区补位生态调研（open-computer-use / cua / UI-TARS）
- [[Codex-Desktop系列02：gpt-5.4-mini与三条暗线]] — 审批链路 404 排查与 override 修复实测、三种权限模式验证纪律
- [[Codex-Desktop系列04：Computer-Use藏身之处]] — 分发链解剖：plugin payload 路径、reconciliation 机制、三个边界证据
- [[Codex-Desktop系列06：ModelInfo字段手册]] — 审批模型常量与 override 代码路径、治理四件套字段、retirement_at Informational
- [[Blender系列02：操作入口与官方MCP安装]] — 三入口分工表、Computer Use 三故障实录
- [[Blender系列03：虎式坦克实战]] — "眼睛不做手"结论的来源实操
- [[Computer-Use与Browser-Use系列01：概念与产品形态]] — 2026-10-13 重写：产品栏目/操作能力/接入方式三维度、headless 与 Profile 独立、撤回包含关系
- [[Computer-Use与Browser-Use系列09：三条执行路径对比]] — 六维度拆分、三路径多维对比、性能与 token 测量纪律、屏幕占用三问、认证与 provider 分开的实测
- [[Computer-Use与Browser-Use系列08：Jev与Codex实践]] — API/skill/执行器三层、两种接法、两 skill 与分层互斥、口径修正与单变量实验、结果表与 6 秒分解、桌面阻塞、条件默认结论与四个实验
- [[Accio-Work：阿里跨境AI-Agent工作台解读]] — 桌面客户端 + 浏览器扩展的双端分工
- [[Computer-Use与Browser-Use系列10：从轮询到流式]] — Skydive 的流式架构、harness 五变三不变、两级同步安全、三个社区各做一块

## 修改记录

- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[computer-use]] `grounds` [[harness-portability-spectrum]]｜—｜批准关系 [[computer-use]] `grounds` [[harness-portability-spectrum]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 72b4c1a3
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[computer-use]] `grounds` [[skill-runtime]]｜—｜批准关系 [[computer-use]] `grounds` [[skill-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 72b4c1a3
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 computer-use `contrasts` vision-language-action-model｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 572613b7
