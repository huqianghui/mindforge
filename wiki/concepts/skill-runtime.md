---
title: "Skill Runtime"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - skill
  - runtime
  - agent
aliases:
  - "Skill Runtime"
  - "Skill 运行时"
related:
  - "[[agent-runtime]]"
  - "[[context-explosion]]"
  - "[[context-projection]]"
  - "[[cybernetics-agent-design]]"
---

# Skill Runtime

## 摘要

Skill Runtime 是解决 Context 爆炸问题的范式方案：从 document-centric（全量拼接）迁移到 capability-centric（按需投影）。核心流程是"query → intent parse → skill match → context projection → execution"。Context 是声明式的（YAML schema 定义 I/O/依赖），而非全量拼接的文档。

## Claims

### Claim: 行业缺失的方案是 Skill Runtime 模式
- **ID**：skill-runtime-c01
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> query 触发 intent parse -> skill match -> context projection -> execution。

### Claim: Skill Runtime 的 context 是声明式的
- **ID**：skill-runtime-c02
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.6
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> YAML schema 定义输入/输出/依赖，而非全量拼接的文档——从 document-centric 到 capability-centric 的范式迁移。

### Claim: 评估 Agent system 能否 scale 的 5 个自检问题
- **ID**：skill-runtime-c03
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 谁决定用哪个 skill、context 是否全量拼接、skill 有无明确 I/O、context 是否 externalizable、execution 是否 independent。

### Claim: SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化
- **ID**：skill-runtime-c04
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：MCP 官方 SEP-2640 https://modelcontextprotocol.io/seps/2640-skills-extension ；https://rohitghumare.com/blog/mcp-skills-extension（2026-09-13 合入 Final）；Bloomberg 称已成官方 MCP extension

> **现行结论（2026-11-07 修订）**：SEP-2640 已于 2026-09 定稿(Final)成为官方扩展 io.modelcontextprotocol/skills；以 skill:// URI 的 Resource 暴露，新增 skills/list、skills/get 方法（可选 resources/directory/read）；"Resource 而非 tool"的核心成立，把"提案"改为"已定稿扩展"
>
> 以下为原记录：
> MCP 规范提案 SEP-2640 把 skill 以 **MCP Resource（而非 callable tool）**暴露：skill 是"读进上下文的文本"，不是"被调用的函数"。加载走 progressive disclosure 三步：① Advertise——server 只广播 skill 的 name + description（轻量元数据）；② Load——模型判断相关后才读取 SKILL.md 全文；③ Read resources——skill 内引用的深层文件按需再读。这正是本页 2026-04 提出的"query → skill match → context projection"流程的协议化落地——按需投影从范式设想变成 MCP 标准草案。关键约束：三步的 client 逻辑必须由 harness 实现，harness 不实现（如 Foundry Prompt Agent 的托管 harness）skill 就无注入点。

### Claim: Agent Skills 规范只定义包格式不定义执行环境——scripts 层是 skill 可移植性的隐藏断层
- **ID**：skill-runtime-c05
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Agent Skills 官方规范 https://agentskills.io/specification ：仅定义 SKILL.md 包格式与 frontmatter；compatibility 字段仅为 ≤500 字符的环境需求说明，无执行机制

> Agent Skills 规范（agentskills.io）只定义 SKILL.md + bundled assets 的**包格式**，不定义执行环境——SKILL.md 里写 `Prerequisites: Python 3.x` 只是给模型看的散文，无机制保证 runtime 真有 Python。**skill 声明依赖，harness + runtime 决定依赖是否被满足**。由此产生可移植性断层：指令层（markdown）跨 harness 100% 可移植（Claude Code / Copilot / Codex 都认），scripts 层把 skill 悄悄绑回特定 runtime。各 runtime 实测差异（2026-08 查证）：Claude Code 本地=宿主机有啥用啥、可自装依赖；Claude API code execution 容器=预装固定包清单 + 默认无出站网络、`pip install` 不可用；GitHub Copilot coding agent（Actions 形态）=唯一给环境控制权的，走 `copilot-setup-steps.yml` 预装；Copilot Studio（Microsoft Copilot harness（原 GitHub Copilot harness））=内置 Python 引擎（与 code interpreter 同源）但无用户安装机制、Node.js 无官方承诺。社区 skill 市场上带脚本的 skill 都隐含未声明的 runtime 假设——装前要审的不只是安全性还有环境兼容性；规范缺一个类似 package.json `engines` 的运行时声明字段。

### Claim: 托管 runtime 下 skill 脚本的四条实操策略——最小公分母、降级路径、重依赖走 MCP、探针实测
- **ID**：skill-runtime-c06
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-08-10
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 面向跨 harness 可移植的 skill 脚本设计：① **最小公分母**——Python 标准库 only、不依赖 Node 专属脚本，重依赖以纯 Python 源码 vendor 进 skill 的 scripts/ 目录（无网也能用）；② **运行时探测 + 文字降级**——SKILL.md 写明"优先跑脚本，环境无 Python 则按以下手动步骤"，脚本失效时模型降级为纯推理执行，印证"离模型越近越可移植"；③ **重依赖改走 MCP**——需要 playwright/特定 SDK/Node 生态时不塞 skill scripts，做成 MCP server 跑在自控环境，把依赖问题从管不了的托管 sandbox 转移到管得了的自有服务器；④ **env-probe 探针 skill**——脚本打印 sys.version、pkgutil.iter_modules() 包清单、socket 出站测试、subprocess 试 node --version，上线前在目标 harness 跑一次拿真实能力清单，比等平台文档快且可重复验证。

### Claim: 纯 skill 意味着约束力从 L1 降到 L2/L3——硬门禁场景仍需 hook 兜底
- **ID**：skill-runtime-c07
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-08-30
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Skill 化收敛的风险面：skill 是提示词说服（L2/L3），代码机制是强制执行（L1）。对确实需要硬门禁的场景（合规审计、不可逆操作），仍需宿主 hook 或外部流程兜底，不能全押说服。与记忆提权协议的三级约束强度（L1 Hook / L2 CLAUDE.md / L3 Memory）是同一个道理：**约束力要匹配需求强度，行为规则的载体决定它的强制力上限**。Superpowers 6.3.0 保留的唯一 SessionStart hook 承担全部"代码性"，正是最小可行 L1 注入点的实例。

## 冲突与演进

- 2026-08-04：SEP-2640 提供协议层证据——skill=MCP Resource + progressive disclosure 三步，本页"按需投影"范式获得标准化路径，页面由 stale 注入新活跃证据。
- 2026-08-30：注入系列14 约束力分级 Claim（skill=L2/L3 说服、hook=L1 强制，载体决定强制力上限）。
- 2026-08-10：从 Copilot Studio 三 harness 讨论补充 scripts 层可移植性断层——规范只管包格式不管执行环境，与 SEP-2640 的约束同构（指令层依赖 harness 实现注入点，脚本层依赖 runtime 提供解释器）；沉淀托管 runtime 下的四条实操策略。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、长效 5

## 关联概念

- [[agent-runtime]] — `contrasts` 同名不同物：skill 脚本的执行环境
- [[context-explosion]] — `addresses` Skill Runtime 是 Context 爆炸的解法方向
- [[context-projection]] — `implements` Skill Runtime 的 Selection Layer 实现上下文投影
- [[cybernetics-agent-design]] — `contrasts` 控制论框架中 Skill Runtime 对应缺位的 L5 状态观测层

## 来源日记

- [[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]] — Skill Runtime 范式提出
- [[Foundry-Toolbox与Skills解析]] — SEP-2640、skill=MCP Resource、progressive disclosure 三步（2026-07-30）
- [[2026-08-10-周一]] — skill scripts 可移植性断层、各托管 runtime 环境差异实测、四条实操策略（2026-08-10）
