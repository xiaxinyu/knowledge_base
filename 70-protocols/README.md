# 70 · 协议

传输合同、应用调用合同、身份与访问标准。文件号暂沿用原编号（`16` / `27` / `28` / `28b`）；**新写的协议稿从 `70` 起号**。

史里的「入口与权力」仍在 [10-chronicle](../10-chronicle/README.md)（`14` / `15`）。代理与 VIP 在 [20 · edge](../20-architecture/edge/)。

## 你要找什么

| 你要找什么 | 打开 |
|------------|------|
| TCP / IP / 路由 / 拥塞 / 发送余量 / socket 返回值 | [16a](./16a-tcp-ip-illustrated-treatise.md) |
| 粘包 / 半包 / 消息怎么切 | [16b](./16b-tcp-message-framing-treatise.md) |
| HTTP / HTTPS / HTTP/2 / HTTP/3 / QUIC（史） | [16](./16-http-protocol-chronicle.md) |
| MQTT、弱网、MQTT over QUIC | [27](./27-mqtt-over-quic-treatise.md) |
| gRPC / REST / 服务间怎么调 | [28](./28-http-rpc-microservice-communication-treatise.md) |
| 身份与访问：LDAP → SSO/CAS/SAML → OAuth/OIDC → IAM | [28b](./28b-identity-access-treatise.md) |
| HTTPS 证书链、信任锚、DigiCert G1–G5 | [70](./70-pki-trust-chain-digicert-g5-treatise.md) |

## 文稿

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 16 | [HTTP Protocol Chronicle](./16-http-protocol-chronicle.md) | HTTP 语义连续，换的是承载与并发 |
| 16a | [TCP/IP Illustrated](./16a-tcp-ip-illustrated-treatise.md) | 四层模型、窗口账本与主机侧路径 |
| 16b | [TCP Message Framing](./16b-tcp-message-framing-treatise.md) | 字节流上如何切出消息 |
| 27 | [MQTT over QUIC](./27-mqtt-over-quic-treatise.md) | 物联网语义；弱网可换 QUIC |
| 28 | [Microservice Communication](./28-http-rpc-microservice-communication-treatise.md) | 比组合，不比四字对立 |
| 28b | [Identity and Access](./28b-identity-access-treatise.md) | 身份与访问：目录、联邦、OAuth/OIDC、IAM |
| 70 | [PKI Trust Chain · DigiCert G5](./70-pki-trust-chain-digicert-g5-treatise.md) | 证书链签发与校验；G1→G5 根迁移 |

连读：`16` → `28` / `27`；身份与流量：`28` → [28a 入口](../20-architecture/edge/28a-haproxy-nginx-envoy-treatise.md) → `28b`；HTTPS 证书链：`16` → `70`。

## 河床

跨篇之后仍站得住的余数——不替代正文。论证在对应文稿。

| 判断 | 文 |
|------|-----|
| HTTP 语义连续，换的是承载与并发；队头阻塞换层不消失 | [16](./16-http-protocol-chronicle.md) |
| TCP/IP 四层封装；IP 尽力而为；跨网 LPM 与 IGP/BGP；TCP 窗口与拥塞 | [16a](./16a-tcp-ip-illustrated-treatise.md) |
| 应用要消息、TCP 给字节流；粘包/半包同源；对策是 message framing | [16b](./16b-tcp-message-framing-treatise.md) |
| MQTT 语义可不变；弱网下换的是传输——QUIC 压失联窗口与重连风暴 | [27](./27-mqtt-over-quic-treatise.md) |
| 「HTTP vs RPC」比的是组合；慢常在序列化与连接模型；gRPC 也是 HTTP/2 | [28](./28-http-rpc-microservice-communication-treatise.md) |
| 身份与访问：演进序 + 厂商实战（微软·Google·腾讯·阿里·字节） | [28b](./28b-identity-access-treatise.md) |
| HTTPS 信任是路径校验不是锁图标；G5 是 DigiCert 公共 TLS 默认根 | [70](./70-pki-trust-chain-digicert-g5-treatise.md) |

