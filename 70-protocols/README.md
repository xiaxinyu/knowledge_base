# 70 · 协议

传输合同、应用调用合同、身份与访问标准。文件号暂沿用原编号（`16` / `27` / `28` / `28b`）；**新写的协议稿从 `70` 起号**。

史里的「入口与权力」仍在 [10-chronicle](../10-chronicle/README.md)（`14` / `15`）。代理与 VIP 在 [20 · edge](../20-architecture/edge/)。

## 你要找什么

| 你要找什么 | 打开 |
|------------|------|
| TCP / IP / 路由 / 拥塞 | [16a](./16a-tcp-ip-illustrated-treatise.md) |
| 粘包 / 半包 / 消息怎么切 | [16b](./16b-tcp-message-framing-treatise.md) |
| HTTP / HTTPS / HTTP/2 / HTTP/3 / QUIC（史） | [16](./16-http-protocol-chronicle.md) |
| MQTT、弱网、MQTT over QUIC | [27](./27-mqtt-over-quic-treatise.md) |
| gRPC / REST / 服务间怎么调 | [28](./28-http-rpc-microservice-communication-treatise.md) |
| 登录、SSO、OAuth2、OIDC、SAML、CAS、JWT、LDAP、RBAC、IAM | [28b](./28b-identity-auth-sso-oauth-iam-treatise.md) |

## 文稿

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 16 | [HTTP Protocol Chronicle](./16-http-protocol-chronicle.md) | HTTP 语义连续，换的是承载与并发 |
| 16a | [TCP/IP Illustrated](./16a-tcp-ip-illustrated-treatise.md) | 四层模型与主机侧路径 |
| 16b | [TCP Message Framing](./16b-tcp-message-framing-treatise.md) | 字节流上如何切出消息 |
| 27 | [MQTT over QUIC](./27-mqtt-over-quic-treatise.md) | 物联网语义；弱网可换 QUIC |
| 28 | [Microservice Communication](./28-http-rpc-microservice-communication-treatise.md) | 比组合，不比四字对立 |
| 28b | [Identity Auth · SSO / OAuth / IAM](./28b-identity-auth-sso-oauth-iam-treatise.md) | 身份栈：合同、令牌、目录、授权、平台 |

连读：`16` → `28` / `27`；身份与流量：`28` → [28a 入口](../20-architecture/edge/28a-haproxy-nginx-envoy-treatise.md) → `28b`。

## 河床

跨篇之后仍站得住的余数——不替代正文。论证在对应文稿。

| 判断 | 文 |
|------|-----|
| HTTP 语义连续，换的是承载与并发；队头阻塞换层不消失 | [16](./16-http-protocol-chronicle.md) |
| TCP/IP 四层封装；IP 尽力而为；跨网 LPM 与 IGP/BGP；TCP 窗口与拥塞 | [16a](./16a-tcp-ip-illustrated-treatise.md) |
| 应用要消息、TCP 给字节流；粘包/半包同源；对策是 message framing | [16b](./16b-tcp-message-framing-treatise.md) |
| MQTT 语义可不变；弱网下换的是传输——QUIC 压失联窗口与重连风暴 | [27](./27-mqtt-over-quic-treatise.md) |
| 「HTTP vs RPC」比的是组合；慢常在序列化与连接模型；gRPC 也是 HTTP/2 | [28](./28-http-rpc-microservice-communication-treatise.md) |
| 身份栈：SSO 是目标；OAuth2 / OIDC / SAML / CAS 是合同；JWT 是令牌；LDAP / RBAC / IAM 是落地 | [28b](./28b-identity-auth-sso-oauth-iam-treatise.md) |

