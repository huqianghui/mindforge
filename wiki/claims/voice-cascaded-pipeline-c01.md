---
title: "低延迟关键在于组件重叠执行"
id: voice-cascaded-pipeline-c01
tags:
  - wiki
  - claim
---

### Claim: 低延迟关键在于组件重叠执行
- **ID**：voice-cascaded-pipeline-c01
- **关于**：[[voice-cascaded-pipeline]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 streaming（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 不是让单个组件更快，而是 streaming + pipelining。sentence buffer 是 LLM token 输出到 TTS 句子输入的关键管线节点。
