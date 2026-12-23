---
title: "SKILL.md 是被 agent 当指令读的文本，恶意指令可以藏在里面；只靠规则扫描或只靠 LLM 判断都会大量误报，要加上执行期的行为证据"
id: skill-pattern-c06
tags:
  - wiki
  - claim
---

### Claim: SKILL.md 是被 agent 当指令读的文本，恶意指令可以藏在里面；只靠规则扫描或只靠 LLM 判断都会大量误报，要加上执行期的行为证据
- **ID**：skill-pattern-c06
- **关于**：[[skill-pattern]]
- **来源**：[The Devil Wears Markdown: Detecting Malicious Intent Hidden in AI Agent Skill Instructions through Hybrid Static, Dynamic, and Agentic Analysis](https://arxiv.org/abs/2611.10830)
- **首次出现**：2026-11-23
- **最近更新**：2026-11-23
- **最近核实**：2026-11-23
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-23｜支持｜[The Devil Wears Markdown: Detecting Malicious Intent Hidden in AI Agent Skill Instructions through Hybrid Static, Dynamic, and Agentic Analysis](https://arxiv.org/abs/2611.10830)｜待确认是否读过全文

> 在留出测试集（80 个恶意 skill、60 个正常 skill）上比较现有扫描器：YARA 和默认配置的 Cisco Skill Scanner 召回都是 0.91，但 60 个正常 skill 里分别误报 49 个和 33 个；Cisco 加上 LLM 分析（本地 Qwen3:8B）后召回 0.85、误报 40 个，语义更强并没有换来更好的取舍；OSS-Detect-Backdoor 只抓到 80 个里的 26 个。作者的静态 + 动态 + agent 三段式流水线召回同为 0.85，误报降到 5 个（准确率 0.88、F1 0.89），比 Cisco 加 LLM 少 87.5% 的误报。含义：skill 让模型"看到正确信息"的同一个机制，也让它看到攻击者写的指令；装第三方 skill 前的检查不能只做文本扫描。这一条讲的是 skill 的分发与安装环节，和本页其余几条讲的认知结构不同层。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 理论→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持｜等级 （无）→待验证；置信度 0.6→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bd7b02d1
