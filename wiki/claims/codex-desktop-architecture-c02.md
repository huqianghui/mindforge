---
title: "第三方 provider 接入是\"逐层可撬性\"问题——目录层可替换、工具层不可补、治理层必须显式覆盖，评估要按层给答案"
id: codex-desktop-architecture-c02
tags:
  - wiki
  - claim
---

### Claim: 第三方 provider 接入是"逐层可撬性"问题——目录层可替换、工具层不可补、治理层必须显式覆盖，评估要按层给答案
- **ID**：codex-desktop-architecture-c02
- **关于**：[[codex-desktop-architecture]]
- **来源**：[[Codex-Desktop系列01：接入Azure-OpenAI-GPT-6]]、[[Codex-Desktop系列02：gpt-5.4-mini与三条暗线]]
- **首次出现**：2026-09-05
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-05｜支持｜[[Codex-Desktop系列01：接入Azure-OpenAI-GPT-6]]｜步骤：Azure GPT-6 / mini 全链路接入实测验收
  - 第三方文章｜2026-11-07｜支持｜[github.com/openai/codex/issues/38934](https://github.com/openai/codex/issues/38934)
  - 推断｜2026-09-05｜支持｜[[Codex-Desktop系列02：gpt-5.4-mini与三条暗线]]
- **复核**：2026-11-07 确认——依据：目录层部分：#38934 证实 model_catalog_json 的 schema 随客户端版本变化、main 分支文件不通用，与『rust-vX.Y.Z tag 是唯一可靠坐标』一致；第三方指南（heyuan110）亦以 model_catalog_json 接入第三方模型：https://github.com/openai/codex/issues/38934 。web_search 拒发声明与 auto_review_model_override 两点本轮未再核实

> Codex harness 对第三方 provider 的态度是**分层的"默认绑定 + 可撬"**，每层答案不同：① **模型目录层可替换**——`model_catalog_json` 整体替换（非 merge），schema 跟 bundled CLI 版本走（`rust-vX.Y.Z` tag 是唯一可靠坐标，手写和 main 分支都走不通），且官方 catalog 里第三方场景要的模型定义往往齐全、只是 `visibility: "hide"`（翻 visibility 即可，不必造轮子）；② **服务端工具层不可补**——harness 检测到自定义 provider 后拒发 web_search 声明；③ **治理层必须显式覆盖**——审批等隐藏模型调用跟 provider 走，需 `auto_review_model_override` 指向真实 deployment。配套操作纪律：模型菜单读全局配置（`cwd: null`），项目级 catalog 控制不了它；退休元数据（`upgrade`/`retirement_at`）是 OpenAI 第一方生命周期信息、与自己 Azure deployment 无关，清 `null`；分层排错顺序 schema 层 → provider 层 → API 兼容层，一次只动一层。结论：评估"某 harness 能不能接自家模型端点"应该**按层给出答案**，而不是一个总体是否。（断供侧的三层框架——工具层/目录层/治理层——归口 [[computer-use]]，本条是同一链路的接入操作面。）

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、第三方文章/支持、推断/支持｜等级 （无）→已验证；置信度 0.9（Azure GPT-6/mini 全链路实测验收）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5b3ede9b
