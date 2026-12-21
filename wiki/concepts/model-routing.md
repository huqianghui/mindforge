---
title: "模型路由（Model Routing）"
created: "2026-06-29"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - model-routing
  - token-optimization
  - cost-optimization
  - mcp
  - coding-agent
aliases:
  - "模型路由"
  - "Model Routing"
  - "任务分级路由"
  - "CodexSaver"
related:
  - "[[llm-serving]]"
  - "[[caveman-token-compression]]"
  - "[[claude-code-agent-subagent]]"
  - "[[mcp-vs-cli]]"
  - "[[rtk-token-compression]]"
  - "[[three-layer-token-optimization]]"
  - "[[system-one-model]]"
  - "[[cost-per-task]]"
---

# 模型路由（Model Routing）

## 摘要

模型路由是 Token 成本优化里和压缩**正交**的第三条轴：压缩（RTK/Caveman）减少 token *数量*，路由降低 token 的 *单价*（$/token）——同样的 token 量花更少的钱。其核心逻辑是「昂贵模型负责判断（reasoning），廉价模型负责执行（volume），永远不混淆两者」：把架构设计/安全审查/复杂推理等高风险任务留给旗舰模型，把写测试/生成文档/代码搜索/样板填充等低风险执行类任务委派给廉价模型（DeepSeek/haiku/本地 Ollama）。CodexSaver（`fendouai/CodexSaver`）是这一范式的代表实现——一个把 OpenAI Codex 变成成本感知任务路由器的 **MCP Server**，因此平台无关（任何支持 MCP 的 Agent 都能接入）。因为路由不动 token 内容，它与压缩可叠加：压缩把总量降 ~78%、再对剩余 60% 流量路由降价，最终成本可到原始的约 12%。本质区别于 Claude Code 的 `model` 参数（Agent 级分级）——MCP 路由是 **task 级细粒度** + 完全自定义规则 + 可接任意第三方/本地模型。

## Claims

### Claim: 压缩与路由是两条正交的 Token 优化轴
- **ID**：model-routing-c01
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-06 确认——依据：[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) README 现把 "Say less"（压缩输出）、"Read less"（压缩工具输出）与 "Auto"（按请求选模型与 effort）列为可分别开关的独立功能——同一产品里两条轴分开实现、可叠加，正交性成立；78% / 12% 仍是来源文章的模拟估算，未核实

> Caveman（压缩 LLM 输出）和 RTK（压缩工具输出）是**压缩策略**——让同一个模型处理更少的 token；CodexSaver 是**路由策略**——让不同价格的模型各做擅长的事。优化对象不同：压缩降 token *数量*，路由降 token *单价*（$/token）。两者正交可叠加：压缩把总量降 ~78%、再对剩余流量路由降价，三层联合最终成本约为原始的 12%（「原本支撑一周的预算现在能用两个月」）。

### Claim: 昂贵模型判断、廉价模型执行——按风险分级而非按能力高低
- **ID**：model-routing-c02
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：官方 [fendouai/CodexSaver](https://github.com/fendouai/CodexSaver) README："Use the expensive model for judgment"，Codex 负责 reasoning、ambiguity、protected domains、approval，worker 处理 low-risk throughput；路由状态仍为 `preview` / `delegated_execution` / `codex_takeover`；v3.4 起风险判断细化到任务内的动作级（action-level risk policy、partial handoff），方向不变。16x 价差与 56% 是价格相关的估算，本轮未核

> 核心逻辑：「昂贵模型负责判断（reasoning），廉价模型负责执行（volume），永远不混淆两者」。留给旗舰模型：架构设计、安全审查、受保护域、最终审批、复杂多步推理；委派给廉价 worker：写单元测试、生成文档/注释、代码搜索与解释、样板填充、格式化。三种路由状态：`codex_takeover`（留宿主）/ `delegated_execution`（委派廉价模型）/ `preview`（仅展示决策）。DeepSeek vs OpenAI 旗舰输入 token 价差达 16x，假设 60% 是低风险执行类任务，单路由即省 ~56%。

### Claim: 模型路由的价值是 Pattern 而非具体 repo——MCP 让它平台无关
- **ID**：model-routing-c03
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-06-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 model routing、MCP、Pattern：wiki/concepts/model-routing.md）；任意 MCP 客户端可接入属于协议层性质

> CodexSaver 本质是一个 **MCP Server**，通过标准 MCP 协议暴露 `delegate_task` 工具——MCP 是开放协议，任何支持 MCP 的 Coding Agent（Claude Code/Copilot/Cursor）都能接入或自写精简版（核心逻辑约 100 行：接任务 → 规则判风险 → 低风险调廉价 API / 高风险返回 takeover）。价值不在某个 repo 实现，而在「通过 MCP 把任务分级委派给不同成本模型」这个 Pattern。区别于各平台原生分级：Claude Code 的 `model` 参数选 haiku/sonnet/opus 是 **Agent 级**分级，MCP 路由是 **task 级**细粒度 + 完全自定义规则 + 可接第三方/本地模型。

### Claim: 路由不损失信息但引入执行质量与延迟风险
- **ID**：model-routing-c04
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-06-29
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 model-routing、压缩与路由对比：wiki/concepts/model-routing.md）；延迟数字属原文实测，未复核

> 相对压缩的独特优势：不像 Caveman/RTK 通过压缩减少信息量，路由**保持完整上下文**、可审计（每次路由决策有可见 `interaction` 记录，解决"哪个模型处理哪个任务"的信任问题）、对用户透明（全局 MCP 注册零修改工作流）。代价是新风险维度：廉价模型执行质量可能不足（靠旗舰 model 最终 review 缓解）、额外延迟（~6s/任务，仅批量任务路由）、数据安全（代码发第三方，可用本地 Ollama 替代）、路由误判（保守策略+人工 review）。不适用：月 token < 千万级（工程复杂度超收益）、长链一致性推理（不宜中途切模型）、高合规（除非本地模型）。

### Claim: 路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是"是否值得打破绑定"
- **ID**：model-routing-c05
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]、[[Notes/tool/codex/jev-router/README|jev-router README]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 本页 CodexSaver 范式是 agent 主动把子任务派给廉价模型；Codex 系列07 走另一条路：provider 层透明路由（目录别名 auto-jev + 本机回环网关），Codex 本身不知道后面换了谁。核心修正是粒度：按每次 input 换模型看似最省，但缓存不跨模型共享——算例：留在 A 读 10 万 token 历史按缓存价 10% 等价 1 万 token，切到 B 无缓存按普通价（A 的 20%）等价 2 万，B 单价便宜五倍这一次仍贵一倍。所以以 thread 为绑定范围、turn_id 防同回合重判，只有新任务/要求重评/能力缺口才重判；升级看能力缺口与关键验证反复失败，降级等任务结束且价格与预测齐全（价格字段为 null 时禁止纯成本降档、不报告节省）；最小保持 300 秒、冷却 120 秒。effort 与模型进同一个 Choice（28 个合法组合），`X-Jev-Effort-Policy: auto|fixed` 显式策略头区分用户手选与客户端默认。已实测：同回合第二次请求读取 15,995 与约 17,400 个缓存 token；已实现未启用：分层兜底与联合 effort（离线 62 项测试）。

### Claim: 路由判断层三选一：规则匹配做筛子、轻量 LLM 可推理可解释、typed 决策模型给校准过的分布——三者可叠不是二选一
- **ID**：model-routing-c06
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.7
- **状态**：active

> 规则（关键词/正则/长度）零延迟零费用完全可解释，但读不懂上下文、候选写死、无把握程度、漏写即误判且不知道；轻量 LLM 路由器可读上下文可给理由可思维链、数据不出租户，但输出要解析校验可能越界、自报置信数未被训练成与正确率对应（RLHF）、自回归秒级、同家族排自家可能有偏；typed 决策模型（[[system-one-model]]）封闭分布构造上不越界、confidence 是训练目标、单次前向 0.2~0.5 秒、输入 $0.042/M 输出免费，但不给理由、不做复杂推理、近期文字发往第三方需评估数据边界。落法：硬约束（用户手选、部署存在、effort 支持、不透明历史不迁移）留给规则，规则筛完 Jev 在合法候选里选；仅在 Jev uncertain 且任务判 demanding 时才值得 LLM 读更长上下文二次判断（当前未实现）。方法层展开见 [[decision-policy-executor-split]]。

### Claim: 模型和推理强度要放进同一个联合选择——换 effort 能保留前缀缓存、比换模型便宜；分两次问会拼出不合法的组合；用户意图靠显式策略头传递，不能从 effort 值猜；价格未知时禁止按成本降档
- **ID**：model-routing-c07
- **来源**：[[effort-design]]、[[Notes/tool/codex/jev-router/README|jev-router README]]
- **首次出现**：2026-09-27
- **最近更新**：2026-11-16
- **置信度**：0.65
- **状态**：active
- **证据类型**：实测经验

> 同一模型换 effort 不丢前缀缓存，是比换模型更便宜的调节手段，所以 effort 应进入路由决策；但先选模型、再选档位是两个互不知情的问题，可能拼出模型不支持的档位。做法是把候选做成"模型|effort"的合法交集（启用模型的 efforts 与自动档位求交，七个模型 × 四档共 28 个组合，另留一个"不确定"），让判断模型比较完整组合；任务类别、风险、能力缺口仍单独问，再由确定性规则组合：置信达标且满足约束就接受，不确定但明确简单低风险回退到小模型 low，一般任务回退中档，复杂高风险强制大模型 high。请求里的 `reasoning.effort: low` 没有来源标记，分不清是用户手选还是客户端默认，所以意图用显式头（auto / fixed）按请求传递、出站前剥离，不带头就按网关默认的 fixed；`max` / `ultra` 不进自动池，手动指定仍透传。价格字段默认为空：合同费率推不出来，按错误价格做"更便宜"的切换等于把不确定的账当事实，所以价格或用量预测缺失时直接拒绝纯成本降档；缓存读取以上游 usage 为准，缺失记缺失而不记 0。状态：源码实现、离线验证，未在共享服务启用。

### Claim: 产品侧把路由做成"选 effort 不选模型"——Copilot Fusion 按任务在 Single / Cascade / Critique 三种工作方式里选，代价是同一提示两次可能走不同模型组合
- **ID**：model-routing-c08
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-04
- **置信度**：0.6
- **状态**：active

> 用户选 Standard / High / Max 三档 effort；Fusion 内部按任务选：单模型直接做（Single）、便宜模型先出稿质量检查不过再升级强模型（Cascade）、一个模型出稿另一个挑错原模型修改（Critique）。管理员可见候选模型池、可单独把某模型排除出 Fusion 而不影响用户手选、可用 managed settings 设默认档。厂商自测：Fusion Max 在 Coding Agent Index 上距 Claude Code + Opus 5.5 Max 两分以内、token 约一半、耗时少约 40%（无独立复现）。与"任务级绑定"一条呼应：路由对用户隐藏后，调试与复现成本上升。

## 冲突与演进

- 2026-05-11：作为 Token 优化系列第三篇，确立路由是区别于压缩（Caveman/RTK）的正交优化轴。
- 2026-09-28：注入 Codex Desktop 系列07 两条 Claim——路由粒度从 task 级子任务分派细化为"任务级绑定 + 缓存总账"（provider 层透明路由是 CodexSaver 之外的第二条实现路径），判断层从"规则"扩展为规则/轻量 LLM/typed 决策模型三选一可叠。页面自 06-29 起首次更新。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 2、长效 2
- 2026-12-06：/loop-revalidate（Loop⑥）——确认 2（CodexSaver 官方 README 风险分级与三种路由状态；Caveman 把压缩与选模型做成独立开关，正交性成立；78%/12%、16x/56% 仍是估算）

## 关联概念

- [[llm-serving]] — `uses` 路由粒度受推理服务的缓存约束
- [[rtk-token-compression]] — `contrasts` RTK 压缩工具输出（减 token 数量），模型路由降 token 单价，两条正交轴可叠加
- [[caveman-token-compression]] — `contrasts` Caveman 压缩 LLM 输出（减 token 数量），模型路由不动内容只换便宜模型执行
- [[three-layer-token-optimization]] — `extends` 三层压缩（compact/RTK/Caveman）之外的第四正交轴；叠加路由后成本可从 ~78% 压缩进一步降到约 12%
- [[mcp-vs-cli]] — `uses` CodexSaver 以 MCP Server 形态实现路由，因此平台无关，是 MCP 集成路线的典型应用
- [[claude-code-agent-subagent]] — `contrasts` Claude Code 的 `model` 参数是 Agent 级分级，MCP 模型路由是 task 级细粒度控制
- [[system-one-model]] — `uses` 路由的判断层可以交给不生成文本的 typed 决策模型：封闭候选 + confidence 阈值 + 分层兜底
- [[cost-per-task]] — `constrains` 路由只优化任务完成花费的第一项（模型调用），对右栏任务几乎无效；切换要算缓存总账而非比单价

## 来源日记

- [[Notes/tool/codex/jev-router/README|jev-router README]] — 本机网关的实现取舍：任务级粒度、判断与执行分离、价格为空禁止降档、安装与回滚
- [[effort-design]] — 模型与 effort 联合路由的设计
- [[CodexSaver：基于MCP的模型路由]] — 三范式正交、判断/执行分级、MCP 平台无关、成本分析、风险边界、跨平台适配
- [[Caveman与RTK对比]] — 压缩双工具的对比，路由作为正交第三范式的定位背景
- [[Codex-Desktop系列07：用Jev做模型与推理强度路由]] — provider 层透明路由、任务级绑定、缓存总账算例、与规则匹配六维/轻量 LLM 八维对比、三类事实边界
- [[GitHub-Copilot系列01：产品全景与竞争格局]] — Copilot Fusion：effort 三档与 Single / Cascade / Critique（2026-11-03）
