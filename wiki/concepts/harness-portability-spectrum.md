---
title: "Harness 可移植性分层"
created: "2026-08-30"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - harness
  - skill
  - portability
aliases:
  - "harness-portability-spectrum"
  - "跨 harness 可移植性"
related:
  - "[[agent-harness]]"
  - "[[harness-engineering]]"
  - "[[model-harness-codesign]]"
  - "[[skill-runtime]]"
  - "[[agent-infra-three-layers]]"
---

# Harness 可移植性分层

## 摘要

跨 harness 可移植性分层描述 agent 资产在更换宿主（Claude Code / Codex / Copilot / Foundry…）时的存活能力，规律一句话：**离模型越近越可移植**。skill（纯文本指令）与 MCP（协议标准）可移植性高；instructions/system prompt 中等（各平台注入方式不同）；subagent、hook、command、plugin 可移植性低（深度绑定特定 harness 的事件模型与实现细节）。

该分层最初作为 Claim 归口 [[harness-engineering]]（2026-08-04 HOLD），此后三处独立论证使其升格建页：① Copilot Studio 三 harness 产品证据（同一 agent 配置换 harness 跑出不同行为）；② Vibe Coding 系列14 以可移植性为主轴论证 Harness 框架的 Skill 化收敛（Superpowers 三版本目录实证）；③ Computer Use 系列六的 runtime 维度补充（Skill 跨宿主可发现≠可执行）。它是 agent 资产投资决策的基础判据：**资产应优先沉淀在可移植层**。

## Claims

### Claim: 离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低
- **ID**：harness-portability-spectrum-c01
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-08-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 离模型近的资产只依赖"模型能读文本"这一最普适能力；离模型远的资产依赖 harness 私有机制（hook 挂的是 harness 内部生命周期事件，事件模型本身就是实现细节，换 harness 事件就不存在——hook 可移植性几乎为零）。Copilot Studio 三 harness 并存提供产品级证据：同一 agent 配置换 harness 跑出不同行为，"选 harness 就是选行为语义"。

### Claim: skill 是唯一跨 harness 可移植的资产载体——Superpowers 多宿主 bootstrap 实证
- **ID**：harness-portability-spectrum-c02
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Superpowers 官方 RELEASE-NOTES https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md 含 Harness Support 章节（Hermes Agent、Grok Build CLI、Devin CLI；另有 Pi、Antigravity、Kimi Code）；仓库含 .claude/.codex/.hermes 等多宿主插件目录 https://github.com/obra/superpowers

> Superpowers 6.3.0 release notes 明确列出 Harness Support 章节（Hermes Agent、Grok Build CLI、Antigravity、Pi、Codex……），同一套 skills 通过不同 bootstrap 机制注入各家 harness；仓库同时存在 `CLAUDE.md`、`AGENTS.md`、`GEMINI.md` 三个入口文件——一份方法论、多个宿主。一旦资产押注在 skill 上，agent/command/hook 这些绑定单一宿主的机制就成了拖累跨平台发布的死重。这是 Harness 框架 Skill 化收敛的第三个（结构性）原因。Foundry 侧共振：Prompt/Hosted Agent 的 Skill support 双 Yes——skill 正在成为跨 harness 的行业通用格式。

### Claim: 可移植性有两个维度——文本可发现性 ≠ runtime 可执行性
- **ID**：harness-portability-spectrum-c03
- **来源**：[[Computer-Use与Browser-Use系列六：Codex-CLI与App的分界]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-29 确认——依据：本机实查——ChatGPT.app 26.1120.50957 `Contents/Resources/cua_node/bin/node_repl` 与 `cua_node/lib/node_modules/@oai/{sky,cua,cua-repl,browser-desktop}` 只随 App 分发，`plugins/openai-bundled/plugins/` 含 computer-use 与 unified-computer-use；Homebrew 安装的 standalone codex-cli 0.154.0（`/opt/homebrew/Caskroom/codex/0.154.0/bin/`）只有 `codex` 与 `codex-code-mode-host`，无 node_repl / @oai/sky——"文本可发现 ≠ runtime 可执行"仍成立

> Codex CLI 与 App 共享插件目录，Skill 文件跨宿主 100% 可发现；但 bundled Computer Use Skill 依赖的 `node_repl + @oai/sky` runtime 只在 App 注入——**同一份 Skill 在 App 是完整能力、在 CLI 是一纸空文**。这给"离模型越近越可移植"补了精确化限定：可移植的是 skill 的**指令层**（markdown 说明书）；skill 若依赖特定执行接口（runtime tool、脚本解释器），该依赖层的可移植性立即跌至 hook 级别。与 [[skill-runtime]] 的 scripts 断层同构：规范只管包格式，不管执行环境。

### Claim: 纯文本资产的维护成本低一个量级——收敛到 skill 后测试从"跑代码"变成"eval campaign"
- **ID**：harness-portability-spectrum-c04
- **来源**：[[Vibe-Coding系列14：Harness框架的Skill化收敛]]
- **首次出现**：2026-08-20
- **最近更新**：2026-08-30
- **置信度**：0.75
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> agent/hook/command 是代码，有兼容性矩阵与平台差异（Superpowers 一个 SessionStart hook 要在 PowerShell/cmd/bash 三种 shell 上验证引号与括号行为）。收敛到纯 skill 后：测试方式变成 eval campaign + subagent probe（每处文本删减做微测试）、发布物从多平台二进制行为变成 markdown 文本（review 即 diff）。可移植性与维护成本是同一枚硬币的两面——它们共同解释了框架竞争维度的迁移：不再比机制精巧，而是比方法论文本质量。

### Claim: "搬家工具"成为产品类目——切换成本真实存在但正在被工程化消解，可流动的只有可移植层
- **ID**：harness-portability-spectrum-c05
- **来源**：[[Agent-Harness五平台对比]]
- **首次出现**：2026-08-31
- **最近更新**：2026-09-04
- **置信度**：0.75
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：dsh-movein/Codex 导入/Goose 的市场事实本轮未查

> 2026 年市场侧实证：dsh-movein 一键迁移 Claude Code/Codex/OpenCode 配置、Codex 官方提供 Claude Code 配置一键导入、Goose 直连任何为 Claude Desktop 写的 MCP server——"搬家工具"本身成了产品类目，说明切换成本真实存在、且正在被工程化消解。但消解是分层的：**skill/MCP 资产在五家间基本可流动，hook/plugin/subagent 配置仍锁死在各自 harness**——市场行为精确复现了"离模型越近越可移植"的分层线。资产沉淀策略由此获得市场侧背书：优先投资可移植层。

### Claim: harness 与 runtime 是否绑死只看一条——harness 是不是平台自己的代码；不是的话一个 runtime 可托管多种 harness、一种 harness 可跑在多个 runtime
- **ID**：harness-portability-spectrum-c06
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> Copilot Studio 里选 harness 就是选 runtime（Standard 跑经典运行时、GitHub Copilot 跑 Agentic Runtime、Copilot Chat 由 M365 Copilot 编排器执行），因为在这类平台里"运行时"本身就是 harness 的实现，所以创建后不能互转、调用入口与计费也跟着不同。自建或自带 harness 的栈里两者解耦：kagent 的 Harness 字段可选 ADK、Claude Code、Codex 或自定义镜像（一 runtime 多 harness）；MAF 写的 agent 打成镜像既能上 Hosted Agent 也能上 kagent（一 harness 多 runtime）。Foundry 两种情况并存：Prompt Agent 绑死，Hosted Agent 只提供执行环境。本页其他 Claim 讲 harness 内资产（skill / MCP / hook）能否跨宿主，这条讲 harness 本身能否换宿主，两者叠加才是完整的锁定评估（锁定矩阵见 [[agent-infra-three-layers]]）。

### Claim: 一个控制面托管多种编码 CLI 时，模型协议差异可以压到网关一层——Claude Code 的 Messages 经网关转成 Responses 调 GPT 模型实测可用，同一修 bug 任务与原生 Codex 看不出差别
- **ID**：harness-portability-spectrum-c07
- **来源**：[[AKS-Agent-Runtime系列08：模型接入层]]、[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-10
- **最近更新**：2026-11-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> Copilot、Codex、OpenCode、Pi 原生说 OpenAI Responses；Claude Code 只说 Anthropic Messages，参考实现因此装了 Claude Code 却故意不配模型。模型网关的路由本就同时匹配 `/openai/v1/responses` 与 `/v1/messages`，agentgateway 文档写明 provider 同时支持两种格式时 Messages 请求总被转成 Responses。直接打 Messages 路径：普通对话 200（返回 id 以 `resp_` 开头，看得出背后调的是 Responses）、强制工具调用返回标准 `tool_use` 块、流式输出是完整的 Anthropic SSE 序列。多步任务（`calc.py` 两个 bug + 空列表未报错，要求修代码不改测试）：Claude Code 走转换两次 12.8 / 11.4 秒、Codex 原生两次 14.0 / 10.4 秒，四次测试全过且都只改了 `calc.py`。所以 harness 换宿主时，"模型协议对不上"不必改 harness，也不必限定模型厂商；Foundry 上 Claude 走原生 Messages 的路径因需填组织声明未测。小规模任务实测，长任务未测。

### Claim: harness 跑进无人值守的沙箱前要逐项排它自己的自保检查——Claude Code 在 root 下拒绝跳过权限确认、需显式 `IS_SANDBOX=1`；不认识的模型名按默认上下文窗口算，会影响压缩时机
- **ID**：harness-portability-spectrum-c08
- **来源**：[[AKS-Agent-Runtime系列08：模型接入层]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-14
- **置信度**：0.8
- **状态**：active

> 按参考实现 Claude 适配器的参数（`--print --bare --safe-mode --output-format stream-json --dangerously-skip-permissions`）跑，它根本没发请求就退出——沙箱进程是 root，参考实现的适配器没设 `IS_SANDBOX=1`，就算模型配好了在这个镜像里也跑不起来。加上后 2 轮调 Bash、输出 Kata guest kernel 版本、5.9 秒。stderr 里 `unrecognized_model`：Claude Code 不认识 `gpt-5.6-luna`，上下文窗口与计价都用默认值，输出里的 cost 无参考意义，默认窗口若小于实际会提前压缩历史。这类"harness 在个人电脑上合理的自保逻辑"是部署 harness 时要单独适配的一层，属于 runtime 侧的可执行性而非文本可移植性。实测。

## 冲突与演进

- 2026-08-30：升格建页（用户裁决）。2026-08-04 HOLD 于 harness-engineering 页内 Claim；复核阈值"第 2 篇独立引用"被系列14（08-20）与 Computer Use 系列六（08-29）两次命中后解除。harness-engineering 页保留原始 Claim（Copilot Studio 证据），本页作分层判据的归口页并补 runtime 维度精确化。
- 2026-09-04：注入首批续证——五平台横评的"搬家工具成产品类目"市场侧实证（建页后第 4 处独立来源）。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、待定 2、长效 2
- 2026-11-14：AKS Agent Runtime 系列 03/08 注入两条——一个控制面经网关协议转换托管 Messages 与 Responses 两类 harness 的实测，以及无人值守沙箱下 harness 自保检查的适配。
- 2026-11-29：/loop-revalidate（Loop⑥）——确认 1（文本可发现 ≠ runtime 可执行，本机 App 与 standalone CLI 实查）；"搬家工具成为产品类目"拟降级（官方导入已能迁 hooks / plugins / subagents），进 LOOP_STATE 待审

## 关联概念

- [[agent-harness]] — `extends` harness 资产换宿主能否存活
- [[harness-engineering]] — `part-of` 可移植性分层是 harness 资产投资决策的一个判据维度，原始 Claim 归口该页
- [[skill-runtime]] — `uses` scripts 断层与 runtime 依赖问题界定了 skill 可移植性的下界
- [[model-harness-codesign]] — `constrains` 第一方绑定路线的服务端工具全家桶（runtime 私有接口）天然压低跨 harness 可移植性
- [[agent-infra-three-layers]] — `contrasts` 前者讲 harness 内部资产能否跨宿主迁移，本页讲 harness 被定在哪一层、能否换 runtime

## 来源日记

- [[2026-08-20-周四]] — 系列14 成文（SDLC framework Skill 化收敛调查）
- [[2026-08-29-周六]] — Computer Use 系列六成文（Skill 可见但 runtime 缺失实测）
- [[Agent基础设施系列04：Framework层与三层串联]] — harness 是否平台代码决定与 runtime 是否绑死（2026-11-02）
- [[AKS-Agent-Runtime系列08：模型接入层]] — Messages → Responses 网关转换、Claude Code 与 Codex 对照、IS_SANDBOX（2026-11-13）
