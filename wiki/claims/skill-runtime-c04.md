---
title: "SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化"
id: skill-runtime-c04
tags:
  - wiki
  - claim
---

### Claim: SEP-2640 把 skill 标准化为 MCP Resource——progressive disclosure 三步正是 context projection 的协议化
- **ID**：skill-runtime-c04
- **关于**：[[skill-runtime]]、[[context-projection]]、[[model-context-protocol]]
- **关于关系**：[[skill-runtime]] `implements` [[context-projection]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 规范｜2026-11-07｜支持｜[modelcontextprotocol.io/seps/2640-skills-extension](https://modelcontextprotocol.io/seps/2640-skills-extension)
  - 第三方文章｜2026-11-07｜支持｜[rohitghumare.com/blog/mcp-skills-extension（2026-09](https://rohitghumare.com/blog/mcp-skills-extension（2026-09-13)
  - 推断｜2026-07-30｜支持｜[[Foundry-Toolbox与Skills解析]]
- **复核**：2026-11-07 修订——依据：MCP 官方 SEP-2640 https://modelcontextprotocol.io/seps/2640-skills-extension ；https://rohitghumare.com/blog/mcp-skills-extension（2026-09-13 合入 Final）；Bloomberg 称已成官方 MCP extension

> **修订说明（2026-11-07 修订）**：SEP-2640 已于 2026-09 定稿(Final)成为官方扩展 io.modelcontextprotocol/skills；以 skill:// URI 的 Resource 暴露，新增 skills/list、skills/get 方法（可选 resources/directory/read）；"Resource 而非 tool"的核心成立，把"提案"改为"已定稿扩展"
>
> 以下为原记录：
> MCP 规范提案 SEP-2640 把 skill 以 **MCP Resource（而非 callable tool）**暴露：skill 是"读进上下文的文本"，不是"被调用的函数"。加载走 progressive disclosure 三步：① Advertise——server 只广播 skill 的 name + description（轻量元数据）；② Load——模型判断相关后才读取 SKILL.md 全文；③ Read resources——skill 内引用的深层文件按需再读。这正是本页 2026-04 提出的"query → skill match → context projection"流程的协议化落地——按需投影从范式设想变成 MCP 标准草案。关键约束：三步的 client 逻辑必须由 harness 实现，harness 不实现（如 Foundry Prompt Agent 的托管 harness）skill 就无注入点。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 规范/支持、第三方文章/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e7b099d6
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 19811c1f
