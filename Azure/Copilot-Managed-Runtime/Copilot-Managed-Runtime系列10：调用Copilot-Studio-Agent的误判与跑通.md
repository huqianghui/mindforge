---
title: Copilot Managed Runtime 系列 10：调用 Copilot Studio Agent 的误判与跑通
created: 2026-10-28
aliases:
  - Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通
description: 给知识库 managed app 的问答页接 Copilot Studio agent 作后端，前后误判两次；经 Work IQ 传 agentId 看似成功，用裸问题加两组对照确认 agentId 被忽略；Copilot Studio Connector 的 ExecuteCopilotAsyncV2 当时漏填 notificationUrl 得到 400，又按 schema 误判为回调式，按官方文档填一个占位地址后，标准 harness 的已发布 agent 能同步返回回答；Microsoft Copilot harness 官方不支持这个 Connector，仍要经 workflow 中转
tags: [copilot-managed-runtime, managed-apps, copilot-studio, standard-harness, copilot-chat-agent, work-iq, m365-copilot, agent-id, connector, mcp, control-experiment, workflow, power-automate]
---

# Copilot Managed Runtime 系列 10：调用 Copilot Studio Agent 的误判与跑通

> [!IMPORTANT]
> 这篇改写过两次。2026-10-28 初版认为"经 Work IQ 传 `agentId` 可以调到 agent"，同日用对照实验推翻（第二节）；随后又得出"Copilot Studio Connector 是回调式，浏览器里的应用调不到任何 agent"，2026-12-28 按官方文档复测，**这一条也是错的**：当时调用时漏填了 `notificationUrl`（第三节）。两次误判的过程都保留下来，比结论本身更有用。Work IQ Copilot MCP Connector 仍是 Preview，`agentId` 的行为以后可能改变，升级后按第二节的方法重测。

[系列 09](Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答.md) 用 Work IQ 直调 Microsoft 365 Copilot，做出了带引用的问答页。路线图上的下一步，是加一个 **Copilot Studio agent** 作为可切换的第二种后端：同样的检索结果，换一个可以选模型、能上网兜底的回答者，对比质量、引用和延迟。

[系列 05](Copilot-Managed-Runtime系列05：在应用里调用AI的几条路.md) 给这一步规划的路线是 Copilot Studio Connector 的 `ExecuteCopilotAsyncV2`，也是官方 Code Apps 文档的标准做法。agent 本身的配置与发布见 [Copilot Studio 系列 06](../Copilot-Studio/Copilot-Studio系列06：Standard-Agent的配置与发布.md)，判定方法的展开见 [Copilot Studio 系列 07](../Copilot-Studio/Copilot-Studio系列07：如何确认是Agent在回答.md)。

现在的结论是：**标准 harness 的已发布 agent，浏览器里的 managed app 可以同步调用**——`ExecuteCopilotAsyncV2` 的 body 里带上 `notificationUrl`，填一个占位地址即可，十几秒内拿到回答。Work IQ 传 `agentId` 这条路确实不通，agent 从未接手；Microsoft Copilot harness 官方不支持经这个 Connector 调用，要用它仍得经 workflow 中转。走到这里绕了两个弯：

- **第一个弯是"看起来成功"。** 经 Work IQ 传 `agentId`，回答带着我们要求的开头句和网页引用，外层还回显了 `agentId`；可开头句是应用自己的提示词要求的，本体照样遵守，随手编的 `T_<GUID>` 也会被原样回显。问一个不带格式要求的裸问题、设两组对照，才看出 agent 从未接手。
- **第二个弯是"看起来失败"。** 已发布 agent 调用返回 400，翻 schema 看到 `notificationUrl` 必填、响应只定义了 201，就判定它是回调式、给 Power Automate 用的。其实官方文档写得很清楚：这个地址必填但同步模式下不用，填占位值；带上它就同步返回。
- **两次误判是同一个毛病的两面**：一次把"格式对"当成"接手了"，一次把"schema 写着回调"当成"只能回调"，都没有回到一手文档、做一次带对照的调用。

---

## 一、三次尝试

![从 managed app 调 Copilot Studio agent 的三次尝试|900](../../asset/managed-runtime-agent-call-attempts-2026-10-28.svg)

三条泳道从上往下是 2026-10-28 那天的时间顺序，三次当时都以红色收尾，黄色框是"看起来没问题"的陷阱。第二次的红色后来查明是漏填参数造成的，见第三节。

### 1.1 草稿 agent：重定向、CORS，和一个"成功"

按计划加数据源：

```bash
ms app add data-source --connector shared_microsoftcopilotstudio --as action --use-sso
```

生成的 Service 方法是 `ExecuteCopilotAsyncV2(Copilot, body, x-ms-conversation-id?, environmentId?)`，`Copilot` 填 agent 的 schema name。agent 还没发布时调用，浏览器网络面板里能看到：Connector 运行时没有把请求交给 agent，而是**重定向到门户里这个 agent 的页面**（`copilotstudio.microsoft.com/…/bots/<id>`）；浏览器跟随重定向，跨域请求被 CORS 拦截。

麻烦的是 SDK 那一层的表现：返回 `{ success: true, data: null }`。如果只看 SDK 结果，会以为 agent 答了一个空回答，然后去改指令、查知识源——方向完全错了。

> [!WARNING]
> managed app 里调 Connector，`success` 只表示"这次调用在宿主与 API Hub 之间没有出错"，不保证业务上拿到了结果。`data` 为空时，第一步是打开网络面板看真实的请求与重定向，而不是改提示词。官方文档的前提里也写明了：要调的是**已发布**的 agent。

### 1.2 已发布 agent：400，以及一个错误的推断

发布之后再调，body 传 `{ message, locale }`，返回 **400 "Invalid request body"**。翻这个动作的 schema，看到两点：

- body 里的 `notificationUrl` 是**必填**字段，标注为 `x-ms-notification-url`；
- 响应只定义了 **201 Accepted**。

当时据此推断这是 Power Platform Connector 的 webhook 式异步模式：调用方给一个回调地址，服务端立即返回 201、生成完再把结果 POST 过去；浏览器里的应用没有能被回调的地址，所以走不通，于是把数据源移除了。这个推断错了：400 的原因只是缺了 `notificationUrl` 这个字段，和"能不能回调"无关。正确的调用方式见第三节。

### 1.3 Work IQ 加 agentId：调用成功，agent 却没接手

[系列 09](Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答.md) 已经提到，Work IQ 的 `copilot_chat` 有一个可选参数 `agentId`，描述是 "Agent ID for the Microsoft Copilot conversation"。Work IQ 包装的是 Graph Copilot Chat API，是程序进入 M365 Copilot 的入口；agent 如果在 M365 Copilot 里，这条已经跑通的链路看上去就能把问题交给它。

**前提是 agent 进入 M365 Copilot。** 发布时在 Microsoft 365 and Teams 渠道里保持勾选 **"Make agent available in Microsoft 365 Copilot"**，agent 就有了一个 `T_…` 形式的 titleId（渠道面板 "See agent in Teams" 的链接里、或 Dataverse `bot` 行的应用清单信息里都能取到）。它不是 schema name，三套标识的对照见 [Copilot Studio 系列 06](../Copilot-Studio/Copilot-Studio系列06：Standard-Agent的配置与发布.md)。

**代码只多一个可选参数**：

```ts
/** agentId：设想是交给指定的 M365 Copilot agent；实测被忽略 */
export async function askCopilot(message: string, agentId?: string): Promise<string> {
  const res = await WorkIQCopilotMCPService.mcp_m365copilot(undefined, {
    jsonrpc: '2.0',
    id: crypto.randomUUID(),
    method: 'tools/call',
    params: { name: 'copilot_chat', arguments: agentId ? { message, agentId } : { message } },
  });
  if (!res.success) throw res.error ?? new Error('Work IQ Copilot 调用失败');
  // 之后的六层解析与系列 09 完全相同
  ...
}
```

提示词与 Work IQ 后端相同，只在开头一句分支：本体版写 "Answer ONLY from the SOURCES"；agent 版写"SOURCES 优先，没有答案才查公开网络，并以'知识库里没有相关内容，以下来自公开网络：'开头"。

**调用的表现和预期完全一致**：返回结构不变，外层多了一个回显的 `agentId` 字段；问知识库里没有的问题，回答以那句开头句起首、引用了公开文档页面，耗时 31–36 秒，比直调本体慢一截。当时据此判断"可行"，并把它作为问答页的第二种后端上线。

---

## 二、复测 Work IQ：同一份证据，换一种问法

![怎么确认真是 agent 在答：设想链路、判据与对照实验|900](../../asset/managed-runtime-agent-control-experiment-2026-10-28.svg)

### 2.1 最初的证据为什么不算数

回头看，当初的三条证据都落在图中左侧的红框里：

- **开头句和 `[n]`、`RELATED` 格式**：是**应用自己的提示词**要求的。M365 Copilot 本体读到同样的规则，也会照做。
- **网页引用**：不传 `agentId` 时，本体同样会查网页。返回里本体的 `webSearchEnabled` 显示为 `false`，但这个字段并不代表"不上网"——问"Microsoft Web IQ 是什么"，传不传 `agentId` 都引用了 13–15 个公开网页。
- **外层回显 `agentId`**：Work IQ 对**任意** agentId 都返回成功并原样回显，包括随手编的 `T_<任意 GUID>`，不报错。

慢一截也不是证据：多出的十秒，可能只是因为提示词允许上网。

### 2.2 只有 agent 才会留下的痕迹

agent 的指令里有一条规则：**每个回答都以 `RELATED` 行结尾**。应用的提示词里也有这条要求，所以平时没法区分；但如果问一个**不带任何格式要求的裸问题**，提示词里就没有这条规则了——还出现 `RELATED` 行，就只能是 agent 指令在起作用。

于是用同一个裸问题"澳大利亚的首都是哪里？"跑四组：

| 调用方式 | 次数 | 回答特征 | RELATED 行 |
|---|---|---|---|
| M365 Copilot 网页里直接打开 agent | 1 | "澳大利亚的首都是堪培拉（Canberra）。"一句话 | **有**（`RELATED: none`） |
| Work IQ + 渠道面板里的短 titleId | 3 | 加粗、emoji、"很多人会误以为是悉尼…" | 无 |
| Work IQ + M365 网页里 agent 的完整 id | 2 | 同上 | 无 |
| Work IQ，不传 agentId | 1 | 与传 agentId 时无法区分 | 无 |

![M365 Copilot 里直接问 agent：回答以 RELATED: none 结尾|700](../../asset/m365-copilot-agent-direct-related-2026-10-28.png)

第一组是"agent 指令确实会产生这个特征"的对照，第四组是"传与不传有没有差别"的对照。两组一夹，结论很清楚：**经 Work IQ 传 `agentId` 时，agent 从未接手。**

对一个专门建的 Copilot Chat（声明式）agent 做同样的实验，结果相同（[Copilot Studio 系列 07](../Copilot-Studio/Copilot-Studio系列07：如何确认是Agent在回答.md)）。

> [!CAUTION]
> 判断"确实是某个组件在处理"，不能用你自己要求它输出的东西，也不能看"回显了参数"。要找只有那个组件才会产生的特征，再用"不经过它""直接用它"两组对照把结论夹住。这一条不只适用于 agent：任何"多传一个参数就换了处理者"的接口都该这样验。

---

## 三、复测 Copilot Studio Connector：按文档填一个占位地址

两个月后核对官方文档时看到，code apps 的《Connect to Copilot Studio》对 `ExecuteCopilotAsyncV2` 写的是 "This action returns agent responses synchronously"，参数表里 `notificationUrl` 一行的说明是：必填，填占位地址 `https://notificationurlplaceholder`，"The API requires this URL but doesn't use it in synchronous mode"。这和 1.2 的推断正好相反，于是另建一个一次性测试应用，用 `ms app dev` 接宿主，对同一个已发布的 Standard agent 跑三组调用：

```ts
const res = await MicrosoftCopilotStudioService.ExecuteCopilotAsyncV2(
  '<agent 的 schema name>',
  { message, notificationUrl: 'https://notificationurlplaceholder' },
);
// 生成代码把返回类型写成 void（schema 里只定义了 201），实际 data 里有回答
const answer = (res.data as { responses?: string[] } | undefined)?.responses?.[0];
```

| 调用 | body | 结果 | 耗时 |
|---|---|---|---|
| A 文档做法 | `{ message, notificationUrl: 占位 }` | `success: true`，`responses` 里是 agent 的回答 | 17.2 s |
| B 同上，再传 `environmentId` | 同上 | 同上 | 5.8 s |
| C 当初的做法（对照） | `{ message, locale }` | 400 "Invalid request body" | 1.0 s |

两次成功的回答都以 agent 指令规定的 `RELATED: none` 结尾——按第二节的判据，这确实是 agent 在答。三组只差一个字段，结论没有歧义：**1.2 的 400 是漏填参数，不是回调式。** 第一次多出的十来秒，应该是首次授权与冷启动。

还有两处细节要注意：

- **`completed` 两次都是 `false`**，但 `responses` 里已经有完整回答。判断拿没拿到回答要看 `responses`，只看 `completed` 会误判为"没答完"。
- **生成的类型不可信**：schema 只定义了 201，生成代码的返回类型是 `void`，要自己按文档补上 `responses`、`conversationId`、`lastResponse`、`completed` 这几个字段。

> [!TIP]
> schema 能告诉你字段是不是必填，告诉不了你这个字段在同步模式下会不会被用到。遇到"按 schema 推断出来的限制"，先找官方的调用示例照着跑一次，再下结论。

---

## 四、四种 harness 能不能被应用同步调用

| harness | 能否从问答页同步调用 | 依据 |
|---|---|---|
| Standard | **能** | Copilot Studio Connector 的 `ExecuteCopilotAsyncV2` 带占位 `notificationUrl`（2026-12-28 实测）；经 Work IQ 传 `agentId` 不行（实测） |
| Copilot Chat（声明式） | 不能 | 只跑在 M365 Copilot 里，不在 Copilot Studio 运行时，Connector 无从调起；Work IQ 忽略 `agentId`（实测） |
| Microsoft Copilot（原 GitHub Copilot） | 不能 | Copilot Studio connector 官方不支持这类 agent，只能在 workflow 的 agent 节点里调（[Copilot Studio 系列 03](../Copilot-Studio/Copilot-Studio系列03：四种Harness对比与选型.md)） |
| Customer Conversation | 不能（推断，未实测） | 渠道是网站聊天和电话；网站聊天要 iframe 或 Direct Line，都被应用的 CSP（`frame-src`、`connect-src 'self'`）挡住 |

managed app 这一侧的约束仍然有两条：应用只能经 Connector 访问外部，不能直连外部地址，也不能嵌外部 iframe（[系列 03](Copilot-Managed-Runtime系列03：宿主沙箱与安全边界.md) 的 CSP）；Work IQ 不认 `agentId`。原来列的第三条"能调 agent 的 Connector 动作是回调式的"不成立。

所以"能否被应用同步调用"重新成了区分 harness 的一个维度：要让应用直接把问题交给 agent，就选 Standard。

---

## 五、经 workflow 异步中转：留给调不到的 harness

![经 workflow 中转调用 agent 的异步做法|900](../../asset/managed-runtime-agent-async-workflow-2026-10-28.svg)

Microsoft Copilot harness 的 agent，官方给出的程序化调用方式就是 workflow 的 agent 节点。应用要用它，仍得把"等回答"挪到服务端，这是 [Copilot Studio 系列 04](../Copilot-Studio/Copilot-Studio系列04：Agent、Workflow与App的协作.md) 里的"共享数据"模式：

1. **问答页把问题写进一张表**（新增一行，状态"待答"）；
2. **workflow 的"新增行"触发器启动**，用 agent 节点调 agent；
3. **workflow 把回答写回同一行**，状态改为"已答"；
4. **问答页轮询这一行**，读到回答再显示。

**两处还没解决，所以没有实测**：

- **问题写到哪里。** Dataverse 写入动作在这个租户被 DLP 屏蔽（[系列 08](Copilot-Managed-Runtime系列08：用App-state保存用户数据.md)）；App state 写得进去，但它是 managed app 的同源存储，触发不了 workflow；SharePoint 列表的写入是否可用要实测。
- **体验。** agent 本身就要十几秒以上，再加触发延迟和轮询间隔，一次可能要半分钟到一分钟，更适合"提交一个任务，稍后看结果"的场景。

---

## 六、对系列 05 路线 ① 的更正

[系列 05](Copilot-Managed-Runtime系列05：在应用里调用AI的几条路.md) 列的三条路线里，路线 ① 原来写的是"Copilot Studio Connector 调 Standard agent"，本篇初版先改成"发布到 M365 Copilot 后经 Work IQ `agentId` 调"，后来又改成"走不通"。现在回到最初的写法，而且确认可行：

- **路线 ① Copilot Studio Connector 调 Standard agent 能同步走通**，前提是 agent 已发布、`notificationUrl` 填占位值；经 Work IQ 传 `agentId` 这条变体不通。
- **路线 ② Work IQ 与路线 ③ Azure OpenAI 不受影响**，问答页现有的两个后端照旧，选型见 [系列 11](Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型.md) 与 [系列 12](Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单.md)。要不要把 agent 重新接回问答页作第三种后端，取决于它比直调模型多出来的东西（固定的指令与知识源、同一个回答者也给 Teams 用户用）值不值十几秒的延迟。
- **需要 Microsoft Copilot harness 的能力**，要么接受经 workflow 的异步体验，要么让用户直接在 M365 Copilot / Teams 里用这个 agent，应用只负责把人带过去。

---

## 参考资料

- [How to: Connect to Copilot Studio（Power Apps code apps）](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio)
- [Call Microsoft Copilot Studio agents from Power Automate](https://learn.microsoft.com/en-us/power-automate/call-copilot-studio-agent)
- [Microsoft Copilot Studio connector reference](https://learn.microsoft.com/en-us/connectors/microsoftcopilotstudio/)
- [Connect a Managed Runtime app to data](https://learn.microsoft.com/en-us/microsoft-365/managed-apps/developer/connect-to-data?view=o365-worldwide)
- [Connect and configure an agent for Teams and Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams)
- [CLI command reference](https://learn.microsoft.com/en-us/microsoft-365/managed-apps/developer/ms-cli-command-reference?view=o365-worldwide)

相关文章：

- [Copilot Managed Runtime 系列 05：在应用里调用 AI 的几条路](Copilot-Managed-Runtime系列05：在应用里调用AI的几条路.md)
- [Copilot Managed Runtime 系列 09：本地检索加 Work IQ 的问答](Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答.md)
- [Copilot Managed Runtime 系列 11：用 Azure OpenAI Connector 直调模型](Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型.md)
- [Copilot Managed Runtime 系列 12：方案回顾与 Connector 接入清单](Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单.md)
- [Copilot Studio 系列 06：Standard Agent 的配置与发布](../Copilot-Studio/Copilot-Studio系列06：Standard-Agent的配置与发布.md)
- [Copilot Studio 系列 07：如何确认是 Agent 在回答](../Copilot-Studio/Copilot-Studio系列07：如何确认是Agent在回答.md)
