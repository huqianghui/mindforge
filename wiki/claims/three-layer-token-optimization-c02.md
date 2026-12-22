---
title: "Bash 命令密集的会话里 RTK 的绝对节省量大于 Caveman"
id: three-layer-token-optimization-c02
tags:
  - wiki
  - claim
---

### Claim: Bash 命令密集的会话里 RTK 的绝对节省量大于 Caveman
- **ID**：three-layer-token-optimization-c02
- **关于**：[[three-layer-token-optimization]]、[[caveman-token-compression]]、[[rtk-token-compression]]
- **来源**：[[Caveman系列02：与RTK对比]]
- **首次出现**：2026-04-30
- **最近更新**：2026-11-07
- **置信度**：0.4
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 降级——依据：依据：JetBrains 配对基准 rtk 实测 +7.6%（https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings ）；caveman.so 对比页引用 RTK README：Claude Code 内置 Read、Grep、Glob 绕过 Bash hook https://caveman.so/compare/rtk

> **现行结论（2026-11-07 降级）**：“命令输出占 ~90%、RTK 压缩 80%”只在 Bash 命令密集的会话成立，内置读取工具不经过它。
>
> 以下为原记录：
> 命令输出在总 token 中占比最大（~90%），RTK 对此压缩 ~80%。Caveman 仅压缩 LLM 回复和记忆文件，绝对量较小。但在不涉及命令执行的纯对话场景中，RTK 无效而 Caveman 是唯一手段。
