# 20 · 架构

系统如何立身。按簇分子目录；**协议专论在 [70-protocols](../70-protocols/README.md)**，不在本域平底堆。

## 子目录

| 簇 | 目录 | 收什么 |
|----|------|--------|
| 企业与服务 | [enterprise/](./enterprise/) | EA、服务代际、平台工程、架构思维 |
| 分布式平台 | [platform/](./platform/) | 一致性、K8s 控制面、Calico、Cilium |
| 机器 | [machine/](./machine/) | 访存、流水线 |
| 数据 | [data/](./data/) | Kafka、WAL/MVCC |
| 入口 | [edge/](./edge/) | 代理与 VIP（HAProxy / Nginx / Envoy） |

## 文稿

### enterprise/

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 20 | [Enterprise Architecture](./enterprise/20-enterprise-architecture-treatise.md) | 战略译成可执行安排 |
| 21 | [Service Architecture Evolution](./enterprise/21-service-architecture-evolution.md) | 复杂度转移与代际 |
| 21a | [Platform Engineering · IDP](./enterprise/21a-platform-engineering-idp-treatise.md) | TVP + IDP；黄金路径 |
| 21b | [Platform Planning & Re-architecture](./enterprise/21b-platform-engineering-planning-rearchitecture-treatise.md) | 规划、KTLO、架构重构 |
| 25 | [Architecture Thinking (CTO)](./enterprise/25-architecture-thinking-cto-treatise.md) | 价值思维与五级跳 |

### platform/

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 22 | [Distributed Consistency](./platform/22-distributed-consistency-treatise.md) | 强一致与可用取舍 |
| 23 | [Kubernetes Control-Plane](./platform/23-kubernetes-control-plane-doctrine.md) | 声明式协调与 Label |
| 24 | [Calico L3 Dataplane](./platform/24-calico-l3-dataplane-treatise.md) | 节点即路由器 |
| 24a | [Cilium eBPF Dataplane](./platform/24a-cilium-ebpf-dataplane-treatise.md) | eBPF 换底座 |

### machine/

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 26 | [CPU Memory Access](./machine/26-cpu-memory-access-treatise.md) | Load：VA → Cache → DRAM |
| 26a | [CPU Instruction Pipeline](./machine/26a-cpu-instruction-pipeline-treatise.md) | 吞吐、冒险、乱序 |

### data/

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 29 | [Kafka Event Streaming](./data/29-kafka-event-streaming-treatise.md) | 可回放事件日志 |
| 29a | [WAL · MVCC · Consensus Log](./data/29a-data-store-wal-mvcc-treatise.md) | 耐久·可见·集群保证 |

### edge/

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 28a | [HAProxy · Nginx · Envoy](./edge/28a-haproxy-nginx-envoy-treatise.md) | 代理 L4–L7；VIP 入口 |

推荐：`20` → `21` → `21a`；平台 `23` → `24` / `24a`；调用与身份见 [70](../70-protocols/README.md)。

## 河床

跨篇之后仍站得住的余数——不替代正文。论证在对应文稿。

| 判断 | 文 |
|------|-----|
| 企业架构把战略译成可执行安排；教学四大域、实践六层；不是照搬某一框架 | [20](./enterprise/20-enterprise-architecture-treatise.md) |
| 复杂度不会消失，只会转移；跨节点之后，强一致与持续可用必须取舍 | [21](./enterprise/21-service-architecture-evolution.md) / [22](./platform/22-distributed-consistency-treatise.md) |
| 平台工程=TVP+IDP；强制控制非强制采用；CNCF 五维成熟度 | [21a](./enterprise/21a-platform-engineering-idp-treatise.md) |
| 平台长期交付靠提案与自下而上路线图；演进优先架构重构而非绿地 2.0 | [21b](./enterprise/21b-platform-engineering-planning-rearchitecture-treatise.md) |
| Calico：节点即路由器；Cilium：eBPF 换底座 | [24](./platform/24-calico-l3-dataplane-treatise.md) / [24a](./platform/24a-cilium-ebpf-dataplane-treatise.md) |
| 写代码是架构师的必要能力，不是 CTO 的充分条件；价值思维是第一性 | [25](./enterprise/25-architecture-thinking-cto-treatise.md) |
| 一次 Load：VA→TLB/页表→PA→Cache→DRAM；慢常在链路 | [26](./machine/26-cpu-memory-access-treatise.md) |
| 流水线抬吞吐而非把单指令延迟÷N；冒险→转发/预测；乱序、按序退休、超标量 | [26a](./machine/26a-cpu-instruction-pipeline-treatise.md) |
| 代理在 L4–L7，VIP 入口在 L2–L3；五种入口机制与代理正交 | [28a](./edge/28a-haproxy-nginx-envoy-treatise.md) |
| Kafka 是可回放的分布式事件日志；不是数据库，也不是同步 RPC | [29](./data/29-kafka-event-streaming-treatise.md) |
| WAL/MVCC 是合同；etcd 逐写 Raft，ES 用 translog+refresh | [29a](./data/29a-data-store-wal-mvcc-treatise.md) |

