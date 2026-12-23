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

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
（本页暂无以它为主页面的 Claim）
<!-- CLAIMS:END -->

<!-- Claim 写成 wiki/claims/ 下的单独文件（模板 _template_claim.md），「关于」第一个填本页；写完运行 python3 wiki/scripts/claims.py assign -->

## 关联概念

- [[concept]] — `relation-type` {{关系描述}}

<!-- 决策节点里能写的 relation-type：uses / produces / contrasts / extends / addresses，以及"本决策 part-of 某概念"。
     "某概念是此决策的理论基础 / 约束"要写在那个概念节点里（它 grounds / constrains 本决策），不写在这里；check 会报错。见 _relations.md「约束与校验」 -->

## 关联方法

- [[method]] — `relation-type` {{关系描述}}

## 来源

- [[source-article-or-diary]] — {{提及上下文摘要}}
