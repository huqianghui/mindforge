---
title: "harness 跑进无人值守的沙箱前要逐项排它自己的自保检查——Claude Code 在 root 下拒绝跳过权限确认、需显式 `IS_SANDBOX=1`；不认识的模型名按默认上下文窗口算，会影响压缩时机"
id: harness-portability-spectrum-c08
tags:
  - wiki
  - claim
---

### Claim: harness 跑进无人值守的沙箱前要逐项排它自己的自保检查——Claude Code 在 root 下拒绝跳过权限确认、需显式 `IS_SANDBOX=1`；不认识的模型名按默认上下文窗口算，会影响压缩时机
- **ID**：harness-portability-spectrum-c08
- **关于**：[[harness-portability-spectrum]]、[[agent-harness]]
- **关于关系**：[[harness-portability-spectrum]] `extends` [[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列08：模型接入层]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-14
- **最近核实**：2026-11-13
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列08：模型接入层]]｜步骤：编码 CLI 跑进无人值守沙箱前逐项排查其自保检查

> 按参考实现 Claude 适配器的参数（`--print --bare --safe-mode --output-format stream-json --dangerously-skip-permissions`）跑，它根本没发请求就退出——沙箱进程是 root，参考实现的适配器没设 `IS_SANDBOX=1`，就算模型配好了在这个镜像里也跑不起来。加上后 2 轮调 Bash、输出 Kata guest kernel 版本、5.9 秒。stderr 里 `unrecognized_model`：Claude Code 不认识 `gpt-5.6-luna`，上下文窗口与计价都用默认值，输出里的 cost 无参考意义，默认窗口若小于实际会提前压缩历史。这类"harness 在个人电脑上合理的自保逻辑"是部署 harness 时要单独适配的一层，属于 runtime 侧的可执行性而非文本可移植性。实测。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d0bed665
