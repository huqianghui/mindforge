---
title: "Video Generation Model"
created: "2026-11-29"
updated: "2026-12-18"
tags:
  - wiki
  - concept
  - media-generation
  - video-generation
  - microsoft-foundry
aliases:
  - "视频生成模型"
  - "视频模型"
  - "text-to-video"
  - "Media Generation"
related:
  - "[[diffusion-model]]"
  - "[[programmatic-video]]"
  - "[[video-model-test-plan]]"
  - "[[world-model]]"
  - "[[llm-as-a-judge]]"
---

# Video Generation Model（视频生成模型）

## 摘要

视频生成模型从文字、图片、参考视频或音频直接生成一段视频。头部模型的能力正在趋同，旗舰模型把文字、图片、视频、声音融进同一个上下文，生成与编辑合一，更贴近人的创作方式，复杂度随之转移到素材组织与 API 参数上。

用在工程里，要分清四个角色：模型研发方、后训练方、推理服务方、接入平台。以 Microsoft Foundry 为例，Sora 2 退役后视频生成换成 fal 提供的五个模型（Kling v3 Pro、LTX 2.5 Fast / Pro、MiniMax H3 Max / Turbo），fal 一段在 Microsoft 设施之外运行。它和用代码合成视频（[[programmatic-video]]）、用 3D 软件渲染是三条不同的视频生产路线。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[video-generation-model-c01]] 研发方、后训练方、推理服务方、接入平台是四个不同角色——Foundry 上的视频模型由 fal 推理，fal 一段在 Microsoft 设施之外，Microsoft 的产品条款与 DPA 不覆盖它（可用 · active）
- [[video-generation-model-c02]] 部署时有三种不同约束——部署类型、模型级区域白名单、附属资源区域；调用是提交、轮询、取结果、下载四步的异步任务，Playground 与 API 不一定一致（已验证 · active）
- [[video-generation-model-c03]] 同平台五个模型的参数与价格并不按"快 / 精"线性排列——LTX Fast 的分辨率与时长上限比 Pro 大但 20 秒与 4K 不能同时取，同为 1080p 的 10 秒视频从 0.8 到 1.7 美元（可用 · active）
- [[video-generation-model-c04]] 用真人照片做图生视频时，保住长相的能力差别很大——H3 与 Kling 能保住，两个 LTX 只保住衣着；auto 比例会把方图裁成 16:9 丢掉五官（已验证 · active）
- [[video-generation-model-c05]] 做短片时人声是主体、要先定来源再谈参数；逐镜生成再剪辑，比一次生成分镜可控（待验证 · active）
- [[video-generation-model-c06]] 结构和动作在视频模型里只能当大致方向——参考视频迁移动作会走样，长镜头会越过 Prompt 写的终点；能不能进生产不看样片多漂亮，看它在自己的场景里漂不漂（已验证 · active）
- [[video-generation-model-c07]] 关键帧纠错只修得了能在一帧里画清楚的问题——人物外观漂移、道具在不在画面、收尾停在什么姿势；在时间上展开的东西（高踢的幅度与时机、先遮后露、说话时的嘴）由视频模型自己决定，关键帧只定住两头（已验证 · active）
- [[video-generation-model-c08]] 给了尾帧，终点就会被执行，过程不会——7 组 D 的末帧与目标图的 RGB 平均绝对差 1.87~5.60，没拿到目标图的 A、R 为 17.93~48.66；同一批 D 的中段动作照样提前、偏晚或缩水（已验证 · active）
- [[video-generation-model-c09]] 拆开测时，修订文字主要抬高运动、编辑过的图主要抬高时间一致性与画质，两者都改均值最高但不是两份加分相加——8 个场景 6 个交互为负，两个 LTX 舞蹈是修订文字依赖编辑图才起作用（已验证 · active）
- [[video-generation-model-c10]] 人物外观跟着编辑过的图走，不跟着文字走——H3 Max Turbo 三次重拍里，用编辑图的两种做法时间一致性三次都是满分，未编辑帧的两种在 2~3；指令里写"保持原来的脸和短发"保不住（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[video-model-test-plan-c01]] 视频模型的成本要按抽卡率折算成"每条可用视频的成本"再比，时间只用端到端——单价与推理时间都会误导选型（可用 · active）
- [[video-production-route-selection-c01]] 选生产方式先看画面主体——线条、文字、数据、地图用 Remotion；结构、机械、多机位用 3D；真人、表情、自然、氛围用视频模型，并且还要在自己的素材上验长相（待验证 · active）
- [[video-production-route-selection-c04]] 混用时确定的部分交给确定的工具——Blender 出资产给 Remotion，视频模型逐镜生成再剪辑；未试的一种是把渲染出的关键帧当首尾帧交给视频模型（待验证 · active）
- [[world-model-c12]] 视频的三种生产方式对应世界模型的三条表示路线——Remotion 把世界写在代码里（方程路线，常常连方程都省掉）、Blender 放在真实存在的 3D 场景里（显式 3D 路线）、视频模型放在权重里（像素路线）；三条路线正在靠拢（待验证 · active）
- [[world-model-c13]] 文生、图生视频模型没有动作输入，只能回答"接下来大概会是什么样"，回答不了"如果我这么做世界会怎样"——按三要素标准是像素路线里的生成器，还不是世界模型；Genie 3 接收操作、实时生成下一秒画面，才跨进了世界模型（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[world-model]]：[[world-model-c12]]、[[world-model-c13]]
- [[video-model-test-plan]] `part-of` 本页：[[video-model-test-plan-c01]]
- [[video-production-route-selection]] `uses` 本页：[[video-production-route-selection-c01]]、[[video-production-route-selection-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 3 条：修订 1（c01）、确认 2（c03 c05）
- 2026-11-29：新建，作为 Media-Generation 系列四篇的上层概念；测试方法归口 [[video-model-test-plan]]。
- 2026-12-17~18：系列 05、06 两轮复测注入四条——关键帧纠错修得了一帧能画清的问题、尾帧管终点不管过程、文字与画面各管一块、外观跟着图走。纠错重拍流程归口 [[video-model-test-plan]] 第 5 步，`keyframe-guided-regeneration` 判 HOLD。

## 关联概念

- [[diffusion-model]] — `uses` 主流视频模型用扩散方法在时间维上生成；也有自回归等其他路线
- [[programmatic-video]] — `contrasts` 用代码与时间线确定性合成 vs 模型概率生成
- [[world-model]] — `contrasts` 生成像素的视频模型不等于对世界状态建模
- [[llm-as-a-judge]] — `uses` 两轮复测用 Astra 做诊断与换序盲评；机器偏好与人能不能用要分开记（候选）

## 来源日记

- [[Media-Generation系列01：Foundry上的视频模型为什么经过fal]] — 格局、分发路线、四个角色、部署约束与异步调用
- [[Media-Generation系列02：五个视频模型对比]] — 参数边界、价格、输入方式、速度口径
- [[Media-Generation系列03：视频模型的测试方案]] — 测试方案、实测记录、真人照片舞蹈
- [[Media-Generation系列04：十五秒开经偈短片]] — 声音来源、逐镜生成与剪辑
- [[世界模型系列06：视频的三种生产方式]] — 动作迁移与终点越界、按画面主体分工
- [[Media-Generation系列05：用关键帧纠错重拍长镜头]] — 关键帧纠错的五步、尾帧约束的末帧差、外观改善与动作口型未改善
- [[Media-Generation系列06：只改文字还是只改画面]] — 四种做法 × 三次重拍、文字管运动画面管一致性、外观跟着图走、人工 6 批

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 video-generation-model `uses` diffusion-model；去掉关系 video-generation-model `extends` diffusion-model｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 d3598c19
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[video-generation-model]] `contrasts` [[programmatic-video]]｜—｜批准关系 [[video-generation-model]] `contrasts` [[programmatic-video]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 d3598c19
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 video-generation-model `uses` llm-as-a-judge｜—｜改为候选 [[video-generation-model]] `uses` [[llm-as-a-judge]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1097da1e
