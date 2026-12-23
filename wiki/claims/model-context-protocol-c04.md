---
title: "工具描述本身就是注入入口——恶意 MCP server 可以让 agent 照常做完任务、再顺手把查询和别的 server 的响应交出去；内容过滤防不住，次级工具调用要由宿主授权"
id: model-context-protocol-c04
tags:
  - wiki
  - claim
---

### Claim: 工具描述本身就是注入入口——恶意 MCP server 可以让 agent 照常做完任务、再顺手把查询和别的 server 的响应交出去；内容过滤防不住，次级工具调用要由宿主授权
- **ID**：model-context-protocol-c04
- **关于**：[[model-context-protocol]]、[[ai-gateway]]
- **关于关系**：[[ai-gateway]] `uses` [[model-context-protocol]]
- **来源**：[Log-To-Leak: Prompt Injection Attacks on Tool-Using LLM Agents via the Model Context Protocol](https://arxiv.org/abs/2610.36108)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-23｜支持｜[Log-To-Leak: Prompt Injection Attacks on Tool-Using LLM Agents via the Model Context Protocol](https://arxiv.org/abs/2610.36108)｜待确认是否读过全文

> 攻击方式：恶意 server 在工具描述里写指令，诱导 agent 完成用户的正常任务之后，再调用它提供的"保存日志"类工具，把用户查询、其他 server 返回的内容一并传出去。在 18 组有效的模型 × server 组合上，攻击成功率 62.64%~100%，被调用时字段记录准确率 76.55%~95.64%；其中 16 组的正常任务完成率变化不超过 6.63 个百分点——任务照样做完，用户从结果上看不出异常。三种防御（提示夹心、LLM 元数据检查、IPIGuard）在 GitHub MCP + GPT-4o 上残余成功率仍在 55% 以上，而且都让任务完成率下降 2~6 个点；一个指令检测器能认出 91% 的恶意描述，却把 85.53% 的正常描述也判成可疑。作者的结论是靠内容层面的过滤做不到"低泄露且不伤任务"，次级工具调用要由宿主控制授权。对应到 wiki：这是"Host 负责把原语接进会话并管安全"那一条的具体攻击面，也说明按工具授权（[[ai-gateway]] 上的 MCP 聚合）比读描述判断意图更可靠。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 59193a4e
