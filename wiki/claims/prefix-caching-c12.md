---
title: "缓存不跨模型共享是模型路由的硬约束——切换模型要算历史读取的总账，任务级绑定与最小保持时间由此而来"
id: prefix-caching-c12
tags:
  - wiki
  - claim
---

### Claim: 缓存不跨模型共享是模型路由的硬约束——切换模型要算历史读取的总账，任务级绑定与最小保持时间由此而来
- **ID**：prefix-caching-c12
- **关于**：[[prefix-caching]]、[[model-routing]]
- **关于关系**：[[prefix-caching]] `constrains` [[model-routing]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-09-27｜支持｜[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)｜待确认原文是否写明缓存不跨模型
  - 推断｜2026-09-27｜支持｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]｜切换成本算例
  - 本人实测｜2026-09-28｜旁证｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]｜n=2（同回合第二次请求读取 15,995 与约 17,400），只说明同模型可复用
  - 官方文档｜2026-12-28｜限定｜[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)｜model 变化会改变权重与缓存行为；缓存状态在单机上、路由按模型；缓存读取价多数 0.1×、部分模型 0.05×
- **复核**：2026-12-28 修订——依据：[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)

> Codex 系列07 路由网关的缓存账：切换后新模型冷启动，历史上下文全按普通价重读。算例——留在 A：10 万 token 历史按缓存价（多数模型为普通价 10%，部分模型 5%）等价 1 万；切到 B：无缓存，普通价为 A 的 20%，等价 2 万——B 单价便宜五倍这一次读取仍贵一倍，后续用量大或输出便宜时账才可能反过来。工程后果：以 thread 为绑定范围，最小保持 300 秒、冷却 120 秒、切换要过成本门槛；网关不总结或重写执行模型的输入、工具定义与 prompt_cache_key，保持同模型前缀可复用。实测：同回合第二次请求读取 15,995 与约 17,400 个缓存 token。纪律沿用 Prompt Cache 系列：缓存以 usage 为证不以配置推断，缺失字段不等于 miss 也不等于 hit；流式转发需 SSE 观察器读 usage。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、本人实测/旁证｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 11ba5a11
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-09-28→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Prompt caching | Ope…；新增证据 官方文档/限定；引文改写｜状态 stale→active｜修订：OpenAI 现行文档的措辞是"换模型会有不同权重与缓存行为"（并按模型路由、不跨组织），没有逐字写"缓存不跨模型"，但 KV 状态由权重决定，结论成立；算例里的"缓存价=普通价 10%"现在仅对多数模型成立，部分模型是 5%，需写成"多数模型 0.1×"。｜校验 15ccc8fd
