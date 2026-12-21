---
title: "环境契约有隐式/显式两种形状——取舍是上手成本 vs 可排查性，交付客户长期维护选显式"
id: environment-agnostic-c02
tags:
  - wiki
  - claim
---

### Claim: 环境契约有隐式/显式两种形状——取舍是上手成本 vs 可排查性，交付客户长期维护选显式
- **ID**：environment-agnostic-c02
- **关于**：[[environment-agnostic]]
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-07-15
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：显式契约 隐式契约

> 同一个任务在两个框架上的环境接入形态对照：**agent-lightning 契约小而隐式**——一个 rollout 函数 + tracer 标签上报 reward，上手代码最少，但 reward 悄悄没被收集到时几乎无从排查；**SkillOpt 契约大而显式**——一个文件变五个（`tasks.py`/`dataloader.py`/`rollout.py`/`evaluator.py`/`adapter.py`），但每个职责单一、纯函数为主，全部可离线单测（76 个测试零网络调用是直接收益）。对要交付客户长期维护的项目，显式契约更划算：可测试、可调试、跨平台一致（顺带的架构红利：单机纯 I/O 场景用单进程 ThreadPoolExecutor 即可，零 macOS/Linux 差异——agent-lightning 的 server-client 多进程是为跨机器 rollout/进程隔离/可杀挂死设计的，不需要那三个特性就不必付 OS 语义差异的代价）。
