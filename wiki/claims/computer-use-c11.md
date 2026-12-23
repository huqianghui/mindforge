---
title: "断供框架的第三层是治理层——harness 的隐藏模型调用跟 provider 走，接第三方要盘点全部模型调用而非只主模型"
id: computer-use-c11
tags:
  - wiki
  - claim
---

### Claim: 断供框架的第三层是治理层——harness 的隐藏模型调用跟 provider 走，接第三方要盘点全部模型调用而非只主模型
- **ID**：computer-use-c11
- **关于**：[[computer-use]]、[[agent-harness]]
- **来源**：[[Codex-Desktop系列02：gpt-5.4-mini与三条暗线]]、[[Codex-Desktop系列06：ModelInfo字段手册]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-05｜支持｜[[Codex-Desktop系列02：gpt-5.4-mini与三条暗线]]｜步骤：二进制逆向 + 源码常量核对，配置意图后 404 消失（非抓包实测）
  - 官方文档｜2026-11-24｜支持｜[`model-provider/src/provider.rs`](https://github.com/openai/codex/blob/main/codex-rs/model-provider/src/provider.rs)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[`ext/guardian-reviewer/src/model.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/guardian-reviewer/src/model.rs)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[`core/src/guardian/reviewer_config.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/guardian/reviewer_config.rs)｜官方仓库
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列06：ModelInfo字段手册]]
- **复核**：2026-11-24 修订——依据：openai/codex 当前源码 [`model-provider/src/provider.rs`](https://github.com/openai/codex/blob/main/codex-rs/model-provider/src/provider.rs)（`codex-auto-review` / `gpt-5.6-luna` 两个常量仍在；新增记忆提取默认 `gpt-6-luna`、记忆整合默认 `gpt-6.1-terra`）、[`ext/guardian-reviewer/src/model.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/guardian-reviewer/src/model.rs)（`select_review_model`：有 override 用 override，目录里找不到审批模型就回退到主模型）、[`core/src/guardian/reviewer_config.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/guardian/reviewer_config.rs)（2026-11-19 起 Guardian 可由宿主单独选择推理 provider）

> 在"端点层 × harness 层"两层判断框架之上，Codex Desktop 接 Azure 实测补出断供的层级序列：**工具层**（web_search 声明不发）→ **目录层**（catalog schema 版本锁定；退休元数据是 OpenAI 第一方生命周期、与第三方 deployment 现实脱节——`retirement_at` 源码注释为 Informational，CLI 不执行退休，自动迁移是 UI 层行为）→ **治理层**（本条核心）：审批（Approve for me）是**第二条隐藏的模型调用链**，同样打到你配置的 provider。默认审批模型名以常量写死在源码（`model-provider/src/provider.rs`）：ChatGPT 登录态取 `codex-auto-review`（Codex 内部合成名，任何第三方端点必然无同名 deployment → 404）、API key 认证态取 `gpt-5.6-luna`；修复是条目级 `auto_review_model_override` 指向真实存在的 deployment（存在即整体替换默认值，见 `ext/guardian-reviewer/src/model.rs` 的 `select_review_model`）。治理层断供最阴险处在错误归因困难：主模型正常、404 出现在审批环节、报错不说明发起方。且治理层实为**四件套**（审批模型 / guardian_v2 安全分类器 / confirmation_policies 确认政策 / collaboration_modes），全部是模型条目字段——每个环节都可能发起模型调用或依赖模型名，都是潜在断点（confirmation_policies 源码原文同时印证了系列四的四级确认分类）。配套验证纪律：三种权限模式对应三种运行态，只有 Approve for me（`approvals_reviewer: auto_review`）才真正走审批模型——Full access 下写文件成功不能作为审批链路修复的证据。（2026-11-24 修订：当前源码在 provider 模型目录里找不到审批模型时会回退到主模型，所以 404 只出现在"目录里列了 `codex-auto-review`、端点上却没有同名部署"的组合，比如沿用内置模型目录接第三方端点；隐藏调用也不止审批一路，记忆提取与记忆整合各有一个默认模型名（`gpt-6-luna`、`gpt-6.1-terra`），同样跟着 provider 走；2026-11-19 起 Guardian 还可以单独指定推理 provider。盘点全部模型调用这条结论因此更重要。）

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持、官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→已验证；置信度 0.85（二进制逆向 + 源码常量实锤 + 修复推断确认——"配置意图 + 404 消失"而非抓包实测；404 归因于 codex-auto-review 系"源码选择逻辑 + luna 已部署仍需 override"两条证据推出，错误信息本身不回传模型名）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1d22171d
