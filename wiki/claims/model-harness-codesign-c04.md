---
title: "ChatGPT Work 发布印证第一方 harness 泛化路线——Codex 从开发者工具变成通用工作 harness"
id: model-harness-codesign-c04
tags:
  - wiki
  - claim
---

### Claim: ChatGPT Work 发布印证第一方 harness 泛化路线——Codex 从开发者工具变成通用工作 harness
- **ID**：model-harness-codesign-c04
- **关于**：[[model-harness-codesign]]、[[agent-harness]]
- **关于关系**：[[model-harness-codesign]] `extends` [[agent-harness]]
- **来源**：[[2026-07-10-周五]]
- **首次出现**：2026-07-10
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-24｜支持｜[ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
  - 第三方文章｜2026-11-24｜支持｜[Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app)
  - 官方文档｜2026-11-24｜支持｜[ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog)
  - 推断｜2026-07-10｜支持｜[[2026-07-10-周五]]
- **复核**：2026-11-24 修订——依据：[ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)、[Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app)、[ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog)

> OpenAI 自 2026-07-09 起把 Codex 桌面 app 并入新的 ChatGPT 桌面 app：左上角菜单分 ChatGPT 与 Codex，ChatGPT 下再用开关切 **Chat**（快速对话）与 **Work**（面向多步任务和成品交付的 agent，能用连接的应用、文档、表格、演示与定时或事件触发任务，对标 Claude Cowork）；**Codex** 是独立视图，保留开发者 agent 体验，历史与 ChatGPT 分开。旧 ChatGPT 桌面 app 改名 ChatGPT Classic，继续收到模型更新，但部分新 agent 功能只在新 app 里。Work 也在网页和手机上运行（云端执行），用量结构与 Codex 相同；GPT-6.1 Sol / Terra、GPT-6 Sol / Luna 这几款模型只在 Work 与 Codex 里提供，普通 Chat 用不到。产品含义：agent 入口和 chat 入口被拆开，Codex harness 从"开发者工具"泛化为"通用工作 harness"，模型与 harness 深度绑定作为第一方产品推出——这是"每家 lab 都想通了同一件事"（OpenAI/Anthropic/Google 均推第一方 harness）的产品级证据。（2026-11-24 修订：原记录写的是 Work / Codex 两个模式、Work 由 GPT-5.6 驱动、Classic 用 GPT-5.5；现行是 Chat / Work / Codex 三种体验，GPT-5.5 已于 2026-10-14 从 ChatGPT、Work 与 Codex 退役。）

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、第三方文章/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 87ae1eb0
