# 平台工程

解决的问题：平台怎样把复杂度做成可复用的路径，以及它和 Kubernetes 集群本身有什么区别。

平台工程回答开发者怎样获得自助路径。Kubernetes 回答集群怎样声明、协调和转发。两件事分开读。

## 先读

1. [平台工程与 IDP](../engineering/platform/platform-engineering-idp.md)：黄金路径、强制控制与自愿采用。
2. [平台规划与架构重构](../engineering/platform/platform-engineering-planning.md)：长期交付、维护负担和演进方式。
3. [平台服务质量](../management/platform-service-quality.md)：期望与感知的差距怎样变成经营结果。

## 接着读

- 集群本身：[Kubernetes 控制面](../engineering/platform/kubernetes/control-plane.md)、[Calico](../engineering/platform/kubernetes/calico-dataplane.md)、[Cilium](../engineering/platform/kubernetes/cilium-dataplane.md)。
- 计算怎样变成资源池：[计算与云](../engineering/platform/computing-cloud.md)。
- 一致性取舍：[分布式一致性](../engineering/architecture/distributed-consistency.md)。
