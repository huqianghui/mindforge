---
title: "语义模型先要说清\"数的是什么\"——同一个问题按行数、按订单数答案不同；`COUNT(*) FILTER` 数的是符合条件的行，只有一行一单时才能直接读成订单数，按订单号去重的 `COUNT(DISTINCT)` 才是订单数"
id: semantic-layer-c01
tags:
  - wiki
  - claim
---

### Claim: 语义模型先要说清"数的是什么"——同一个问题按行数、按订单数答案不同；`COUNT(*) FILTER` 数的是符合条件的行，只有一行一单时才能直接读成订单数，按订单号去重的 `COUNT(DISTINCT)` 才是订单数
- **ID**：semantic-layer-c01
- **关于**：[[semantic-layer]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验（作者在 SQLite 上实算）+ 理论

> 例子：订单 A123 有两笔成功扣款（P10 ¥80、P11 ¥40），B456 只有一次失败的尝试。"按下单日统计至少有一笔成功扣款的订单数"，12 月 1 日的答案是 1——把订单和支付连起来、按成功状态过滤得到 2 行，对订单号去重之后才是 1。部分扣款也满足条件，所以指标名用 `orders_with_captured_payment` 比"已付款订单"更准确。Ossie 首页示例指标 `paid_orders` 写的是 `COUNT(*) FILTER (WHERE source.paid)`，数的是行。文章示例写成 `COUNT(DISTINCT orders.order_id) FILTER (WHERE payments.status = 'CAPTURED')`。
