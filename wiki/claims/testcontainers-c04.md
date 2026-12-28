---
title: "docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同"
id: testcontainers-c04
tags:
  - wiki
  - claim
---

### Claim: docker-compose 是静态环境，Testcontainers 是动态环境——设计目标不同
- **ID**：testcontainers-c04
- **关于**：[[testcontainers]]
- **来源**：[[Vibe-Coding系列12：测试环境即代码]]
- **首次出现**：2026-04-23
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-23｜支持｜[[Vibe-Coding系列12：测试环境即代码]]
  - 官方文档｜2026-12-28｜支持｜[Networking and communicating with containers](https://java.testcontainers.org/features/networking/)｜原句：Testcontainers actually exposes this on a random free port. This is by design, to avoid port collisions that may arise with locally running software or in between parallel test runs
  - 官方文档｜2026-12-28｜限定｜[Docker Compose Module](https://java.testcontainers.org/modules/docker_compose/)｜ComposeContainer 可在测试代码里直接拉起一个 docker-compose.yml，用 ambassador 容器把端口代理给测试；"静态"只指人手工维护的 compose 环境
- **复核**：2026-12-28 修订——依据：[Networking and communicating with containers](https://java.testcontainers.org/features/networking/)、[Docker Compose Module](https://java.testcontainers.org/modules/docker_compose/)

> docker-compose = 静态环境（你维护一个环境），Testcontainers = 动态环境（测试自己创建环境）。关键差异：并发测试（TC 天然支持随机端口隔离）、数据污染（TC 每个 test 全新数据库）、CI 隔离（TC 自动创建/销毁）。docker-compose 适合小项目单 DB，Testcontainers 适合 CI 并发、微服务、flaky test 场景。


> 2026-12-28 复核补充：这里的"静态"指人手工 `up` / `down` 维护的那套 compose 环境。compose 文件本身也能交给 Testcontainers 的 Compose 模块，由测试按需拉起、结束后销毁，两者不是非此即彼。"每个 test 全新数据库"取决于写法（容器可以跨测试复用），不是默认行为。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 97264e6a
- 2026-12-28 11:29｜/revalidate｜最近更新 2026-04-23→2026-12-28；时效类别 产品与服务→理论与方法；复核 2026-11-07 长效——依据：库内无矛盾：grep 过 Testcont…→2026-12-28 修订——依据：[Networking and commu…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：随机端口由官方 Networking 文档确认；补限定——"静态"指手工 up/down 维护的 compose 环境，compose 文件也能交给 Testcontainers 的 Compose 模块按测试动态拉起｜校验 6545a072
