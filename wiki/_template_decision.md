---
title: "{{decision_name}}"
created: "{{date}}"
updated: "{{date}}"
tags:
  - wiki
  - decision
  - "{{topic_tag}}"
decision_status: "{{active | superseded | revisiting}}"
related_concepts:
  - "[[related-concept]]"
related_methods:
  - "[[related-method]]"
---

# {{decision_name}}

## 背景

{{什么问题/场景触发了这个决策？为什么需要做选择？}}

## 选项分析

### 选项 A: {{option_name}}

- **优势**：{{pros}}
- **劣势**：{{cons}}
- **适用条件**：{{when this is best}}

### 选项 B: {{option_name}}

- **优势**：{{pros}}
- **劣势**：{{cons}}
- **适用条件**：{{when this is best}}

<!-- 可添加更多选项 -->

## 决策结论

- **选择**：{{选了什么}}
- **理由**：{{为什么选这个——核心权衡是什么}}
- **放弃理由**：{{为什么不选其他方案}}
- **前提假设**：{{这个决策依赖哪些假设，假设失效时需要重新评估}}

## 影响范围

- **受影响的概念**：{{哪些概念页的 Claims 基于此决策}}
- **受影响的方法**：{{哪些方法页的步骤基于此决策}}

## 验证状态

- **验证方式**：{{如何验证这个决策是否正确}}
- **当前状态**：{{未验证 / 部分验证 / 已验证 / 已推翻}}
- **验证证据**：{{支持或反对的实践经验}}

## Claims

### Claim: {{claim_statement}}

- **来源**：[[source]]
- **首次出现**：{{YYYY-MM-DD}}
- **最近更新**：{{YYYY-MM-DD}}
- **置信度**：{{0.0-1.0}}
- **状态**：{{active / conflicting / outdated / stale}}

> {{supporting evidence}}

<!-- 重复上述 Claim 块添加更多论断；不手写 ID 行，写完运行 python3 wiki/scripts/claim-ids.py assign 自动插入 -->

## 关联概念

- [[concept]] — `relation-type` {{关系描述}}

<!-- relation-type: implements / grounds / extends / constrains / contrasts / part-of / uses / produces -->

## 关联方法

- [[method]] — `relation-type` {{关系描述}}

## 来源

- [[source-article-or-diary]] — {{提及上下文摘要}}
