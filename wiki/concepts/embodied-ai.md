---
title: "Embodied AI（具身智能）"
created: "2026-09-25"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - embodied-ai
  - robotics
aliases:
  - "具身智能"
related:
  - "[[world-model]]"
  - "[[vision-language-action-model]]"
  - "[[spatial-intelligence]]"
  - "[[agent-loop-architecture]]"
  - "[[cybernetics-agent-design]]"
  - "[[scaling-laws]]"
---

# Embodied AI（具身智能）

## 摘要

具身智能 = **让 Agent 拥有"身体"，在物理世界里完成 感知 → 理解 → 规划 → 行动 → 反馈学习 的闭环**。它与软件 Agent 是同一套逻辑——只是"工具"从 API 变成电机、"环境"从文件系统变成真实空间；所有工程分化的共同根源是：**物理世界不可回滚、连续、有噪声、代价高**。行业的核心判断：AI 能力分水岭不在"会不会说"而在"能不能做"——从建议层进入执行回路是跃迁而非线性改善，软件 Agent 已在数字世界完成这次跃迁，具身智能是同一逻辑在物理世界的延伸。

本页是具身智能域的锚点页，镜像《具身智能全景》总导读的五条主线结构：**空间层**（[[spatial-intelligence]]）→ **认知层**（[[world-model]]）→ **系统层**（分层控制回路与角色分解）→ **行动层**（[[vision-language-action-model]]，含 [[action-chunking]]、[[diffusion-model]] 方法地基）→ **落地层**（数据飞轮、自动驾驶交汇、分层选型）。源头是 2026-09-17 起与 AI 的多轮讨论沉淀成的 21 篇系列文章（Notes/Embodied AI/）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[embodied-ai-c01]] 具身智能的大部分工程问题在软件 Agent 里都有同构版本，差异全部指向"物理世界不可回滚、连续、有噪声、代价高"这一个根源（待验证 · active）
- [[embodied-ai-c02]] 空间智能是具身智能的认知底座，具身智能是空间智能最重要的落地载体（待验证 · active）
- [[embodied-ai-c03]] 数据策略本身就是技术路线——遥操作/仿真合成/人类视频转化三条数据来源与 LLM 的"人工标注/合成数据/网络爬取"三角同构，必须组合使用（待验证 · active）
- [[embodied-ai-c04]] 物理世界的落地形态普遍是 bounded autonomy，与软件 Agent 权限模型（read-only → approval → auto-accept）完全同构；L4 自动驾驶的"知道自己不知道"是其工程化极致（待验证 · active）
- [[embodied-ai-c05]] 入场点由能力级别决定而非模型新旧——Level 0 传统方案 → L1 模仿学习（ACT，几十条 demo）→ L2 VLA → L3 世界模型，升级触发条件是任务泛化需求与数据量（待验证 · active）
- [[embodied-ai-c06]] 开放权重 ≠ 随便用——许可条款是具身仿真训练的硬门槛（待验证 · active）
- [[embodied-ai-c07]] 机器人形态越"无聊"越赚钱，形态选择本质上是数据策略选择——边界清楚的 AGV、机械臂、扫地机已规模商用，人形关注最高但离商用最远；换一种形态，最贵的数据资产基本作废（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[world-model-c07]] 自动驾驶与具身智能两条产业线在世界模型层交汇——L2→L4 数据飞轮的裂缝必须靠 World Model + Simulation + RL 补（待验证 · active）

**说明本页关联的 Claim**

- [[spatial-intelligence]] `part-of` 本页：[[embodied-ai-c02]]
- [[vision-language-action-model]] `part-of` 本页：[[embodied-ai-c05]]
- [[world-model]] `part-of` 本页：[[embodied-ai-c05]]、[[world-model-c07]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-16：完备性补抽 [[机器人系统系列01：硬件形态与生态地图]]，新增 1 条 Claim。
- 2026-09-17 系列首批 9 篇成文时 wiki 零具身页面；09-20 重构为"总导读+五条主线"；09-23 Dream-RSI 论文首现系列外反向回链（世界模型系列01/03），域锚点缺位产生实际成本 → 2026-09-25 用户裁决建页（同批建齐六页）。

## 关联概念

- [[agent-loop-architecture]] — `extends` 软件 Agent loop 在具身系统里扩展为分层多频率控制回路（任务层 0.1–1Hz / 策略层 10–50Hz / 控制层 100–1000Hz + 独立安全监视器），五个本质分野：结束信号来源/时间角色/工具性质/观测性质/安全边界位置
- [[cybernetics-agent-design]] — `uses` bounded autonomy 权限模型与 ODD 安全退出是调节器/负反馈框架在物理域的应用（候选）
- [[scaling-laws]] — `uses` VITRA 证明数据规模-泛化 scaling 在人类视频预训练路线成立

## 来源日记

- [[机器人系统系列01：硬件形态与生态地图]] — 形态成熟度光谱、生态五层地图与三个跨层观察
- [[2026-09-17-周四]] — 具身智能系列首批五轮讨论成文（系列01~09）
- [[2026-09-18-周五]] — 二次~五轮追问（系列10~12 + 系列04 扩写）
- [[2026-09-20-周日]] — 自动驾驶交汇、分层选型、系列重构为五条主线
- [[2026-09-21-周一]] — VLA04/05、世界模型04/05、空间智能04 续篇

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 embodied-ai `extends` agent-loop-architecture｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 e1e035bb
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜改回候选 embodied-ai `uses` cybernetics-agent-design｜—｜改为候选 [[embodied-ai]] `uses` [[cybernetics-agent-design]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 73196b91
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[embodied-ai]] `uses` [[scaling-laws]]｜—｜批准关系 [[embodied-ai]] `uses` [[scaling-laws]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 73196b91
