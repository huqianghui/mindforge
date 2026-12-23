---
title: "数字人走 Speech 的 avatar 配额而非 Voice Live 那张表，受两条独立限制——同时活跃 5（容量语言，关闭即释放）+ 每滚动 60 秒新建 3（限流语言，关闭不退还、窗口锚定创建时刻）；配额体系里没有可申请的 avatar 对象，Azure 侧观测不到被拒"
id: voice-live-agent-c22
tags:
  - wiki
  - claim
---

### Claim: 数字人走 Speech 的 avatar 配额而非 Voice Live 那张表，受两条独立限制——同时活跃 5（容量语言，关闭即释放）+ 每滚动 60 秒新建 3（限流语言，关闭不退还、窗口锚定创建时刻）；配额体系里没有可申请的 avatar 对象，Azure 侧观测不到被拒
- **ID**：voice-live-agent-c22
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列13：数字人配额与限流]]、[Quotas and limits for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)（官方配额页 avatar 一节）
- **首次出现**：2026-10-03
- **最近更新**：2026-10-04
- **最近核实**：2026-10-03
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-03｜支持｜[[Voice-Live系列13：数字人配额与限流]]｜步骤：实验 A/B/C + 作用域对照 + 纯语音压测；并发作用域与 5 分钟空闲断开未验
  - 官方文档｜2026-10-03｜支持｜[Quotas and limits for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)

> 官方配额页明说 Voice Live 中的 avatar 遵循 *Real-time text-to-speech avatar* 一节（S0：新建 2 次/分钟、说话 30 分钟、空闲 5 分钟），所以同一资源上两套配额、数字人走更严那套，系列02 记的「30 新连接/分钟」是纯语音的。实测把它展开成**两条独立限制**：① 并发上限 5——第 6 个返回 `avatar_service_resource_exhausted`（"maximum processing capacity"，容量陈述），关掉 1 个立刻腾位；② 创建速率每滚动 60 秒 3 次（文档写 2）——第 4 个返回 `rate_limit_exceeded`（`invalid_request_error`，纯限流词汇），`Retry after` 的值是最老一次创建滚出 60 秒窗口的剩余时间（50 + 23 = 73 ≈ 12 + 60），三个全关后立刻再建仍被拒，**关闭不退还**。两条叠加得出操作规则：**5 并发能到但不能一下子到**，同一秒发起 5 个只有 3 个进得去，到 5 并发要分两批约 2 分钟，批量进场必须错开或排队。速率限制**按资源计已实测**（A 耗尽后同机同 IP 同凭据同订阅下 B 仍有完整额度），横向加资源有效；并发作用域未验。纯语音完全不碰这条限制，直连后端压到约 120 次/分钟、60 并发零失败未触顶——关掉数字人并发能力差 12 倍以上。**框架**：avatar 不是服务而是 Speech 的附属能力，因此 Foundry Quota 页无此行、Request quota 按钮无用、账户 usage API 为空、`Microsoft.Quota` 返回 BadRequest、区域 usages 287 项无一是 avatar，拒绝以带内 `error` 事件从 WS 回来而非 HTTP 4xx，Azure Monitor `ClientErrors` 为 0——**唯一观测点是自己的应用**。要提并发只能开支持票请求提高「并发数字人渲染会话数（当前 5）」这个服务端限制，规划时按固定约束对待。Foundry Quota 页上 `OpenAI.Standard.tts-hd` 的 3 RPM 是 Azure OpenAI 的 TTS 部署容量分配，与 avatar 的 3 次/60 秒毫无关系，也是「`voice.type` 别切 `openai`」的具体理由。实现层三类常见错：本地账本窗口与 Azure 不一致（一次观测推不出窗口长度）、账本只在内存跨不过刷新且配额是资源级、把限流当永久失败而不解析 `Retry after` 重试。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.8（实验 A/B/C + 作用域对照 + 纯语音压测，官方文档确认归属；并发作用域与 5 分钟空闲断开未验）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 89991e65
