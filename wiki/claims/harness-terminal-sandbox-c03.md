---
title: "叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时终端沙箱可关可留，关的前提是 VM 边界与出站策略到位"
id: harness-terminal-sandbox-c03
tags:
  - wiki
  - claim
---

### Claim: 叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时终端沙箱可关可留，关的前提是 VM 边界与出站策略到位
- **ID**：harness-terminal-sandbox-c03
- **关于**：[[harness-terminal-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列15：几种沙箱的区分]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
  - 官方文档｜2026-12-28｜支持｜[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)｜未配出站策略时出站不受限，出站策略是可选项
  - 官方文档｜2026-12-28｜反对｜[Choose a sandbox environment | Claude Code Docs](https://code.claude.com/docs/en/sandbox-environments)｜失效：反对的是修订前的旧标题，标题已改为新结论，改记为下一条支持；原说明：官方写明可以分层，在容器或 VM 内再开沙箱化 Bash 工具，叠加按命令的 OS 级限制
  - 官方文档｜2026-12-28｜限定｜[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)｜Docker 容器内可开终端沙箱（会放宽容器隔离），WSL 与 Apple 容器内不支持
  - 官方文档｜2026-12-28｜支持｜[Choose a sandbox environment | Claude Code Docs](https://code.claude.com/docs/en/sandbox-environments)｜支持修订后的新标题：官方写明可以分层，在容器或 VM 内再开沙箱化 Bash 工具，叠加按命令的 OS 级限制
- **复核**：2026-12-28 修订——依据：[Control egress | ACA Sandboxes](https://sandboxes.azure.com/docs/sandboxes/sandbox/egress)、[Choose a sandbox environment | Claude Code Docs](https://code.claude.com/docs/en/sandbox-environments)、[Sandbox Copilot agent sessions | VS Code](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)

> **原论断**：叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整个住进自己的云沙箱时再开是沙箱套沙箱，应关掉，由 VM 边界和出站策略来管
>
> **修订说明（2026-12-28 修订）**：原来说"沙箱套沙箱应关掉"，官方文档并没有把分层视为错误，反而列为可叠加的纵深防御，所以改成"可关可留，关的前提是外层边界与出站策略"。
>
> 以下为原记录：
>
> 本机跑时，被送去云沙箱的只是部分命令，agent 其余动作只能靠终端沙箱与权限管——系列 12 里必须额外禁止 agent 在本机跑 python，正因为 skill 只教它用沙箱、不阻止它本地执行。住进 ACA 后可以关掉终端沙箱，前提是出站策略真的配了（ACA 默认出站不限制）；不关也可以——Claude Code 与 VS Code 的官方文档都允许在容器或 VM 内再开终端沙箱，叠加按命令的限制，代价是配置更复杂（无特权容器要额外设置）。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 19bbf8af
- 2026-12-28 16:19｜/revalidate｜论断 叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整…→叠加规则看 agent 住在哪——agent 在本机跑就要开着；agent 整…；最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[Control egress | ACA…；新增证据 官方文档/支持、官方文档/反对、官方文档/限定；引文改写｜状态 stale→conflicting｜修订：ACA 默认出站不限制已核；但"整个住进沙箱时再开终端沙箱应关掉"被官方文档削弱——Claude Code 官方明确说可以分层（在容器或 VM 内再跑沙箱化 Bash 工具，叠加按命令的 OS 级限制，只是无特权容器要配 `enableWeakerNestedSandbox`），VS Code 官方也支持在 Docker 容器内开沙箱（不支持 WSL/Apple 容器）；因此"关掉"是可选取舍而非规则，真正的前提是外层 VM 边界加出站策略到位。｜校验 db33bbe0
- 2026-12-28 16:29｜/revalidate｜新增证据 官方文档/支持；证据说明改动 官方文档 2026-12-28（标失效）｜等级 待验证→可用；置信度 0.5→0.75；状态 conflicting→active｜修正：反对证据针对的是修订前的旧标题，标失效并改记为支持新标题｜校验 50fd7c43
