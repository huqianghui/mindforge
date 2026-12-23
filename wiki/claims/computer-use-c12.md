---
title: "Computer Use 的分发链——分发态在 App bundle、运行态 reconcile 到用户目录；feature flag ≠ payload、签名/权限/进程树疑似紧耦合（推测）"
id: computer-use-c12
tags:
  - wiki
  - claim
---

### Claim: Computer Use 的分发链——分发态在 App bundle、运行态 reconcile 到用户目录；feature flag ≠ payload、签名/权限/进程树疑似紧耦合（推测）
- **ID**：computer-use-c12
- **关于**：[[computer-use]]
- **来源**：[[Codex-Desktop系列04：Computer-Use藏身之处]]、[[Codex-Desktop系列03：bundled的真正含义]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-05｜支持｜[[Codex-Desktop系列04：Computer-Use藏身之处]]｜步骤：本机核对 App bundle 内的分发态与运行态路径；第 ③ 点为推测
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列03：bundled的真正含义]]
- **复核**：2026-11-24 修订——依据：本机 ChatGPT.app 26.1117.41037 实查（`Resources/plugins/openai-bundled/plugins/` 下 `computer-use` 只剩 skills 与 assets、没有 `.mcp.json`；新增 `unified-computer-use` 插件，其 `cua_repl` MCP server 是 bundle 内置的 `cua_node/bin/node_repl`，`CUA_REPL_ENABLED_SURFACES` 为 browser,computer；原生 helper 是 `cua_node/lib/node_modules/@oai/sky/Codex Computer Use.app`，bundle id `com.openai.sky.CUAService`，运行态在 `~/.codex/computer-use/` 与 `~/.codex/plugins/cache/openai-bundled/unified-computer-use/`）

> 系列六"runtime 不对等"的物理答案：Computer Use 不在 CLI 二进制里，而在 App bundle 携带的 plugin payload 里——`Resources/plugins/openai-bundled/plugins/computer-use/`（plugin.json + .mcp.json + skills + SkyComputerUseClient.app），`.mcp.json` 把 MCP server 的 command 指向 bundle 内的 native helper；Codex 启动时经 bundled plugin marketplace reconciliation 把 payload 安装到 `~/.codex/plugins/cache/`——"Computer Use 在哪"有两个答案：**分发态在 App bundle，运行态在用户目录**。边界证据分两档：① payload 随 CPU 架构走——Intel x64 构建根本不带这套文件，而 `codex features list` 仍显示 `computer_use stable true`（**feature flag ≠ payload**）；② bundled CLI 手动补挂 plugin 后也能获得能力——载体是 plugin payload 而非 App 本身；③（**推测，未直接验证**）SkyComputerUseClient 从 Codex.app 进程树之外启动可能因 code signature / launch context 失败——三个引用 issue 均未直接描述该故障模式、本机也无对照测试，推测与 macOS TCC 的 responsible-process 归因链有关：App Bundle + native helper + 签名 + TCC 权限 + 进程树**可能是紧密耦合的，但不是"不可拆整体"的定论**；这个方向若成立，可解释 standalone 与 bundled CLI 版本号相同能力也不同（"同源不同发行版"在能力层的表现）。另注：整条配置层调用链（CLI → plugin → MCP → SkyComputerUseClient → macOS Accessibility）目前的证据全是文件位置与 `.mcp.json` 指向，尚无一次真实触发的运行时观测（进程树、日志时间线）坐实每一跳。（2026-11-24 修订：上面的路径与文件名是 2026-09 的形态。当前版本里 Computer Use 不再由 `computer-use` 插件自带 `.mcp.json` 和 SkyComputerUseClient.app：入口换成 `unified-computer-use` 插件，MCP server `cua_repl` 就是 bundle 内置的 node_repl，模型写 JS 调 `cua` API，浏览器与桌面应用走同一个入口；原生 helper 改名为 Codex Computer Use.app，放在 bundle 的 `cua_node/@oai/sky` 下、安装到 `~/.codex/computer-use/`；`computer-use` 插件只剩 skills。"分发态在 App bundle、运行态在用户目录"不变。）这是第一方绑定在**分发层**的形态：能力扩展做成 bundle 内 payload，随第一方 App 分发而不随开源 CLI 分发。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.75（①② 本机路径验证 + 公开 issue 佐证；③ 为推测未直接验证——2026-09-12 按系列04 事实性修订软化）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4dcbe087
