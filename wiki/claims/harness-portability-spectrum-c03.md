---
title: "可移植性有两个维度——文本可发现性 ≠ runtime 可执行性"
id: harness-portability-spectrum-c03
tags:
  - wiki
  - claim
---

### Claim: 可移植性有两个维度——文本可发现性 ≠ runtime 可执行性
- **ID**：harness-portability-spectrum-c03
- **关于**：[[harness-portability-spectrum]]
- **来源**：[[Computer-Use与Browser-Use系列06：Codex-CLI与App的分界]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列06：Codex-CLI与App的分界]]
- **复核**：2026-11-29 确认——依据：本机实查——ChatGPT.app 26.1120.50957 `Contents/Resources/cua_node/bin/node_repl` 与 `cua_node/lib/node_modules/@oai/{sky,cua,cua-repl,browser-desktop}` 只随 App 分发，`plugins/openai-bundled/plugins/` 含 computer-use 与 unified-computer-use；Homebrew 安装的 standalone codex-cli 0.154.0（`/opt/homebrew/Caskroom/codex/0.154.0/bin/`）只有 `codex` 与 `codex-code-mode-host`，无 node_repl / @oai/sky——"文本可发现 ≠ runtime 可执行"仍成立

> Codex CLI 与 App 共享插件目录，Skill 文件跨宿主 100% 可发现；但 bundled Computer Use Skill 依赖的 `node_repl + @oai/sky` runtime 只在 App 注入——**同一份 Skill 在 App 是完整能力、在 CLI 是一纸空文**。这给"离模型越近越可移植"补了精确化限定：可移植的是 skill 的**指令层**（markdown 说明书）；skill 若依赖特定执行接口（runtime tool、脚本解释器），该依赖层的可移植性立即跌至 hook 级别。与 [[skill-runtime]] 的 scripts 断层同构：规范只管包格式，不管执行环境。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4c38b3e1
