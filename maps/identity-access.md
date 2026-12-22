# 身份与访问

解决的问题：登录、联邦、授权和证书信任分别由哪一层负责。

主文是 [身份与访问](../engineering/security/identity-access.md)。长文先从章节进入，不必从头读到尾。

## 按问题进入主文

| 问题 | 章节 |
|------|------|
| 认证、授权、账号、审计先分清什么 | [导读](../engineering/security/identity-access.md#0-导读) |
| 该选哪一种协议 | [按问题选型](../engineering/security/identity-access.md#04-按问题选型) |
| OAuth 解决什么、今天还能用哪些模式 | [OAuth 2.0](../engineering/security/identity-access.md#7-oauth-20) |
| OIDC 和单纯授权有什么差别 | [OpenID Connect](../engineering/security/identity-access.md#8-openid-connect) |
| Keycloak 怎样对接 Entra ID | [对接 Microsoft Entra ID](../engineering/security/identity-access.md#136-对接-microsoft-entra-id--microsoft-365) |
| 上线前核对哪些安全基线 | [选型与安全基线](../engineering/security/identity-access.md#14-选型与安全基线) |

## 接着读

- 证书链怎样校验：[PKI 与 DigiCert G5](../engineering/security/pki-trust-chain-digicert-g5.md)。
- 流量从哪里进入：[HAProxy、Nginx、Envoy](../engineering/networking/haproxy-nginx-envoy.md)。
- 浏览器怎样代管陌生人的程序：[浏览器编年](../engineering/security/browser-custody.md)。
- Agent 调用工具时的权限：[LLM / Agent 安全](../engineering/security/llm-agent-security.md)。
