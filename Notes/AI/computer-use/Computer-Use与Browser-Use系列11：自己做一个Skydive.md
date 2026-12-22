---
title: Computer Use 与 Browser Use 系列 11：自己做一个 Skydive
created: 2026-12-22
tags:
  - computer-use
  - skydive
  - gpt-live
  - codex
  - app-server
  - set-of-marks
  - streaming
description: 用 Azure 上的 gpt-live-1.2 和本机 Codex App Server 做 Skydive 式的语音操控电脑。GPT-Live 一直在看视频流，自己就能把按键定位到 1 个点以内，但它不能调函数、只能把坐标念出来，速度被语速卡住；在画面上叠编号后，每步压到约 0.8 秒。读文件、跑命令这类慢活仍交给 Codex，一次实测里 46 秒有 37 秒在等它。
---

# Computer Use 与 Browser Use 系列 11：自己做一个 Skydive

> 接在 [系列 10：从轮询到流式](Computer-Use与Browser-Use系列10：从轮询到流式.md) 之后。系列 10 研究的是 Skydive 本身；这一篇是我自己动手做了一个，用的是我在 Azure 上部署的模型。

Skydive 的演示看下来，最打动我的是速度。说一句话，鼠标就动了，不是那种"截图、想、点、再截图"的节奏，而是边看边做。OpenAI 给的数字是反应速度快 17 到 26 倍，OSWorld 上一个任务从 11 分钟降到 2 分钟左右，准确率差不多。模型还是那个 GPT-6.1 Terra，变的是模型和电脑之间的循环。

Skydive 只能用 Terra，也只在 ChatGPT 桌面版里。我想要的是同样的体验跑在自己的部署上：实时那一层用 gpt-live-1.2，需要推理时用我自己选的模型。Codex 把它的 harness 通过 App Server 开放出来了，这一层我可以直接接，于是就做了一个桌面应用：[Azure Live for Codex](https://github.com/huqianghui/azure-live-for-codex)。下面的实验代码、原始数据和实验记录也都在这个仓库里。

## 一、第一版：Live 听看说，Codex 想和做

第一版的分工很直接：gpt-live-1.2 通过 WebRTC 接麦克风和屏幕视频，负责实时对话；凡是要读代码、跑命令、操作应用的事，它发起委托，应用把委托翻译成一轮 Codex 任务。

Codex 这一侧，应用自己拉起一个 `codex app-server` 子进程，走 stdio 上的 JSON-RPC。按 OpenAI 那篇 [解锁 Codex 运行框架：我们如何构建 App Server](https://openai.com/zh-Hans-CN/index/unlocking-the-codex-harness/) 的说法，App Server 既是协议，也是托管 Codex 核心线程的常驻进程，桌面应用、IDE 插件和 TUI 都是它的客户端。我用到的就是那几个稳定接口：`thread/start` 开线程，`turn/start` 发任务，任务跑到一半用户插话就 `turn/steer` 塞进当前这一轮，取消就 `turn/interrupt`。推理模型和推理强度在每一轮的 `turn/start` 里单独指定，不用改 Codex 的全局配置。

这样搭起来有两处和想的不一样：

- **委托事件里不带任务内容。** GPT-Live 只告诉你"它要委托了"，给一个编号，说的是什么得应用自己从语音转写里拼出来。
- **回传有 500 token 上限。** Codex 的结果常常是一大段日志或改动，应用要先压成一句能说出口的结论再交回去，细节放在界面上。

第一版能用：共享一个报错窗口，说"看看这里的报错，帮我查一下项目，先别改代码"，Codex 在后台只读检查，中途说"等一下，先查 API 版本"也能插进正在跑的那一轮，最后 Live 用中文把结论念出来。一个只读检查大约 33 到 56 秒。

Skydive 模式也做了：Ctrl+Space 呼出，屏幕顶部一个小胶囊，说"打开计算器，算 12 乘 34"，Codex 调它自带的电脑操作工具去点。问题是慢，**每一步都要等一轮 Codex 推理**，推理里还要自己再截一次图，测下来每步大约 5 秒。离 Skydive 差了一个量级。

## 二、GPT-Live 本来就在看

卡在这里的时候我才意识到一件事：gpt-live-1.2 本来就在吃视频流。屏幕一直以 1280×800 的画面送进去，它在一直看。第一版里这份视频只用来聊天，点哪里却要交给 Codex 再截一次图、再想一轮。

那能不能让 Live 自己出动作？查下来有两道坎：

- **GPT-Live 不能直接调函数。** 在会话上挂 `tools`，服务端直接拒绝；所有工具都要经过委托。
- **委托到后端时视频帧没跟过去。** 文档说 Responses 委托会自动带最多 8 帧，在我的 Azure 部署上，后端模型回的是"未收到画面截帧"，只能由应用自己截一帧塞过去。

剩下一条路有点取巧：**让 Live 把坐标说出来**。指令里写清楚画面是 1280×800，"点哪个键，就只回答这个键中心的坐标"，应用从它的输出转写里解析出数字，换算到屏幕上，再去执行。

我先用一块合成画布测精度：随机摆放的数字键，每次重新打乱，标准答案已知。10 个大键 20 次全中，离按键中心 0 到 1 像素；30 个 70×44 像素的小键挤在一起，15 次也全中，误差不超过 2 像素。从说完口令到坐标出来，1.7 到 2.1 秒。

合成画布上还出过一次值得记的错：同一个键连问两次，布局已经换了，它照搬了上一次的坐标，没有重新看。指令里要明确"每次都看最新画面"。

然后上真实的 macOS 计算器（按键 48×48 点），每次按完读计算器的显示核对。24 次里 21 次按对，按对的离中心不超过 1.2 点，从说完到按下大约 2.2 秒。没按对的 3 次里，两次是它直接说"画面里看不到这个键"，没有瞎编；一次给的坐标落在所有按键之外（第九节会再说到这一次）。

## 三、推理模型反而慢

按一般的直觉，定位这种事交给推理模型更稳。我把同一张画面交给推理模型出 `click(x, y)`，和 Live 自己报坐标放在一起比：

![说完一句话到按键按下，各条路径要多久：上半是单步点一个键，下半是一句话 11 次按键|900](../../../asset/skydive-live-latency-2026-12-22.svg)

- **gpt-6.3-astra**：走 GPT-Live 自带的 Responses 委托要 7.9 秒，其中约 3 秒是后端在拿到画面前空跑；应用收到委托后自己调，降到 5.7 秒。
- **gpt-6.1-terra**：就是 Skydive 用的那个模型，比 astra 快约 1 秒，真实桌面上 4.8 秒，点对的那些同样准。它支持把推理强度设成 `none`，但 `none` 和 `low` 一样快，剩下的 3 秒花在读图和服务往返上，不在推理。
- **gpt-realtime-2.1**：能调函数、能只输出文本，看上去最对路。实测 2.1 秒，速度和 Live 差不多，但定位差很多，同样的大按键误差几十到上百像素，10 次只中 8 次，mini 版只中 3 次。

推理模型准，但多一跳就多 2 到 3 秒；realtime 输出通道对了，眼睛不够准。看得准、出得快的，反而是一直在看视频流的 GPT-Live。

## 四、慢在"说"

单步 2 秒还行，连着按就露馅了。一句"帮我算 123 乘 45，再减去 678"，Live 看一眼画面，一口气说出 11 个坐标，应用依次去按，结果全对，但用了 27.3 秒，平均 2.5 秒按一下。

[![念坐标：GPT-Live 一口气说出 11 个坐标，应用依次按下，约 27 秒算出 4,857（真实录屏，点击看视频）|260](../../../asset/skydive-live-coords-2026-12-22.webp)](../../../asset/skydive-live-coords-2026-12-22.mp4)

节奏就是它念"坐标 481，627"的语速。GPT-Live 的输出只有语音，文本是语音的转写，官方事件文档写明转写片段带着会话时间线上的起止时间，"片段边界反映的是音频节奏"。我试了四种"只要文本"的会话配置，全部被拒；又试了在 WebRTC 里不接收语音，转写照样按语速推过来。**只要动作得从它嘴里说出来，上限就是语速。**

## 五、叠编号：让它少说字

能做的就是让它少说。我在发给 Live 的画面上给每个按键左上角叠一个黄底黑字的小编号，指令改成"说出要按的键的编号"。编号只叠在送给模型的那路视频里，用户自己的屏幕上看不到。

![GPT-Live 实际看到的画面：每个按键左上角叠了编号（画面中一条系统提示已抹去）|300](../../../asset/skydive-live-marks-frame-2026-12-22.jpg)

同一道题，Live 说的是"编号 13；编号 14；编号 15；编号 8……"，11 次按键 9.8 秒算完，第一下在说完后 1.8 秒，之后每按一下约 0.8 秒。三道题（4、6、11 次按键）分别是 4.2、5.8、9.8 秒，全对，比念坐标快将近三倍。

[![念编号：同一道题 11 次按键约 10 秒算完（真实录屏，点击看视频）|260](../../../asset/skydive-live-marks-2026-12-22.webp)](../../../asset/skydive-live-marks-2026-12-22.mp4)

> 录屏是计算器窗口本身，看不到编号；按键中间那一条模糊是抹掉的系统提示。

编号这招在 GUI agent 里有个名字叫 Set-of-Marks，常见用法是为了让模型指得准；在这里它的价值是让模型说得短。要留个心眼：计算器是规整的 5×4 键盘，Live 有可能部分是凭布局常识推出编号，不全靠看。不规则的界面还没测。

## 六、每步回看：稳，但慢一倍

一口气说完有个隐患：它只看了一眼，按的过程中出了岔子不会知道。我又试了另一种节奏：每次只说下一步的坐标并发起委托，应用按完把计算器当前的显示回传给它，它看完最新画面再说下一步，按完还会自己报"完成，结果是四千八百五十七"。

三道题都对，可同一道 11 步的题用了 54 秒，是一口气说完的两倍，每步多出来的是一来一回的委托，加上它每次都要客气一句"点完继续"。按错代价大的操作值得这么做，日常按几下计算器不值得。

## 七、复杂的事还是交给 Codex

Live 再快，也碰不到我电脑上的文件，也跑不了命令。我设计了一个它一个人做不完的任务：`price` 文件里写着单价和数量，说"帮我看一下 price 文件里的单价和数量，在计算器上算出总价"。

![一次实测的时间线：Live 在 1 秒时委托，Codex 读文件 36.8 秒，Live 再用 6.5 秒按完 37 × 12 =|900](../../../asset/skydive-live-codex-timeline-2026-12-22.svg)

Live 在说完 1 秒后发起委托，嘴上说一句"我让后台去读"；应用把这句话交给 Codex（只读，用 Terra），Codex 读完文件回传"单价 37 元，数量 12"，用了 36.8 秒；Live 接着用编号按完 AC、3、7、×、1、2、=，7 次按键 6.5 秒，计算器显示 444。

[![Live 加 Codex：前面一直是 0，在等 Codex 读文件，最后几秒连续按完得到 444（4 倍速，点击看原速视频）|260](../../../asset/skydive-live-codex-2026-12-22.webp)](../../../asset/skydive-live-codex-2026-12-22.mp4)

46 秒里有 37 秒在等 Codex，而且这还是冷启动的一次性调用；常驻的 App Server 线程会快一些，但一轮推理加工具调用的量级摆在那里。这个例子把分工切得很清楚：

| 交给谁 | 做什么 | 实测 |
|---|---|---|
| GPT-Live | 听、看、在画面上指出要点的地方 | 单步约 2 秒，叠编号后每步约 0.8 秒 |
| 推理模型（Terra） | 同一张画面出坐标，需要判断时用 | 单步约 4.8 秒，没有更准 |
| Codex | 读文件、跑命令、查资料、多步改代码 | 一轮 30 到 60 秒，取决于任务 |

## 八、和 Skydive 还差在哪

做到这一步，我对 Skydive 快在哪理解得更具体了。**看这一半，公开的实时模型已经做到了**：GPT-Live 一直在看视频流，定位精度足够点 48 点的按键。**差的是出动作这一半**：Skydive 的模型直接输出动作，我这里动作要借语音这条通道走出来，所以拼的是谁说得短。编号是现阶段最好的压缩，再往下就要等 GPT-Live 这类模型能输出结构化的动作，而不是念出来。

这也是我觉得它会影响物理 AI 的地方。机器人那边早就是快慢两层：快系统几十毫秒出一次动作，慢系统做规划（见 [System One Model](../../../wiki/concepts/system-one-model.md)、[VLA 模型](../../../wiki/concepts/vision-language-action-model.md)）。我这个小实验就是同一个结构搬到了桌面上：GPT-Live 是快系统，看着视频流，秒级给出"按哪里"；Codex 是慢系统，读文件、推理，几十秒一轮。和机器人不同的是，这里的快系统是一个能听懂人话、能对话的通用大模型，而不是专门训练的小策略网络。等实时模型能把动作当成输出的一种模态，而不是先念成文字，快系统这一层就能直接用通用模型来做了。这一条是我的判断，不是实验结论。

## 九、几处坑

- **画面跟着窗口走。** macOS 的台前调度会在别的应用启动时把窗口挪走，Live 看到的就成了壁纸。共享画面要跟着目标窗口，而不是固定一块屏幕区域。
- **合成的鼠标事件被应用忽略。** 权限检查都通过了，计算器就是不响应模拟点击；换成对坐标处的界面元素直接执行"按下"（辅助功能的 AXPress），每次都管用。坐标仍然完全由模型决定。
- **每次动作都存下那一帧。** 有一次 Live 和 Terra 给出了几乎一样的错坐标，两个模型对着同一个不存在的键，多半是那一刻的画面本身不对，可那一帧没存，没法查。之后每次按键都把送给模型的画面存下来。
- **按完要核对。** 坐标落在按键里不等于按上了，有一次压在按键边缘，界面没反应。每一步都读一次应用状态，比相信坐标靠谱。
- **黑屏时它会编。** 早期一次共享到的是黑帧，Live 读出了一串根本不存在的代码。现在应用会检测黑屏并悄悄告诉它"画面是黑的"，指令里也写了看不清就说看不清。

## 相关

- [Computer Use 与 Browser Use 系列 10：从轮询到流式](Computer-Use与Browser-Use系列10：从轮询到流式.md)：Skydive 公开资料、为什么快、harness 哪里变了
- [Computer Use 与 Browser Use 系列 09：三条执行路径对比](Computer-Use与Browser-Use系列09：三条执行路径对比.md)：观察策略决定 token 成本
- [Voice Live 系列 18：走向全双工与视频流输入](../../../Azure/VoiceLive/Voice-Live系列18：走向全双工与视频流输入.md)：GPT-Live 的视频流输入
- Wiki：[Computer Use](../../../wiki/concepts/computer-use.md)、[System One Model](../../../wiki/concepts/system-one-model.md)、[VLA 模型](../../../wiki/concepts/vision-language-action-model.md)、[Turn-Taking](../../../wiki/concepts/turn-taking.md)、[Model-Harness Codesign](../../../wiki/concepts/model-harness-codesign.md)

## 参考

- [Azure Live for Codex](https://github.com/huqianghui/azure-live-for-codex)（本文的应用与实验代码；实验记录见仓库里的 `docs/SPIKE-direct-action.md`）
- [Meet Skydive](https://openai.com/index/meet-skydive)（OpenAI，2026-12-14）
- [解锁 Codex 运行框架：我们如何构建 App Server](https://openai.com/zh-Hans-CN/index/unlocking-the-codex-harness/)（OpenAI）
- [Codex App Server](https://learn.chatgpt.com/zh-Hans/docs/app-server)（文档）
- [codex-rs/app-server](https://github.com/openai/codex/tree/main/codex-rs/app-server)（源码）
- [Delegate work in GPT-Live](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-live-delegation)、[GPT-Live event API reference](https://learn.microsoft.com/en-gb/Azure/foundry/openai/gpt-live-reference)（Microsoft Learn）
- [Delegation and tools in GPT-Live](https://developers.openai.com/api/docs/guides/live-delegation)（OpenAI）
