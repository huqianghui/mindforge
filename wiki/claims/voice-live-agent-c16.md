---
title: "两类数字人头像=两条合成路线——video 素材回放 + viseme 神经渲染嘴部，photo 单图 + VASA-1 逐帧生成整头；session 构造必须按头像类型分支"
id: voice-live-agent-c16
tags:
  - wiki
  - claim
---

### Claim: 两类数字人头像=两条合成路线——video 素材回放 + viseme 神经渲染嘴部，photo 单图 + VASA-1 逐帧生成整头；session 构造必须按头像类型分支
- **ID**：voice-live-agent-c16
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列05：两类数字人头像]]
- **首次出现**：2026-09-23
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-23｜支持｜[[Voice-Live系列05：两类数字人头像]]
  - 官方文档｜2026-12-28｜支持｜[Text to speech avatar overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar)｜Photo Avatar 基础模型：VASA-1 Generates a head-only avatar；VASA-2 (preview) Generates an upper-body avatar；photo 分辨率 512×512；VASA-2 只支持实时合成
  - 官方文档｜2026-12-28｜支持｜[Custom text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-custom-text-to-speech-avatar)｜原句：The custom photo avatar VASA-2 is in preview and available only in West US 2, Central India, Southeast Asia, and Sweden Central；标准 photo 头像里 VASA-1 角色已不标 preview
- **复核**：2026-12-28 修订——依据：[Text to speech avatar overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar)、[Custom text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-custom-text-to-speech-avatar)

> `type: photo-avatar` 是后端路由开关、`model: vasa-1` 是版本化声明；`style` 本义是"另一段实拍素材"故 photo 头像无 style、连续参数 `scene` 取代之；session 构造器与 agent metadata 必须按头像类型分支——`avatar_verification_failed` 校验失败案例实证。素材边界与 RAI 身份闸门：photo 用真人照片需 consent 视频+人脸比对核验 / AI 生成虚拟人免 consent / 卡通非人类比例明确不支持（VASA-1 潜空间在真实人脸上训练）；自定义 video 头像只能真人 ≥10min 实拍。成本结构：自定义 video 是重资产（要训练、要单独托管），自定义 photo 是一次创建、无托管费，换形象边际成本接近零（2026-12-28 复核删去具体价格：未按当前价格核实）。推荐逻辑按呈现窗口分：头像框/小窗→photo（脸更生动且 512×512 短板不暴露）；半身/大屏/品牌服装/竖屏立牌→video；photo 头像现在有两个基础模型——VASA-1 只出头部，VASA-2 出上半身、仍是预览、只支持实时合成、只在 West US 2 / Central India / Southeast Asia / Sweden Central（2026-12-28 复核；原写"photo 仍 public preview"）。传输层两类完全相同（同一 ICE/SDP/WebRTC/H.264）。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4fe81a79
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Text to speech avata…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：photo 头像现有 VASA-1（头部）与 VASA-2（预览、上半身、仅实时、四个区域）；"photo 仍 public preview"改为 VASA-2 仍预览；删去未核实的价格｜校验 98d9fbd2
