---
title: "Codex Desktop 是三元组合的 runtime distribution——三版本号互相独立，排查一律问包内二进制"
id: codex-desktop-architecture-c01
tags:
  - wiki
  - claim
---

### Claim: Codex Desktop 是三元组合的 runtime distribution——三版本号互相独立，排查一律问包内二进制
- **ID**：codex-desktop-architecture-c01
- **关于**：[[codex-desktop-architecture]]
- **来源**：[[Codex-Desktop系列03：bundled的真正含义]]、[[Codex-Desktop系列04：Computer-Use藏身之处]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-05｜支持｜[[Codex-Desktop系列03：bundled的真正含义]]｜步骤：本机拆 Codex Desktop 安装包，codesign 验证三个组件的签名与版本
  - 第三方文章｜2026-11-07｜支持｜[github.com/openai/codex/issues/38934](https://github.com/openai/codex/issues/38934)
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列04：Computer-Use藏身之处]]
- **复核**：2026-11-07 确认——依据：openai/codex#38934：Codex App bundle 版本 26.810.52044 与内嵌 codex-cli 0.148.0-alpha.9 并存，印证 App 版本与内置 CLI 版本互相独立：https://github.com/openai/codex/issues/38934

> `Codex Desktop = ChatGPT 壳 + bundled CLI + bundled plugins`。三个部分版本互相独立：App version（26.901.x）、bundled CLI（`/Applications/ChatGPT.app/Contents/Resources/codex --version`，如 0.153.1）、terminal CLI（Homebrew/npm 另装，如 0.153.4）——**排查任何 Desktop 行为一律以包内二进制版本为准**，App 自身版本号对定位 schema/行为无用。bundled CLI 与 standalone CLI 是**同源不同发行版**：同一个 openai/codex 开源项目、两条发行通道、与 App 配套测试的不同 build；能力差异出在 build 之外的 App 环境层（签名/Apple Events/进程树）。血缘证据：`codesign -dv` 显示 ChatGPT.app 的 bundle identifier 仍是 **`com.openai.codex`**——新 ChatGPT.app 是 Codex Desktop 演化出的统一壳（Chat + Work + Codex），不是 Classic 加了个 Codex。三元中**只有 CLI 一元开源**（且只是一个特定 build），壳与能力 payload 均为 proprietary。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、第三方文章/支持、推断/支持｜等级 （无）→已验证；置信度 0.9（本机实测 + codesign 验证 + 官方 issue 佐证）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a3979245
