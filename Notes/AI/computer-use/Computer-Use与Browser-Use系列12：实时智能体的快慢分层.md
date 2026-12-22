---
title: Computer Use 与 Browser Use 系列 12：实时智能体的快慢分层
created: 2026-12-23
tags:
  - computer-use
  - realtime
  - gpt-live
  - vla
  - dual-system
  - full-duplex
  - skydive
description: 把半双工语音、GPT-Live 的委托、我自己的三层设计、Skydive 和机器人 VLA 的双系统（Helix、GR00T N1、Hi Robot、π0.5）放在一起比。它们都在解决同一件事——一个模型没法又快又懂——差别在两层之间传什么、谁决定交接、慢层在算的时候快层在干什么。联合训练的一头传潜向量，快但绑在一起；拼接通用模型的一头传文字，每层能换，但慢、交接会丢信息。
---

# Computer Use 与 Browser Use 系列 12：实时智能体的快慢分层

> 接在 [系列 11：自己做一个 Skydive](Computer-Use与Browser-Use系列11：自己做一个Skydive.md) 之后。

做完系列 11，我的应用已经分成了三层：GPT-Live 听、说、看视频流，gpt-realtime-2.1 不出声地出动作，Codex 读文件和推理，中间靠代码路由接起来。回头一看，同一个结构在好几个地方都出现过：机器人 VLA 里的 System 1 和 System 2，GPT-Live 自带的委托，半双工语音里的判停器和模型。我把它们放在一起比一遍，看各自为什么分、怎么分、分到哪一步。

## 一、为什么要分

Figure 介绍 Helix 时把这件事说得很直白：VLM 骨干通用但不快，机器人的视觉运动策略快但不通用。一个模型做不到两样都好，于是分成两层，快的那层负责跟上世界的节奏，慢的那层负责想清楚要干什么。

桌面上是同一个矛盾，只是数字换了。系列 11 里，Live 念一个坐标要两秒多，Codex 想一轮要半分钟，用户等不起后者，前者又做不了读文件这种事。

## 二、放在一把尺子上

![快层和慢层各多久出一次结果：机器人在毫秒到百毫秒，桌面在秒到几十秒|900](../../../asset/fast-slow-timescale-2026-12-23.svg)

几个样本先过一遍，数字都来自原文或本系列实测：

- **Figure Helix**：S2 是一个装在机器人上的 VLM，7 到 9 Hz，负责理解场景和语言；S1 是视觉运动策略，200 Hz，把 S2 给的意图变成连续动作。两层各占一块 GPU。
- **NVIDIA GR00T N1**：System 2 是 VLM，在 L40 上跑 10 Hz；System 1 是用流匹配训练的扩散 Transformer，120 Hz 出闭环动作。两层联合训练。
- **Hi Robot**：两个 VLM，高层把开放的任务和用户的话翻译成一条简单的语言指令，低层 VLA 照着出动作块，配合动作分块可以到 50 Hz。高层每过一秒，或者用户插了一句话，就重新想一次。
- **π0.5**：只有一个模型，推理时先出一条文字子任务（比如"拿起盘子"），再按这条子任务出动作。
- **半双工语音**（Voice Live、gpt-realtime 的轮次模式）：判停器先判断用户说完了没有，约半秒，然后整段交给模型；模型说话时，"听"这件事交给打断检测。
- **GPT-Live 的委托**：前台模型一直在听、说、看，需要推理或工具时发起委托，后台可以是 Azure 托管的 Responses 模型，也可以是应用自己的任何东西。前台和后台各跑各的，官方文档专门提醒"后台完成不代表用户已经听到了答案"。
- **Skydive**：一个模型边看视频边出动作，没有分层。官方只给了相对数字，比旧的截图式快 17 到 26 倍，没有公布绝对延迟，所以不在图上。
- **我的设计**：realtime 不出声地做动作 1.2 到 2.1 秒，GPT-Live 念坐标约 2.2 秒一步，Codex 一轮几十秒。

机器人那几家，快层和慢层差 10 到 50 倍，落在毫秒到百毫秒；桌面上整体往右挪了两到三个数量级，快层在秒级，慢层到了几十秒。慢层慢到这个地步，快层不能停下来等，这一点到第五节再说。

## 三、两层之间传什么

![两层之间传的是什么：从一个模型全包到多个通用模型拼起来|900](../../../asset/fast-slow-spectrum-2026-12-23.svg)

这是我觉得最值得比的一处。从左往右排：

- **Skydive** 不用交接，看和做在同一个模型里。
- **π0.5** 的两层是同一套权重里的两个推理步骤，中间传的是它自己写下的一条文字子任务。
- **GR00T N1** 的 System 1 用交叉注意力直接读 VLM 的输出 token。
- **Helix** 的 S2 往共享内存里写一个潜向量，表示"现在想干什么"，S1 每一拍都取最新的那个。
- **Hi Robot** 的高层说一句话，低层照着做。论文自己写了，把两个角色分成两个模型"不是这个设计的根本"，下一步可以合成一个模型，只在推理时区分两个系统。
- **GPT-Live 的委托**：前台给后台的只是一个委托事件，**不带任务内容**，应用要自己从转写里拼；后台回来的是一段文字，**上限 500 token**；在我的 Azure 部署上，托管后台**拿不到视频帧**。
- **我的设计**：GPT-Live 的输入转写交给 realtime，realtime 回一个函数调用；要交给 Codex 时走委托，结果用文字回填。
- **半双工语音**：判停器切好一段音频或转写，整段交出去。

左边那一头，两层是联合训练出来的，接口是潜向量或 token：交接快、不丢信息，但两层绑在一起，换掉一层就得重新训练。右边那一头，每一层都是现成的通用模型，接口是文字：哪一层都能换，我可以把后台从 astra 换成 Terra，把出动作的那层从 GPT-Live 换成 realtime，但交接慢，还会丢东西。系列 11 踩过的坑几乎全在这条缝上：委托不带内容、回填有上限、帧传不过去、realtime 看不到视频只能靠辅助功能树里的元素名。

## 四、谁来决定交接

| 样本 | 快层 | 慢层 | 谁决定什么时候交给慢层 |
|---|---|---|---|
| Helix | S1，200 Hz | S2，7~9 Hz | 不用决定：S2 一直在后台跑，不停刷新意图 |
| GR00T N1 | System 1，120 Hz | System 2，10 Hz | 不用决定：两层按各自频率一直跑 |
| Hi Robot | 低层 VLA | 高层 VLM | 定时器加事件：每 1 秒，或用户插话时 |
| π0.5 | 动作专家 | 同一模型的子任务推理 | 模型自己：先写子任务，再出动作 |
| 半双工语音 | 判停器 | 大模型 | 判停器：判定用户说完了 |
| GPT-Live 委托 | 前台模型 | 后台模型 | 前台模型自己判断要不要委托 |
| 我的设计 | GPT-Live / realtime | Codex | 代码定范围，realtime 在范围里选，代码再核对 |

机器人那几家，大多根本不需要"决定"：慢层一直在跑，快层一直取它最新的输出，这是能联合训练、能常驻 GPU 才换来的从容。Hi Robot 用的是最朴素的办法，一秒一次或者用户说话就重想，论文说这个简单策略"效果很好"。

到了拼接通用模型的这一头，交接变成了一个要单独设计的问题。GPT-Live 把这个判断交给前台模型自己；我的设计里不放心全交给模型，改成了三步：

![我的设计：代码定范围、模型在范围里选、代码再核对，三条路和一个确认回路|900](../../../asset/fast-slow-routing-2026-12-23.svg)

1. **代码先定范围**：只看确定的信号，比如前台应用有没有元素名单、焦点能不能输入、用户共享的是屏幕还是摄像头、设置里选的是自动还是总是某一层，算出这一次允许走哪几条路。
2. **模型在范围里选**：realtime 只拿到被允许的工具。没有元素名单，就根本不给它"做动作"这个选项。
3. **代码再核对**：选项必须在范围内，每个元素名都必须在名单里，有一个不对就一个也不按；做完读一次应用状态，不对就转交 Codex。

这样分的理由是：哪些路能走，大多可以从确定的信号算出来，不该让模型去猜；真正需要模型的，只是"用户这句话想干什么"。6 类真实应用加 7 道路线题跑下来，语音 154/155、文字 155/155，唯一的错是"把屏幕亮度调到一半"只打开了显示器页就算完，属于第 2 步的判断，第 3 步的核对拦不住它。

## 五、慢层在算的时候，快层在干什么

这是分层真正的意义所在：慢层再慢，快层也不能停。

- **Helix** 的 S2 是一个异步的后台进程，S1 在它两次更新之间照样 200 Hz 地跑，用的是最新的观测加上最近一次的意图向量。Figure 还特意让推理时的时间差和训练时一致。
- **机器人的实时分块**（RTC）解决的是动作块之间的停顿：模型在执行当前这一块动作的同时生成下一块，推理延迟期间一定会被执行的动作先冻结，其余部分补全，不用重新训练。
- **GPT-Live** 的前台在委托期间照样听和说，可以先说一句"我让后台去读"，也可以用 `thinking` 悄悄补充上下文，后台结果回来再用 `commentary` 说出来。
- **半双工语音**在模型说话时只剩打断检测，用户一开口就停，没有"一边等后台一边继续对话"这回事。
- **我的设计**里，Codex 在跑的时候用户插一句"等一下，先查 API 版本"，可以并进正在跑的那一轮，这一点系列 11 验证过。但"Codex 跑到一半，用户让 Live 先去点一下别的地方"还没测，要等 realtime 接进应用之后再做。

桌面上慢层动辄几十秒，这一条比机器人更要紧。机器人的慢层再慢也就一百多毫秒，快层顶多是在用一个稍旧的意图；桌面上 Codex 一轮半分钟，如果快层在这段时间里只能干等，用户就会觉得整个系统卡死了。

## 六、我的判断

分层不会消失，但会往两头收。

**快层内部会合并。** π0.5 已经把两层做进了同一套权重，Hi Robot 的作者也说下一步要合，Skydive 干脆就是一个模型。我这里的快层拆成 GPT-Live 和 realtime 两个模型，原因很具体：GPT-Live 会看视频流但只能说话，realtime 能不出声地输出结构化动作但不吃视频流。等一个实时模型两样都有，这两层就会合回一个，代码路由里的大部分判断也就不需要了。

**快慢之间的分层会一直在。** 只要慢层要做的事和快层差两个数量级以上，比如读文件、跑测试、跨应用查资料，就不可能塞进一个每秒都要出结果的模型里。机器人那边边缘小模型加云端大模型的分工也是这个道理。会变的是两层之间的接口：现在是文字和委托事件，丢信息、有上限；联合训练那一头已经证明，接口换成潜向量交接又快又不丢东西。通用模型这一头什么时候能有类似的东西，比如后台能直接拿到前台看到的帧、前台能把意图以结构化的形式交出去，决定了这种拼接式的系统能做到多快。

这两条都是判断，不是实验结论。

## 相关

- [Computer Use 与 Browser Use 系列 11：自己做一个 Skydive](Computer-Use与Browser-Use系列11：自己做一个Skydive.md)："我的设计"的全部实测
- [Computer Use 与 Browser Use 系列 10：从轮询到流式](Computer-Use与Browser-Use系列10：从轮询到流式.md)：Skydive 公开资料与流式之后 harness 的变化
- [Voice Live 系列 18：走向全双工与视频流输入](../../../Azure/VoiceLive/Voice-Live系列18：走向全双工与视频流输入.md)：GPT-Live 前台与后台的分工
- [Voice Live 系列 19：附和与原生全双工](../../../Azure/VoiceLive/Voice-Live系列19：附和与原生全双工.md)：半双工判停与原生全双工的区别
- [VLA 系列 04：π0、FAST 与 Hi Robot](../../Embodied%20AI/VLA系列04：π0、FAST与Hi-Robot.md)、[VLA 系列 05：π0.5 与实时分块](../../Embodied%20AI/VLA系列05：π0.5与实时分块.md)
- Wiki：[VLA 模型](../../../wiki/concepts/vision-language-action-model.md)、[Computer Use](../../../wiki/concepts/computer-use.md)、[Turn-Taking](../../../wiki/concepts/turn-taking.md)

## 参考

- [Helix: A Vision-Language-Action Model for Generalist Humanoid Control](https://www.figure.ai/news/helix)（Figure）
- [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734)（2503.14734）
- [Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/abs/2502.19417)（2502.19417）
- [π0.5: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054)（2504.16054）
- [Real-Time Execution of Action Chunking Flow Policies](https://arxiv.org/abs/2506.07339)（2506.07339，RTC）
- [Delegate work in GPT-Live](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-live-delegation)（Microsoft Learn）
- [Meet Skydive](https://openai.com/index/meet-skydive)、[GPT-6.1 Terra 系统卡 Skydive 附录](https://deploymentsafety.openai.com/gpt-6-1-terra/skydive)（OpenAI）
- [Azure Live for Codex](https://github.com/huqianghui/azure-live-for-codex)（我的应用；路由与 gpt-realtime 实测见仓库里的 `docs/MODEL-CHOICE.md`）
