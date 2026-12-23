---
title: "Auto-Clarity 安全阀在高风险场景自动恢复详细输出"
id: caveman-token-compression-c03
tags:
  - wiki
  - claim
---

### Claim: Auto-Clarity 安全阀在高风险场景自动恢复详细输出
- **ID**：caveman-token-compression-c03
- **关于**：[[caveman-token-compression]]
- **来源**：[[Caveman系列01：深度解析]]
- **首次出现**：2026-04-30
- **最近更新**：2026-12-06
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-06｜支持｜[caveman/skills/caveman/SKILL.md](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md)｜官方仓库
  - 官方文档｜2026-12-06｜支持｜[README](https://github.com/JuliusBrussee/caveman)｜官方仓库
  - 推断｜2026-04-30｜支持｜[[Caveman系列01：深度解析]]
- **复核**：2026-12-06 确认——依据：官方 [caveman/skills/caveman/SKILL.md](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md)「Plain prose, then resume」列出安全警告、不可逆操作（先用完整句确认）、碎片会打乱的步骤顺序、用户困惑或重复提问等七种情形，仍是规则文本由模型自行判断、无确定性触发器；[README](https://github.com/JuliusBrussee/caveman) "Knows when to stop" 同口径

> 安全警告、不可逆操作确认、多步骤序列、用户疑惑时自动退出简化模式。但退出判断仍依赖 LLM 自身，不存在确定性触发器。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2e914392
