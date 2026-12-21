---
title: "低延迟关键在于组件重叠执行"
id: voice-live-agent-c02
tags:
  - wiki
  - claim
---

### Claim: 低延迟关键在于组件重叠执行
- **ID**：voice-live-agent-c02
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：组件重叠 streaming pipelining；755ms 为来源文章引用数字

> 不是让单个组件更快，而是 streaming + pipelining。sentence buffer 是 LLM token 输出到 TTS 句子输入的关键管线节点。Salesforce 级联管线实现 ~755ms first-audio latency。
