---
title: "Identity and Access · SSO / OAuth / OIDC / IAM"
aliases:
  - "28b"
  - "身份与访问"
  - "单点登录"
  - "SSO"
  - "OAuth"
  - "OIDC"
topics:
  - "身份与访问"
  - "单点登录"
  - "OAuth"
  - "OIDC"
kind: treatise
former_path: "70-protocols/28b-identity-access-treatise.md"
---
# Identity and Access · SSO / OAuth / OIDC / IAM

> 身份与访问专论：目录、联邦登录、开放授权到可运营 IAM。合读 [28](../networking/microservice-communication.md)、[28a](../networking/haproxy-nginx-envoy.md)、[21](../architecture/service-architecture-evolution.md)。网络主题见 [网络](../networking/README.md)；证书见 [PKI](pki-trust-chain-digicert-g5.md)。

**结论：** SSO 是目标；OAuth / OIDC / SAML / CAS 是合同；JWT 是令牌编码；LDAP / SCIM 管目录与供给；RBAC 管细权限；IAM / IDaaS 是产品拼装。新系统默认 **OIDC（授权码 + PKCE）**；存量企业常要 **SAML**；勿新做 Implicit / Password。

主体含 CSDN 原文梳理（[来源](https://sailfish.blog.csdn.net/article/details/134271013)，CC BY-SA）；「补注」与 §14～15 为现行口径，冲突时以补注为准。

## 摘要

按技术演进组织：目录 → 联邦 → OAuth / OIDC → JWT → SCIM → RBAC → IAM。

**与本文落地相关的产品栈：** Microsoft Entra ID / Microsoft 365（员工认证，常含 Authenticator MFA，§15.2）→ Keycloak Identity Brokering（§13）→ 业务 OIDC Client 使用 Keycloak 签发的 JWT 做 RBAC（§13.5、§11）。协议基础见 §7～9。

**关键词：** Keycloak；Entra ID；Microsoft 365 / Office 365；Microsoft Authenticator；MFA；Conditional Access；OAuth 2.1；PKCE；OIDC；JWT；RBAC；Identity Brokering；Realm；IAM

---

## 目录

- [摘要](#摘要)
- [0. 导读](#0-导读)
  - [0.1 四件事：认证 · 授权 · 账号 · 审计](#01-四件事认证--授权--账号--审计)
  - [0.2 角色](#02-角色)
  - [0.3 IAM 里有什么](#03-iam-里有什么)
  - [0.4 按问题选型](#04-按问题选型)
  - [0.5 演进与关联](#05-演进与关联)
  - [0.6 怎么读](#06-怎么读)
  - [0.7 容易漏的几件事](#07-容易漏的几件事)
- [1. 本地认证到跨系统需求](#1-本地认证到跨系统需求)
- [2. 目录服务 LDAP](#2-目录服务-ldap)
  - [补注：LDAP 解决什么——以及它不是什么](#补注ldap-解决什么以及它不是什么)
- [3. 单点登录 SSO](#3-单点登录-sso)
- [4. CAS](#4-cas)
  - [补注：CAS 解决什么问题](#补注cas-解决什么问题)
- [5. SAML 2.0](#5-saml-20)
  - [补注：SAML 与 OIDC 怎么选](#补注saml-与-oidc-怎么选)
- [6. OpenID 2.0](#6-openid-20)
- [7. OAuth 2.0](#7-oauth-20)
  - [补注：OAuth 模式深讲——解决什么、用在哪、今日是否还能用](#补注oauth-模式深讲解决什么用在哪今日是否还能用)
- [8. OpenID Connect](#8-openid-connect)
  - [补注：标准 OIDC 案例（企业与 SaaS）](#补注标准-oidc-案例企业与-saas)
- [9. JWT](#9-jwt)
  - [补注：Access · ID · Refresh——各解决什么问题](#补注access--id--refresh各解决什么问题)
- [10. SCIM](#10-scim)
  - [补注：SCIM 解决什么问题](#补注scim-解决什么问题)
- [11. RBAC](#11-rbac)
  - [补注：RBAC 解决什么——和 OAuth scope 怎么叠](#补注rbac-解决什么和-oauth-scope-怎么叠)
- [12. IAM 与 IDaaS](#12-iam-与-idaas)
- [13. Keycloak](#13-keycloak)
  - [13.1 核心概念（官方术语）](#131-核心概念官方术语)
  - [13.2 Identity Brokering](#132-identity-brokering)
  - [13.3 OIDC 端点](#133-oidc-端点)
  - [13.4 创建与配置 OIDC Client](#134-创建与配置-oidc-client)
  - [13.5 Token 中的角色映射](#135-token-中的角色映射)
  - [13.6 对接 Microsoft Entra ID / Microsoft 365](#136-对接-microsoft-entra-id--microsoft-365)
  - [13.7 常见误配](#137-常见误配)
  - [13.8 适用边界](#138-适用边界)
- [14. 选型与安全基线](#14-选型与安全基线)
  - [14.1 协议与合同对照](#141-协议与合同对照)
  - [14.2 目录、供给与授权模型](#142-目录供给与授权模型)
  - [14.3 产品与部署地图](#143-产品与部署地图)
  - [14.4 安全基线（学习用清单）](#144-安全基线学习用清单)
  - [14.5 建议学习顺序](#145-建议学习顺序)
- [15. 厂商实战](#15-厂商实战)
  - [15.1 先分清两条产品线](#151-先分清两条产品线)
  - [15.2 Microsoft（Entra ID / Microsoft 365 认证）](#152-microsoftentra-id--microsoft-365-认证)
    - [15.2.1 名字怎么叠：Office 365 · Microsoft 365 · Entra](#1521-名字怎么叠office-365--microsoft-365--entra)
    - [15.2.2 员工登录时实际发生了什么](#1522-员工登录时实际发生了什么)
    - [15.2.3 认证因素与 Microsoft Authenticator](#1523-认证因素与-microsoft-authenticator)
    - [15.2.4 谁强制 MFA：Security defaults 与 Conditional Access](#1524-谁强制-mfasecurity-defaults-与-conditional-access)
    - [15.2.5 和你们 Keycloak 栈怎么叠](#1525-和你们-keycloak-栈怎么叠)
    - [15.2.6 应用注册与 Authorize URL（开发侧）](#1526-应用注册与-authorize-url开发侧)
  - [15.3 Google](#153-google)
  - [15.4 腾讯（微信 · QQ · 云上身份）](#154-腾讯微信--qq--云上身份)
  - [15.5 阿里（支付宝 · 云 IDaaS）](#155-阿里支付宝--云-idaas)
  - [15.6 字节（抖音 · 飞书）](#156-字节抖音--飞书)
  - [15.7 对照总表与动手入口](#157-对照总表与动手入口)
- [本章要点](#本章要点)
- [结束语](#结束语)
- [参考文献](#参考文献)

---

## 0. 导读

### 0.1 四件事：认证 · 授权 · 账号 · 审计

嘴上说「登录」，其实常混了四件事：

| | 问什么 | 不做会怎样 |
|--|--------|------------|
| **认证** Authentication | 你是谁？ | 密码到处复制；分不清用户 |
| **授权** Authorization | 你能干嘛？ | 登录成功 = 全能管理员 |
| **账号** Account / Provisioning | 号从哪来、何时关掉？ | 入职离职靠人肉开号 |
| **审计** Audit | 出事能否翻出来？ | 无法追责 |

国内常叫 **4A**；国际文档多写 **IAM**。云上买的那套叫 **IDaaS**（Identity as a Service）。

### 0.2 角色

| 角色 | OAuth / OIDC | SAML | 人话 |
|------|--------------|------|------|
| 用户 | Resource Owner | Subject | 本人 |
| 应用（要令牌） | Client | （常在 SP 侧） | 网站 / App / 服务 |
| 登录与发凭证 | Authorization Server / OP | IdP | 统一登录中心 |
| 守业务资源 | Resource Server | SP | API / 业务系统 |
| 信登录结果的应用 | RP | SP | 「信 IdP 说你是张三」 |

能安全存 `client_secret` 的叫**机密客户端**（有后端的网站）；SPA / 原生 App 存不住，叫**公开客户端**，必须上 **PKCE**，别把密钥塞进前端包。

### 0.3 IAM 里有什么

产品（Keycloak、Entra、阿里云 IDaaS…）外壳下面，通常就是四块：

```mermaid
flowchart TB
  subgraph IAM["IAM / IDaaS"]
    direction LR
    A["认证<br/>OIDC · SAML · CAS"]
    B["授权<br/>OAuth · RBAC"]
    C["账号<br/>LDAP · SCIM"]
    D["审计<br/>日志"]
  end
  U[用户] --> A
  A -->|凭证| T[ID Token / Access Token / Assertion / Ticket]
  T --> B --> API[业务]
  C -.-> A
  A --> D
  B --> D
```

| 块 | 解决什么 | 常见产出 |
|----|----------|----------|
| 认证 | 相信「现在是张三」 | ID Token、SAML Assertion、CAS 票 |
| 授权 | 张三能调哪些 API / 菜单 | Access Token、角色判定 |
| 账号 | 入职开通、离职停用 | 目录与 SCIM 同步 |
| 审计 | 事后复盘 | 可检索日志 |

OIDC 的 ID Token **几乎总是 JWT**；access token 可以是 JWT，也可以是不透明字符串。

### 0.4 按问题选型

| 你要干什么 | 用什么 | 常见落地 |
|------------|--------|----------|
| 公司多系统一次登录 | SSO：OIDC / SAML / CAS | Keycloak、Entra、Okta |
| App 访问用户在某平台的数据（不交密码） | OAuth 2.0 | 微信、支付宝、GitHub |
| 标准「登录身份」声明 | **OIDC** | 现代 SaaS、SPA、移动 |
| 采购合同点名联邦 | **SAML 2.0** | 大量企业 SaaS |
| 服务调服务、没用户 | Client Credentials | M2M、批跑 |
| 查员工账密 / 组 | LDAP / AD | Active Directory、OpenLDAP |
| 云应用自动开销户 | **SCIM** | 多数 IDaaS |
| 菜单 / 数据范围 | RBAC（或 ABAC） | 权限中心、Keycloak Authorization |

细对照与安全清单见 [§14](#14-选型与安全基线)；厂商见 [§15](#15-厂商实战)。

### 0.5 演进与关联

**时间线（先后出现，不等于后一个取代前一个）：**

| 大约年代 | 出现 | 当时疼什么 |
|----------|------|------------|
| 1990s | LDAP / AD | 员工账密、组放哪 |
| 2002–05 | SAML、CAS | 企业 / 校园一次登录 |
| 2007–12 | OAuth 1→2 | App 要用户数据，又不想拿密码 |
| 2014 | **OIDC** | 在 OAuth 上标准化「登录是谁」 |
| 2015 前后 | JWT（RFC 7519）、SCIM、PKCE | 令牌可校验；云应用开销户；公开客户端安全 |

**关联关系（不要理解成一条单线进化）：**

```mermaid
flowchart TB
  LDAP["LDAP / AD<br/>身份目录（花名册）"]
  LDAP --> Fed["企业联邦登录"]
  Fed --> CAS["CAS<br/>票根 SSO"]
  Fed --> SAML["SAML 2.0<br/>XML 断言"]
  LDAP --> IdP["现代 IdP / IDaaS<br/>Keycloak · Entra…"]
  IdP --> SAML
  IdP --> OIDC
  LDAP --> SCIM["SCIM<br/>往云应用同步账号"]

  OAuth["OAuth 2.0<br/>委托授权"]
  OAuth --> OIDC["OIDC<br/>OAuth + ID Token"]
  JWT["JWT / JWS / JWE<br/>令牌编码"]
  OIDC --> JWT
  OAuth -.->|部分 access token| JWT
```

| 关系 | 正确说法 |
|------|----------|
| OIDC 与 OAuth | OIDC **建在** OAuth 2.0 之上，多了 ID Token / UserInfo |
| JWT 与 OIDC | JWT 是 **载体**（尤其 ID Token）；不是登录协议，也不是 OIDC 的「下一代」 |
| SAML 与 OIDC | **并行**的两套联邦登录合同；新项目偏 OIDC，存量企业常双栈 |
| CAS 与 SAML/OIDC | CAS **协议**是票根式 SSO；Apereo CAS **产品**常同时对外提供 SAML/OIDC |
| LDAP 与 SCIM | LDAP 多是真相源；SCIM 把账号 **推到** 没有 LDAP 口的 SaaS——互补，不是互相取代 |
| OAuth 与 SSO | OAuth 解决「授权访问资源」；SSO 解决「少登几次」——可叠在同一 IdP，不是同一个问题 |

### 0.6 怎么读

- **现网（Keycloak + Entra/M365）：** [§13](#13-keycloak)（Brokering、Client、token 角色、接 Entra）→ [§15.2](#152-microsoftentra-id--microsoft-365-认证)（员工认证与 Authenticator）→ 必要时回 §7～9、§11。  
- **按协议演进：** §1→§12，再进 §13 / §15。  
- **安全清单：** §14.4。

Implicit、Password：只作反例，不要新做。

### 0.7 容易漏的几件事

| 话题 | 一句话 |
|------|--------|
| 同域 Cookie | 同一父域共享登录 Cookie，最简单的 SSO；跨域不够用 |
| 登出 / SLO | 退出一家还是退出全家？只清本站、IdP 会话还在，会「假退出」 |
| BFF | SPA 别长期把 refresh 塞 `localStorage`；可让后端持 token |
| JWS ≠ JWE | 常见 JWT 是签名可被解码；加密是另一回事 |
| SAML 绑定 | 回传断言常用 **HTTP-POST**，不只有 302；还有 IdP 发起 |
| Kerberos | 域内无感登录，常和 AD 一起；可再换成 OIDC/SAML 给云应用 |
| Device Code | 电视 / CLI 用；别和 Implicit 混 |
| Hybrid | 新项目别用；回到授权码 + PKCE |

```mermaid
flowchart TB
  C[同域 Cookie] -.->|跨域不够| F[CAS / SAML / OIDC]
  F --> O[OAuth 开放授权]
  L[LDAP/AD] --> F
  L --> S[SCIM]
```


## 1. 本地认证到跨系统需求

用户登录（身份认证、权限管控）是应用系统的基本能力。应用服务要知道当前是谁在使用系统，现实世界中的人要向虚拟世界证明自己的身份。最简单手段就是双方约定一个独一无二的口令（龙门飞甲，便知真假），即用户名 + 密码。因为用户名密码只有用户自己和服务系统知道，通过判断这两个信息的有效性，服务器才能知道你就是你。口令不能够每次见面都讲一次，因为讲得越多，非常麻烦且泄露的风险就越高，于是便有了token（一段时间有效，可以代替口令）。

同时为了保证安全性，整个验证过程会加入很多加密手段（传输加密、存储加密、多次错误锁定、密码强度校验、双因素验证等）。同时还会加入图片验证码来防止暴力破解，验证码从最早的数字 + 干扰线模式开始一路发展出很多形态，如汉字识别、数学公式、图形判断、滑块等等。验证码技术的升级增加了服务的安全性，但也降低了用户体验，反面教材中以12306抢票系统为首，受到网友万人吐槽实属业内独一份。

随着时代的发展，人们越来越依赖手机，同时手机号也基本实现了实名制，基于手机的登录模式占比越来越高。 最常见的就是 手机号 + 短信验证码登录，该模式是目前应用最为广泛的登录方式之一。

还有由运营商提供的 SIM / 网关类登录（取号、本机校验等）。下面两张是运营商侧确认交互的界面示例（非协议时序图）：

![移动云盘登录确认口令示意](assets/28b-identity-auth/00.png)

![SIM 卡发短信系统确认示意](assets/28b-identity-auth/01.png)

这类能力常用来减少图形验证码；具体是「短信确认 / STK / 网关取号」因厂商而异，和后文 OAuth/OIDC **不是同一层协议**。

再后来出现了一些生物识别技术，如指纹、面部识别等等。这些认证手段解决了最原始的身份认证问题，但随着时代的发展，信息系统越来越庞大，分布式高可用的微服务体系大行其道。各个系统之间紧密通讯，但又相互独立。跨系统、跨平台之间的身份认证变得非常必要，于是便有了SSO。


## 2. 目录服务 LDAP

轻型目录访问协议（英文：Lightweight Directory Access Protocol，缩写：LDAP）。是一个开放的，中立的，工业标准的应用协议，通过IP协议提供访问控制和维护分布式的目录信息。LDAP起源于上个世纪，延续至今在企业内部（OA、ERP）的地位依然牢不可破。一个常用用途是单点登录，用户可以在多个服务中使用同一个账密，常用于公司内部网站的登录认证。

[LDAP 中文网](http://www.ldap.org.cn/)

简单地说：

1、DAP是一个协议（X.500），LDAP是他的一个轻量级变种协议

2、LDAP（轻型目录访问协议）是一种目录访问协议，而目录信息是存储在目录数据库内的。实现了LDAP协议的目录数据库有很多，其中最出名、影响最广的就是 Microsoft Active Directory。除此之外，还有Sun one Directory、IBM directory server。以及开源的openldap（OpenLDAP, Main Page）、Apache Directory LDAP（Welcome to Apache Directory — Apache Directory）。

3、我们常说的LDAP服务器，是指部署了某一目录数据库（如微软的Active Directory）的应用服务器，该服务器对外提供LDAP服务。

4、目录数据以树形结构存储，不支持事务，读性能远大于写性能。

目录数据库由服务端和客户端组成，这一点和我们常用的关系型数据库（MySQL）一样。但不同的是，LDAP数据库的客户端和服务端通讯是遵循标准的LDAP协议的，故对于同一个客户端程序，底层的服务端理论上是可以直接切换不同厂商的。

LDAP以树形结构存储数据，不支持事务，读性能远大于写性能。整棵树的任何一个分支都可以单独放在一个服务器中进行分布式管理，不仅有利于做服务器的负载均衡，还方便了跨地域的服务器部署。这个优势在查询负载大或企业在不同地域都设有分公司的时候体现尤为明显。

LDAP目录中存储了用户名和密码信息，使用LDAP登录的时候其实和普通的数据库登录没什么大的区别，客户端连接服务端后，搜索比对存储的用户名和密码信息。

SpringBoot集成ldap：

```xml
<!-- Maven 坐标示意（原文列举） -->
<dependency>
  <groupId>org.springframework.boot</groupId>
  <artifactId>spring-boot-starter-data-ldap</artifactId>
</dependency>
```

### 补注：LDAP 解决什么——以及它不是什么

| | LDAP / AD | OIDC / SAML | SCIM |
|--|-----------|-------------|------|
| **问题** | 员工与组放哪、怎么查 | 浏览器里怎么登录 / 联邦 | 云应用里账号怎么自动开/关 |
| **接口气味** | 目录查询（树、DN、bind） | 浏览器重定向 + 令牌/断言 | HTTP REST 同步 User/Group |
| **常见误用** | 把「能 LDAP 绑过」当成完整 SSO | — | 用手工开号代替供给 |

**人话：** LDAP/AD 像公司花名册 + 门禁底账；它告诉你「库里有没有这个人、密码对不对」，**本身不是**「逛十个网站只用登一次」的联邦协议。把「应用能绑 LDAP」说成「已经做了 SSO」，是最常见的概念滑坡。

**场景：** HR / AD 当真相源 → 应用直接绑 LDAP 验密，或 IdP **Federation** 读目录后再发 OIDC/SAML。互联网 SaaS 往往没有 LDAP 口，账号开通要靠 SCIM（见后文）。域内无感登录还常碰到 **Kerberos**（见 §0.7）。


## 3. 单点登录 SSO

**百科：** 单点登录（Single Sign On），简称为 SSO，是比较流行的企业业务整合的解决方案之一。SSO的定义是在多个[应用](https://baike.baidu.com/item/%E5%BA%94%E7%94%A8/3994271?fromModule=lemma_inlink)系统中，用户只需要登录一次就可以访问所有相互信任的应用系统。

要实现SSO，需要构建以下两个主要内容：

### 共享认证系统

需要有一个集中的认证系统，这个认证系统要完成以下几个基本工作：

- 存储和维护所有的用户信息，用户信息的增删改查，密码修改重置，用户冻结解锁等
- 完成登录认证，下发 token
- 验证token的有效性

为了保持大型系统的灵活性，用户信息必要时允许下发给子系统存储，但增删改操作只能在中心认证系统执行，执行完通过某种途径同步给子系统（一般是消息队列）。子系统本地存储的数据仅能做信息查询，并保持和中心服务器的通讯，以保证用户信息的时效性。

### 识别与校验 Token

在SSO的场景下，当用户在身份认证系统完成登录操作后，后续所有的系统间交互都是基于认证系统下发的token来进行了。下游系统应该可以获取token，发送请求时携带token，并可向认证系统进行token有效性的校验。SSO优缺点：

#### 优点

- 用户一次登录，多端访问，提高了用户使用的效率
- 独立的认证系统，简化了应用程序开发，提高了开发人员效率
- 用户信息集中维护，简化了管理，提高了运营人员效率
- 便于构建大型分布式系统

#### 缺点

- 系统复杂度提升，开发和维护成本高，小型项目不适用
- 因可能牵扯太多下游系统，不利于重构，需尽可能保证兼容性升级
- 部分敏感系统可能被过度暴露（可通过敏感内容做二次身份确认避免该问题）

> **勘误：** 原文此处标题曾误写成「Keycloak · 缺点」；内容实为 **SSO 的缺点**，与后文 Keycloak 章无关。

### 前/后端分离

单点的架构中前端和后端代码都在一个项目中，对开发人员的开发、业务部署都带来了阻力，于是就出现了前后端分离模式，如下的前后端分离模式图：

![前后端分离部署与请求路径（Nginx + 应用服务）](assets/28b-identity-auth/02.png)

前后端分离模式中出现了跨域问题，跨域使得浏览器和服务器数据交互受到阻碍，并且也无法获取Cookie中的sessionId了。如果想要通过Cookie和Session方式来实现登录认证，那么就要解决跨域问题，此时就有了跨域资源共享（CORS）。CORS的流程如下：

![CORS 预检（OPTIONS）后再发真实请求](assets/28b-identity-auth/03.png)

通过CORS解决了跨域问题之后，登录认证的方式继续使用Cookie和Session方式来完成。


## 4. CAS

**百科：** CAS是Central Authentication Service的缩写，中央认证服务，一种独立开放指令协议。CAS 是 耶鲁大学（Yale University）发起的一个开源项目，旨在为 Web 应用系统提供一种可靠的单点登录方法，CAS 在 2004 年 12 月正式成为 JA-SIG 的一个项目。

**协议特点**

1、开源的企业级单点登录解决方案。

2、CAS Server 为需要独立部署的 Web 应用。

3、CAS Client 支持非常多的客户端(这里指单点登录系统中的各个 Web 应用)，包括 Java, .Net, PHP, Perl, Apache, uPortal, Ruby 等语言编写的各种web应用。

4、CAS属于Apache 2.0许可证，允许代码修改，再发布（作为开源或商业软件）。

<https://github.com/apereo/cas>

CAS是开源的SSO方案中最有影响力的，在github上的热度非常高。

![CAS 项目 GitHub 热度示意](assets/28b-identity-auth/08.png)

[CAS | Apereo](https://www.apereo.org/projects/cas)

![Apereo CAS 项目页示意](assets/28b-identity-auth/09.png)

### 概念

- **CAS server：** 负责验证用户和授权访问权限。
- **CAS client：** 通常和web应用集成在一起，通过CAS协议和CAS server交互，负责检索在CAS server已授权用户的标识；
- **service ticket：** 加密字符串，作为凭证被用来从客户端获取服务访问权限。

### 架构

![CAS 产品架构：多协议前端 + 多种认证后端](assets/28b-identity-auth/10.png)

> 配图画的是 **Apereo CAS 产品**：对上可讲 CAS / SAML / OAuth 等，对下接 LDAP、库、AD。这与「CAS **协议**＝票根 ST/TGT」要分开：协议是一种合同，产品常是多协议 IdP。

CAS服务器是基于Spring Framework构建的Java servlet，其主要职责是通过签发和验证票据来验证用户并授予对支持CAS的服务（CAS客户端程序）的访问权限。

CAS客户端是一个软件包，可以与各种软件平台和应用程序集成，以便通过某些身份验证协议（例如CAS、SAML、OAuth）与CAS服务器通信。

客户端通过几种受支持的协议中的任何一种与服务器通信。除了自己的CAS协议外，市面上主流的基本都支持，如SAML、OpenID Connect、OpenID、OAuth 2.0等。

### 协议过程

![CAS 浏览器 SSO：首次登录、同应用再访、第二应用免登（TGT/ST）](assets/28b-identity-auth/11.png)

### 补注：CAS 解决什么问题

**痛点（人话）：** 学校/公司里几十个网站，每个都要输一遍账密——用户烦，管理员改密更烦。

**做法：** 只认一个 **CAS 登录中心**。你登录成功后，中心给你一张短命的 **ST（业务票）**；业务站拿着票回去问中心「这票是谁的？」再给你开本地会话。你在中心的长期登录态叫 **TGT**（可以理解成「售票处的会员卡」，用它才能不断打出一张张 ST）。

```mermaid
sequenceDiagram
  actor U as 浏览器
  participant App as 业务 Web
  participant CAS as CAS Server
  U->>App: 访问受保护页
  App->>U: 302 → CAS /login?service=
  U->>CAS: 登录（若尚无 TGT）
  CAS->>U: 302 回 service?ticket=ST
  U->>App: 带 ST 访问
  App->>CAS: /serviceValidate?ticket=ST
  CAS->>App: 用户标识（XML/JSON）
  App->>App: 建本地会话
```

| 对比 | CAS 票根 | OIDC code | SAML Assertion |
|------|----------|-----------|----------------|
| 载体 | ST / TGT | 授权码 → token | XML Assertion |
| 典型域 | 内网 / 高校 Web | 云原生 / 移动 / SaaS | 企业采购联邦 |
| 今日 | 产品仍多，常**同时**对外 OIDC/SAML | 新项目默认 | 存量刚需 |

**选型：** 已有 Apereo CAS 且多为传统 Web → 可继续；**新绿叶应用**优先让同一 IdP 发 OIDC，CAS 作统一入口亦可（原文也写 CAS 产品支持多协议）。

### URIs

CAS 是基于http的协议，所以要求它的每一个组件都可以被url访问到，具体如下：

| URI | Description |
| --- | --- |
| `/login` | credential requestor / acceptor |
| `/logout` | destroy CAS session (logout) |
| `/validate` | service ticket validation [CAS 1.0] |
| `/serviceValidate` | service ticket validation [CAS 2.0] |
| `/proxyValidate` | service/proxy ticket validation [CAS 2.0] |
| `/proxy` | proxy ticket service [CAS 2.0] |
| `/p3/serviceValidate` | service ticket validation [CAS 3.0] |
| `/p3/proxyValidate` | service/proxy ticket validation [CAS 3.0] |

#### `/login`

Simple login example:

```text
https://cas.example.org/cas/login?service=http%3A%2F%2Fwww.example.org%2Fservice
```

The service query parameter here is the URL of the application. This URL value MUST be URL-encoded. In this example, service is `http://www.example.org/service`. Once CAS server authenticated user, it will redirect to this URL with a serviceTicket query parameter.

#### `/logout`

Destroys a client’s single sign-on CAS session. The ticket-granting cookie is destroyed, and subsequent requests to `/login` will not obtain service tickets until the user again presents primary credentials (and thereby establishes a new single sign-on session).

#### `/validate`（CAS 1.0）

Checks the validity of a service ticket. `/validate` is part of the CAS 1.0 protocol and thus does not handle proxy authentication. CAS MUST respond with a ticket validation failure response when a proxy ticket is passed to `/validate`.

#### `/serviceValidate`（CAS 2.0）

Checks the validity of a service ticket and returns an XML-fragment response. `/serviceValidate` MUST also generate and issue proxy-granting tickets when requested. `/serviceValidate` MUST NOT return a successful authentication if it receives a proxy ticket. It is RECOMMENDED that if `/serviceValidate` receives a proxy ticket, the error message in the XML response SHOULD explain that validation failed because a proxy ticket was passed to `/serviceValidate`.

#### `/proxyValidate`（CAS 2.0）

MUST perform the same validation tasks as `/serviceValidate` and additionally validate proxy tickets. `/proxyValidate` MUST be capable of validating both service tickets and proxy tickets.

#### `/proxy`（CAS 2.0）

Provides proxy tickets to services that have acquired proxy-granting tickets and will be proxying authentication to back-end services.

#### `/p3/serviceValidate`（CAS 3.0）

MUST perform the same validation tasks as `/serviceValidate` and additionally return user attributes in the CAS response.

#### `/p3/proxyValidate`（CAS 3.0）

MUST perform the same validation tasks as `/p3/serviceValidate` and additionally validate proxy tickets.

在最新的 CAS 3.0 中又添加了多个链接，感兴趣的大家可以上 CAS 官网查看。[CAS Protocol 3.0 Specification](https://djangocas.dev/docs/4.0/CAS-Protocol-Specification.html#authors-version)



## 5. SAML 2.0

安全断言标记语言（英语：Security Assertion Markup Language，简称SAML）是一个基于XML的开源标准数据格式，它在系统之间交换身份验证和授权数据，尤其是在身份提供者和服务提供者之间交换。SAML解决的最重要的需求是Web端应用的单点登录，目前能见到的基本都是最新版本 2.0 。

协议古老且内容庞大， 特点是使用XML传输，SP（Service Provider）和 IDP（Identity Provider）之间不直接通讯，而是通过用户的浏览器进行两次重定向完成认证跳转。

> **读原文时注意：** 「两次重定向」是教学简化；产业默认常见组合是 **Redirect（去 IdP）+ POST（回 SP）**，详见本节补注。

![SAML 2.0 SP 发起浏览器联邦示意](assets/28b-identity-auth/15.png)

> 配图为 SP 发起、浏览器中转的抽象步骤；回传断言在工程上多为 **HTTP-POST 到 ACS**（见补注），不限于两次 302。

### 补注：SAML 与 OIDC 怎么选

**SAML 解决什么：** 企业已有 IdP（ADFS / 企业 Entra 等），业务系统要「信 IdP 的登录结果」，且采购/合规常点名 SAML。报文是 XML Assertion；浏览器当邮差（两次重定向），SP 与 IdP 不必直连。

```mermaid
sequenceDiagram
  actor U as 浏览器
  participant SP as SP业务应用
  participant IdP as IdP
  U->>SP: 1. 访问受保护资源
  SP->>U: 2. Redirect/POST → IdP（AuthnRequest）
  U->>IdP: 3. 登录或已有会话
  IdP->>U: 4. 通常 HTTP-POST 表单 → SP ACS
  Note over IdP,SP: Response+Assertion；体量大，规范上少用 Redirect 回传
  U->>SP: 浏览器自动提交断言
  SP->>SP: 5. 验签、建本地会话
```

二者都能做「IdP 登录、SP / RP 信任断言」，但工程气味不同。Microsoft Entra 等厂商决策指南与产业实践可概括为：

| 维度 | SAML 2.0 | OIDC（基于 OAuth 2.0） |
|------|----------|------------------------|
| 消息 | XML Assertion | JSON / JWT + REST |
| 开发体验 | 企业集成老兵熟悉；移动 / SPA 较重 | 云原生、移动、SPA、微服用起来更顺 |
| 典型买家 | 大型企业、合规 / 采购指定「必须 SAML」 | 新 SaaS、消费者与开发者生态 |
| 与授权 | 偏 SSO / 属性断言 | 登录（ID Token）与 API 授权（access token）同族 |
| 迁移现实 | 大量存量应用短期难拔掉 | 新项目默认；IdP 常 **双栈**（同一用户目录上同时发 SAML 与 OIDC） |

**补充：**

- 原文「两次重定向」是简化直觉。Web SSO 里：AuthnRequest 可用 Redirect/POST/Artifact；**Response（带 Assertion）按剖面通常走 HTTP-POST 或 Artifact**——断言太大，很少用 Redirect 塞进 URL。  
- 文中时序是 **SP 发起**。还有 **IdP 发起**：门户点图标进 SaaS，IdP 直接 POST 无请求的 Response 到 SP。  
- 「SP 与 IdP 不直连」指浏览器 SSO 里用户当邮差；Artifact 解析时 SP 会**回 IdP 拉断言**（这时就有服务端通道）。

**学习建议：** 新系统优先 **OIDC**；合同或遗留只给 SAML 时，在网关 / IdP **双栈**，别在每个微服务里手写 XML。CAS 产品常作「统一入口」，前端可同时吐 CAS / SAML / OIDC。


## 6. OpenID 2.0

**百科：** OpenID 是一个以用户为中心的数字身份识别框架，它具有开放、分散性。OpenID 的创建基于这样一个概念：我们可以通过 URI （又叫 URL 或网站地址）来认证一个网站的唯一身份，同理，我们也可以通过这种方式来作为用户的身份认证。

OpenID是一个去中心化的网上身份认证系统。对于支持OpenID的网站，用户不需要记住像用户名和密码这样的传统验证标记。取而代之的是，他们只需要预先在一个作为OpenID身份提供者（identity provider, IdP）的网站上注册。OpenID是去中心化的，任何网站都可以使用OpenID来作为用户登录的一种方式，任何网站也都可以作为OpenID身份提供者。OpenID既解决了问题而又不需要依赖于中心性的网站来确认数字身份。

OpenID的理念和CAS正好相反，CAS强调中心化，OpenID强调去中心化。OpenID协议提供了一个基本的认证机制。

OpenID身份提供者（identity provider, IdP）：何人都可以建立一个网站提供OpenID验证服务。

OpenID 客户端：就是集成了 OpenID 登录服务的应用系统。

应用系统可以是单一的身份提供者，也可以是单一的客户端，也可以既是提供者又是客户端。

OpenID的理念非常先进，他幻想着所有厂家之间都保持着足够的友好性、开放性和兼容性，大厂和小厂之间可以平等对话，大家共同构建一个无障碍的身份识别体系。你可以使用某一网站的帐号去登录另一网站，只要这些网站都是实现了OpenID的服务。这一理念对用户非常友好，但在现实世界却寸步难行，国内系统基本上看不到。

1、虽然人人都可以是身份提供者，但能够提供高质量、长期、稳定的服务必然是少数大厂。到最后所谓的去中心化，也还是会变成中心化。

2、哪个应用系统不想沉淀自己独有的用户群体呢？各厂家之间怎么可能会互相信任呢？支付宝、微信这种大佬系统上永远不会出现三方登录的入口。大家都在构建属于自己的帝国。

[OpenID Foundation](https://openid.net/)

需要强调一点，OpenID只管身份认证，不做资源授权管理。OpenID2.0使用了XML和自定义消息签名，开发人员有时很难做到这一点。

> **脉络位置：** OpenID 2.0 是 OIDC 之前的「去中心化登录」尝试；产业上已基本被 **OIDC** 取代。学习时读完本节理念与失败原因即可，协议细节见下一章 OIDC。


## 7. OAuth 2.0

> **先校正：** OAuth 2.0 是**授权**框架，让第三方在用户许可下拿到有范围、有期限的访问令牌；它本身不负责证明「你是谁」。登录身份由 OpenID Connect 补上（§8）。下面前几段保留二手综述的历史口吻，其中「用户验证」「微信登录」容易把授权写成认证；现行口径以本节补注和 RFC 6749 / RFC 9700 为准。

**百度百科：** OAuth2.0是OAuth协议的延续版本，但不向前兼容OAuth 1.0(即完全废止了OAuth1.0)。 OAuth 2.0关注客户端开发者的简易性。要么通过组织在资源拥有者和HTTP服务商之间的被批准的交互动作代表用户，要么允许第三方应用代表用户获得访问的权限。同时为Web应用，桌面应用和手机，和起居室设备提供专门的认证流程。2012年10月，OAuth 2.0协议正式发布为RFC 6749 [1] 。

OAuth（开放授权）是一个开放标准，允许用户让第三方应用访问该用户在某一网站上存储的私密的资源（如照片，视频，联系人列表），而无需将用户名和密码提供给第三方应用。OAuth允许用户提供一个令牌，而不是用户名和密码来访问他们存放在特定服务提供者的数据。每一个令牌授权一个特定的网站（例如，视频编辑网站）在特定的时段（例如，接下来的2小时内）内访问特定的资源（例如仅仅是某一相册中的视频）。这样，OAuth允许用户授权第三方网站访问他们存储在另外的服务提供者上的信息，而不需要分享他们的访问许可或他们数据的所有内容。

OAuth2.0很可能是下一代的“用户验证和授权”标准。现在百度开放平台，腾讯开放平台等大部分的开放平台都是使用的OAuth 2.0协议作为支撑。

简单说，OAuth 2 是一种授权框架，提供了一套详细的授权机制。微信登录、支付宝登录这类场景，通常是在 OAuth 授权之上再取回用户身份；单靠访问令牌，并不等于完成了认证。

一般包含这样一个过程：

- 主系统存储了所有的用户、账号、密码等敏感信息，在主系统完成登录后，允许跳转到预先和主系统对接过的第三方子系统。
- 子系统本来是没有用户、账号、密码信息的，在主系统登录跳转过来后，会通过某种约定的机制，传递一个令牌过来。
- 子系统凭借该令牌可以请求主系统，获取用户信息（一般不包含密码）。子系统一般会选择在本地再存储一份用户信息。

令牌是有时间限制的，过期后需要刷新令牌或者重新申请令牌。不同于普通的登录授权，OAuth下发的令牌一般只能访问特定的部分资源，通常是和用户信息相关的。使用OAuth2的前提是，子系统已经在主系统（即认证服务提供方）报备过，并得到了用于标记唯一系统身份的 客户端 ID（client ID）和客户端密钥（client secret）。

### 授权模式

这四种模式实现过程和使用场景都不相同，但其实都是通过使用事先约定的信息，向主系统获取一次授权的令牌，后续所有的系统交互还是基于这个令牌来操作的。子系统获得令牌后，通过接口请求到需要的信息（用户信息），之后一般还会在子系统后台完成初始化用户、权限配置、登录等隐藏操作。

### 1、授权码（Authorization Code）

该模式是使用最广，安全级别最高的模式，适用于拥有前后端的应用授权。一般讲到OAuth对接都指的是这种模式。大家日常使用最多的微信登录和支付宝登录都是基于这种模式实现的。在这个过程中，code是主系统通过redirect_uri + 参数传递给子系统的，token是子系统发起后端post请求得到的。

#### 微信登录

> 这是中国区常见的**开放平台授权码**（code → token → 调平台用户信息 API），不等于标准 OIDC。要 ID Token / Discovery，看 [OIDC 补注](#补注标准-oidc-案例企业与-saas) 或 §15。

[微信开放平台 · 网站应用微信登录](https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Wechat_Login.html)

![微信开放平台：授权码 OAuth（code → access_token）](assets/28b-identity-auth/05.png)

1. 第三方发起微信授权登录请求，微信用户允许授权第三方应用后，微信会拉起应用或重定向到第三方网站（redirect_uri），并且带上授权临时票据 code 参数；

2. 通过 code 参数加上 AppID 和AppSecret等，通过 API 换取access_token；

3. 通过access_token进行接口调用，获取用户基本数据资源或帮助用户实现基本操作。

#### 支付宝登录

> 与微信同类：开放平台授权码，有后端换 token；不要当成已学会 OIDC。

[支付宝开放平台 · 授权登录相关文档](https://opendocs.alipay.com/open/01emu5)

![支付宝：授权码换 token（alipay.system.oauth.token）](assets/28b-identity-auth/06.png)

#### 对照：GitHub OAuth（国际教材常用）

国际教程常用 **GitHub OAuth App** 讲同一条授权码链（authorize → code → access_token → API）。优点是英文文档与 RFC 用语接近；仍属「OAuth 访问用户资源」，**正式登录协议课仍以 OIDC 为准**。[GitHub · Authorizing OAuth apps](https://docs.github.com/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)

### 2、隐藏式（Implicit）

> **反例。** 下文仅帮助读懂旧系统；**新系统不要用。** SPA 请走授权码 + PKCE（或 BFF）。

适用于只有前端，没有后端的应用。

- 三方系统向主系统发起授权请求： https://xxx.com/oauth/authorize?client_id=CLIENT_ID&redirect_uri=CALLBACK_URL
- 主系统收到请求后，校验收到的 CLIENT_ID 和 CALLBACK_URL 与系统内预留的信息是否一致
- 校验通过后主系统直接重定向到redirect_uri ，将令牌作为 redirect_uri 参数，下发令牌给三方系统，隐藏了授权码这个步骤。https://CALLBACK_URL#token=ACCESS_TOKEN

这种方式把令牌直接传给前端，是很不安全的。因此，只能用于一些安全要求不高的场景，并且令牌的有效期必须非常短，通常就是会话期间（session）有效，浏览器关掉，令牌就失效了。

### 3、密码式（Resource Owner Password Credentials）

直接把用户名和密码告诉第三方系统，第三方系统拿着账号、密码、客户端 ID（client ID）来发起http请求，主系统直接返回包含令牌的JSON 数据。该模式会产生很多安全问题。用户账密多端存储，容易产生数据不一致问题，也增加了信息泄露的风险

对于受信任的系统之间，如果选用该方式对接，应尽可能走内网接口。如暴露在公网，应做好数据传输的加解密工作。

### 4、客户端凭证（Client Credentials）

客户端凭据模式主要应用于后端系统之间的通信，没有用户参与的场景。比如：某些开放平台，允许注册应用获取一些平台公共资源，比如平台的介绍信息，注册应用本身的信息，这些理论上是不需要用户进行授权的，而且也跟用户没有归属关系，这个时候就可以使用此模式。三方系统只需要携带客户端 ID（client ID）和客户端密钥（client secret）来发起http请求，主系统直接返回包含令牌的JSON 数据。

> **常见用法：** 订单服务用 `client_id` + `client_secret`（或工作负载身份）向 IdP 要 token，再调库存 API（scope 尽量小，如 `inventory.read`）。无终端用户；密钥要轮换；日志里和「用户 token」分开记。

另有 **Device Code**（RFC 8628）：CLI / 智能电视在另一台设备上确认登录。对接命令行 IdP 时再查即可，不要和 Implicit 混。

### 补注：OAuth 模式深讲——解决什么、用在哪、今日是否还能用

原文按 RFC 6749 列了四种获令牌流程，适合当**历史地图**。别死记缩写，先问人话三句：**我到底想解决啥麻烦？客户端能不能藏住密钥？今天这招还能不能用？**

#### 模式选型（决策）

```mermaid
flowchart TD
  Q1{有终端用户<br/>在浏览器/App 里操作?}
  Q1 -->|否| CC[Client Credentials<br/>机机 / 服务账号]
  Q1 -->|是| Q2{能否安全保存<br/>client_secret?}
  Q2 -->|能·有后端| AC[Authorization Code<br/>+ PKCE 默认也要]
  Q2 -->|不能·SPA/原生| PKCE[Authorization Code<br/>+ PKCE 必选]
  AC --> OIDC{需要「登录身份」?}
  PKCE --> OIDC
  OIDC -->|是| ID[叠加 OIDC<br/>要 id_token]
  OIDC -->|否| AT[只要 access_token<br/>调 API]
  X1[Implicit] -.->|已弃用| PKCE
  X2[Password] -.->|已弃用| AC
```

#### 四种模式：问题 · 场景 · 边界

| 模式 | 要解决的问题 | 典型场景 | 今日口径 | 常见坑 |
|------|--------------|----------|----------|--------|
| **Authorization Code** | 用户同意后，让应用安全拿到 token，浏览器只经短命 `code` | 网站登录、微信/支付宝开放平台、企业 OIDC | **首选**；OAuth 2.1 对授权码流**默认要求 PKCE**（公开客户端无例外） | `redirect_uri` 不精确匹配；不校验 `state` |
| **Implicit** | 当年：无后端 SPA 直接拿 token | 旧 SPA 教程 | **弃用**（OAuth 2.1 不收录） | token 进 URL fragment / 历史记录 |
| **Password** | 客户端直接拿用户账密换 token | 极老的「高度信任」一等客户端 | **弃用**；违背「不把密码交给第三方」 | 密码泄漏面扩大；难上 MFA |
| **Client Credentials** | **没有用户**，服务证明「我是谁」后调 API | 微服务 M2M、批跑、拉平台公共资源 | **常用且正确** | scope 过大；secret 进仓库；与用户 token 混用 |

#### PKCE 解决什么问题

公开客户端（SPA、移动 App）**存不住**可靠的 `client_secret`。攻击者若截获授权码，本可直接去 token 端点兑换。

**PKCE：** 客户端先有随机 `code_verifier` → 授权请求只带摘要 `code_challenge`（推荐 S256）→ 换 token 时再交 `code_verifier`。没有 verifier 就兑不成。读作 “pixy”（RFC 7636）。[OAuth 2.1](https://oauth.net/2.1/) 把 PKCE 定为授权码流常态；`plain` 变换在 2.1 中禁止。

#### OAuth 与「登录」、与 SSO

| 说法 | 更准确 |
|------|--------|
| 「上了 OAuth 就是 SSO」 | OAuth 交付的是 **access token（授权）**；跨系统免登要看是否统一 IdP + 会话/联邦 |
| 「OAuth 登录」 | 口语常见；标准写法是 **OIDC 登录**（同一授权码流上再拿 **ID Token**） |
| 微信/支付宝「授权登录」 | 多为平台 OAuth 变体：code → token → **平台用户信息 API**；不一定给你标准 ID Token |

纯 OAuth：**可以访问资源，但不保证你有可校验的「用户身份声明」**。要标准身份声明 → §8 OIDC 与 §9 JWT 补注。

### OAuth 与 SSO

OAuth2的实现到底是不是单点登录呢，这个问题答案是比较模糊的，简单地说是或者不是回答都不够准确。但目前我们一般讲到OAuth2，都会比较普遍的认为他是属于单点登录的。

OAuth侧重于解决主服务集群与另外一个不属于互相信任的应用群（通常由另一个公司提供的服务），第三方系统间的认证问题。通常各系统不在同一个域下，也不要求在同一个部署资源池内，只要求三方系统和认证系统公网相通即可。

而一般讲到的单点登录更注重于服务端和接入的客户端都在一个互相信任的应用群内（通常是同一个公司提供的不同子系统），各个子系统的用户属于单点登录服务端的官方用户，系统大多在同一个域下且内网相同。

> **补注（人话划界）：**  
> - **SSO：** 「我公司十个系统，别让我输十次密码。」  
> - **OAuth：** 「我想让打印小程序读我的云盘相册，但绝不把云盘密码给它。」  
> - 两件事能做在同一套 IdP 上（OIDC 既登录又发 access token），但**不是同一个问题**。口语把「用微信登录」也叫 SSO，概念才显得糊。

## 8. OpenID Connect

OpenID Connect (OIDC) 是第三代OpenID技术，扩展了 OAuth 2.0 授权协议，在OAuth2.0上构建了身份层，使其可用作身份验证协议。 OIDC 通过一个称作 “ID 令牌” 的安全令牌在支持 OAuth 的应用程序之间启用单点登录 (SSO)。

OpenID（认证）+ OAuth 2.0（授权）= OpenID Connect（认证+授权）。

使用标准的JWT令牌，REST/JSON消息流，允许开发人员跨网站和应用程序验证其用户，而无需拥有和管理密码。OpenID Connect的设计支持web程序、本地应用程序和移动应用程序。

[OpenID Foundation · Certified Developer Tools](https://openid.net/certified-open-id-developer-tools/)

完整的协议包含以下部分，其中Core是最小核心：

![OpenID Connect 规范族：Core 建在 OAuth / JWT 之上](assets/28b-identity-auth/12.png)

> 官方结构图（2014）：Minimal=Core；下垫 OAuth 2.0 与 JWT/JWS/JWE——直接对应「OIDC ⊃ OAuth，JWT 是编码」。

OpenID Connect Core 1.0规范定义了核心OpenID Connect功能：基于OAuth 2.0构建的身份验证，以及使用声明来传递有关最终用户的信息。它还描述了使用OpenID Connect时的安全和隐私注意事项。 核心步骤：

![OIDC 抽象流程：RP ↔ 用户 ↔ OP（含 UserInfo）](assets/28b-identity-auth/13.png)

1、RP（接入的客户端 Relying Party）向OP（认证服务提供端 OpenID Provider）发送请求。

2、OP验证用户并获得授权。

3、OP使用ID令牌和访问令牌进行响应。

4、RP可以向UserInfo端点发送带有访问令牌的请求。

5、UserInfo端点返回有关最终用户的声明。

OpenID Connect 对 OAuth 2.0 进行的主要扩展是 ID 令牌数据结构（JWT）。以下为一个例子（注释标明必需字段；原文以标红提示必需）：

```jsonc
{
  "iss": "https://server.example.com", // 颁发者（必需）
  "sub": "24400320",                   // 主体唯一标识（必需）
  "aud": "s6BhdRkqt3",                 // 受众 = client_id（必需）
  "exp": 1311281970,                   // 过期时间（必需）
  "iat": 1311280970,                   // 签发时间（必需）
  "nonce": "n-0S6_WzA2Mj",             // 防重放（授权码流建议）
  "auth_time": 1311280969,
  "acr": "urn:mace:incommon:iap:silver"
}
```

阿里的OIDC：[阿里云 · OIDC API](https://help.aliyun.com/zh/idaas/eiam/developer-reference/api-eiam-developerapi-2022-02-25-dir-oidc-api/)

微软的OIDC：

[Microsoft Learn · 标识平台上的 OIDC](https://learn.microsoft.com/zh-cn/entra/identity-platform/v2-protocols-oidc)

终端产品里常见的「用 Google / Apple / Facebook 继续」即联邦登录入口（底层多为 OAuth，Google/Apple 等常同时给 OIDC）：

![TikTok 登录页的社交登录入口示例](assets/28b-identity-auth/14.png)

> 这是 **RP 侧 UI**，不是 OIDC 报文图。Facebook/Twitter 按钮常见为 OAuth；Google/Apple 更接近标准 OIDC。标准协议步骤见上图 13 与下文补注时序。

### 补注：标准 OIDC 案例（企业与 SaaS）

微信 / 支付宝适合练「开放平台授权码手感」；**学标准身份栈请以本案例为主**（与 Microsoft / Okta / Keycloak 文档同构）。

**它解决什么（人话）：** 员工点开公司后台 → 跳到公司统一登录页（可 MFA）→ 回来时，应用既知道「你是谁」（ID Token），又拿到「能调哪些 API」的通行证（access token）。前端不需要、也不该塞 `client_secret`。

```mermaid
sequenceDiagram
  actor U as 浏览器
  participant App as SPA/BFF
  participant OP as OP(Entra/Keycloak/…)
  U->>App: 1. 打开受保护页
  App->>U: 2. 302 → /authorize + PKCE + state/nonce
  U->>OP: 打开授权/登录页
  OP->>U: 3. 登录（可 MFA）
  OP->>U: 4. 302 redirect?code=
  U->>App: 带 code 回到应用
  App->>OP: 5. POST /token (code+verifier)
  OP->>App: id_token + access_token
  App->>App: 6. 验签 id_token
  App->>App: 7. 用 access_token 调 API
```

| 步骤要点 | 为何比「只调微信 userinfo」更适合作教材 |
|----------|----------------------------------------|
| 发现文档 `/.well-known/openid-configuration` | 标准端点，不绑死某一厂商路径 |
| **ID Token**（JWT） | 直接回答「谁登录了」；claim 可对照 RFC / OIDC Core |
| **PKCE** | 覆盖 SPA / 移动公开客户端，对齐 OAuth 2.1 |
| 可选 UserInfo | 与 ID Token 声明对照，理解「认证结果 vs 用户资料」 |

**动手：**  
1. **Keycloak（自建）：** Realm → Client → 授权码 + PKCE，见 [§13](#13-keycloak)。  
2. **Entra（云）：** App registration → MSAL / 授权码 + PKCE；读懂 Portal 级 Authorize URL 见 [§15.2](#152-microsoftentra-id--microsoft-365-认证)。  
两端都用 [jwt.io](https://jwt.io/) 或库解析 `id_token` 的 `iss` / `sub` / `aud` / `exp`。


## 9. JWT

Json web token (JWT)，是为了在网络应用环境间传递声明而执行的一种基于 JSON 的开放标准（RFC 7519）。该 token 被设计为紧凑且安全的，特别适用于分布式站点的单点登录（SSO）场景。JWT的声明一般被用来在身份提供者和服务提供者间传递被认证的用户身份信息，以便于从资源服务器获取资源，也可以增加一些额外的其它业务逻辑所必须的声明信息，该token也可直接被用于认证，也可被加密。

简单地说JWT是一种token的生成规则，这个token包含了部分用户信息，同时带有自签名和过期时间。自签名可以防止信息篡改，过期时间可以控制token有效期。这和OAuth完全是两个概念的东西，没有可比性。

一串完整的JWT由三段落组成，每个段落用英文句号（`.`）连接，它们分别是：头部（Header）、负载（Payload）、签名（Signature），所以JWT内容格式是这样的：AAA.BBB.CCC。

其中Header和Payload是用base64UrlEncode编码的，一般如果未做额外加密，是可以直接通过base64解码后阅读内容的。Signature是以Header和Payload为基础，使用密钥（仅服务器知道，绝对不可泄漏）通过加密算法（具体哪种算法在header中会写明）计算得出。因此jwt token一旦颁发，Signature便是固定值。token内的任何信息被修改，都会导致Signature的不一致，确保了token无法被伪造和修改。

```text
Signature = HmacSHA256(base64UrlEncode(header) + "." + base64UrlEncode(payload),secret)
```

以下是一段示例jwt，密钥是：admin123456

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjpbeyJuYW1lIjoi5byg5LiJIn0seyJhZ2UiOiIxOCJ9XSwiaWF0IjoxNjY3OTk1MDQ1LCJleHAiOjE2Njc5MjMxOTksImF1ZCI6IiIsImlzcyI6IiIsInN1YiI6IiJ9.8AV7MJplq_jHt3juYE5v4yzAJJm6zJ7QB7qxgqo637E
```

**Header**

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
```

base64 解码后：

```json
{"alg":"HS256","typ":"JWT"}
```

**Payload**

```text
eyJkYXRhIjpbeyJuYW1lIjoi5byg5LiJIn0seyJhZ2UiOiIxOCJ9XSwiaWF0IjoxNjY3OTk1MDQ1LCJleHAiOjE2Njc5MjMxOTksImF1ZCI6IiIsImlzcyI6IiIsInN1YiI6IiJ9
```

base64 解码后：

```json
{"data":[{"name":"张三"},{"age":"18"}],"iat":1667995045,"exp":1667923199,"aud":"","iss":"","sub":""}
```

工具网站

[ToolTT · JWT 在线编码](https://tooltt.com/jwt-encode/)

[ToolTT · Base64 编解码](https://tooltt.com/base64/)

> **勘误（示例 JWT）：** 上面这段教学样例里 `exp`（1667923199）**早于** `iat`（1667995045），按标准应判为**已过期/非法**。只用来看三段式结构即可；生产校验必须以 `exp`/`nbf` 为准，claim 也更常见 `sub`/`iss`/`aud`，而不是随意的 `data` 数组。HS256 共享密钥适合演示；OIDC 生产更常见 **RS256/ES256 + JWKS**。

**分布式系统下的去中心化认证**

Cookie 和 Session、Cookie 和 Redis 都要服务端记「谁已登录」。有没有办法主要靠请求里的令牌认出用户？常见答案是 JWT。下图是原文配图：

![JWT + Redis 跨服务校验示意](assets/28b-identity-auth/07.png)

> **配图说明：** 图题若叫「纯无状态」并不准确。图里 Server A 发 JWT 后写入 **Redis**，Server B 还要问 Redis「票还在不在」——这是 **JWT + 集中存储**（便于注销/黑名单），不是「只靠本地验签、服务端零存储」的纯无状态。纯无状态：只验签 + 查 `exp`；要立刻作废，才需要 Redis/黑名单/短寿命+刷新，如图所示。

### 补注：Access · ID · Refresh——各解决什么问题

原文把 JWT **结构**讲清了。人话版：登录成功后，你口袋里可能有三张条子——**身份证（ID Token）**、**门禁卡（Access Token）**、**换卡凭证（Refresh Token）**。别拿身份证去刷大门禁，也别把门禁卡当成户口本。

```mermaid
flowchart LR
  Login[用户登录完成] --> ID[ID Token<br/>给 RP：你是谁]
  Login --> AT[Access Token<br/>给 API：你能调什么]
  AT --> API[Resource Server]
  RT[Refresh Token<br/>换新的 AT/ID] -.->|过期后| AT
```

| 令牌 | 解决什么问题 | 谁读它 | 常见形态 | 不要用来… |
|------|--------------|--------|----------|-----------|
| **ID Token** | 向**客户端**断言身份（`sub`、何时认证） | RP / SPA 后端 | **几乎总是 JWT** | 直接当 API 的 Bearer 调业务接口 |
| **Access Token** | 向**资源服务器**证明授权范围 | API 网关 / 服务 | JWT 或不透明引用 | 当完整用户资料库（应用短寿命 + scope） |
| **Refresh Token** | access 过期后**无打扰用户**续期 | 仅令牌端点 | 多不透明、可撤销 | 放 localStorage 裸奔；发给不可信前端 |

**校验清单（最小集）：** ① JWKS/密钥验签，禁 `alg=none` ② `exp`（留 clock skew）③ `iss` 信任域、`aud` 含本客户端或本 API ④ OIDC 核 `nonce`；授权码流核 `state` + PKCE ⑤ Base64 ≠ 加密，敏感数据不要只靠 payload「藏」。

**无状态 vs 可撤销：** 自包含 JWT access 难「立刻作废」→ 短过期 + refresh 轮换，或黑名单/版本号（原文 Redis），或改不透明 token + 内省；进阶还有 DPoP / mTLS 发送方约束。

**Keycloak：** 业务 API 验 Keycloak 签发的 access token（`iss` → `/realms/{realm}`）；角色默认在 `realm_access` / `resource_access`（官方 Role mappings）。见 [§13.5](#135-token-中的角色映射)、接 Entra 见 [§13.6](#136-对接-microsoft-entra-id--microsoft-365)。


## 10. SCIM

SCIM (System for Cross-domain Identity Management)跨域身份管理，主要用于多租户的云应用身份管理。

SCIM 是一种用户和组管理的新兴标准，通常用于替代传统 LDAP 协议。 SCIM 提供了 HTTP REST、跨企业和云应用程序部署所需的灵活性。 由于许多云服务不会提供 LDAP 接口，因此您可以使用与底层协议不同的 SCIM。

[SCIM: System for Cross-domain Identity Management](https://simplecloud.info/)

SCIM 2.0建立在一个对象模型上，所有SCIM对象都继承Resource，它有id、externalId和meta属性，RFC7643定义了扩展公共属性的User、Group 和 EnterpriseUser。

![SCIM 资源模型：Resource → User / Group，User → EnterpriseUser](assets/28b-identity-auth/16.png)

对资源的操作，SCIM提供了一套REST API，包含丰富但简单的操作集，支持从修改特定用户的特定属性到进行批量更新的所有内容。

| 操作 | 方法 | 路径 |
|------|------|------|
| Create | `POST` | `https://example.com/{v}/{resource}` |
| Read | `GET` | `https://example.com/{v}/{resource}/{id}` |
| Replace | `PUT` | `https://example.com/{v}/{resource}/{id}` |
| Delete | `DELETE` | `https://example.com/{v}/{resource}/{id}` |
| Update | `PATCH` | `https://example.com/{v}/{resource}/{id}` |
| Search | `GET` | `https://example.com/{v}/{resource}?filter={attribute}{op}{value}&sortBy={attributeName}&sortOrder={ascending\|descending}` |
| Bulk | `POST` | `https://example.com/{v}/Bulk` |

### 补注：SCIM 解决什么问题

**痛点：** 员工入职要在 Slack、邮箱、十几个 SaaS 各开一遍号；离职人还在——这是**账号生命周期**问题，不是「再做一个登录页」能解决的。

**做法：** IdP / IDaaS 当主控，用 SCIM REST 把 User/Group **推（或拉）**到下游应用；停用账号一并同步。

```mermaid
flowchart LR
  HR[HR / AD] --> IdP[企业 IdP]
  IdP -->|SCIM POST/PATCH/DELETE| SaaS1[Slack / 业务 SaaS]
  IdP -->|SCIM| SaaS2[邮箱 / CRM]
```

| 与 LDAP | 差异 |
|---------|------|
| LDAP | 应用**连进来查**目录；很多云 SaaS 不开放 LDAP |
| SCIM | 身份平台**推出去写**用户；专为跨域云应用设计 |

> **口径纠正：** 原文写 SCIM「通常用于替代传统 LDAP」——产业里更准确的说法是 **互补**：AD/LDAP 仍常是员工真相源；SCIM 负责把账号**同步进**没有 LDAP 口的 SaaS。不是「上了 SCIM 就拆掉 AD」。

学完 LDAP「目录底」后，把 SCIM 当作云时代的**供给合同**；与 OAuth/OIDC（运行时访问）正交——一个管「花名册里有没有这个人」，一个管「这个人此刻能不能进系统」。


## 11. RBAC

RBAC是Role-Based Access Control的缩写，含义为基于角色的访问控制模型，此模型是20世纪90年代在美国第十五届全国计算机安全大会上提出的，后逐步被业界广泛使用，至2004年形成了ANSI/INCITS标准。时至今日，RBAC访问控制模型已经渗入IT领域的多个方面，有传统技术方面的操作系统、数据库、中间件Web服务器，有新兴技术方面的Kubernetes、Puppet、OpenStack等。RBAC访问控制模型能得到如此丰富而广泛的使用，得益于它基于用户与角色关系分配权限进行访问控制的核心理念。

### 模型

一家企业或组织中存在着多个不同的角色，不同的角色做着不同的事情。RBAC模型的核心理念是，为企业或组织创建多个角色，每一个角色分配特定的权限，再给企业中的成员分配特定的角色。通过管理成员角色的方式来管理权限，大大简化了操作的难度。

在RBAC模型中，定义了三条主要规则，其基本含义如下：

- **角色分配：** 是指只有为某个用户（用户是指真实自然人或应用程序）分配了该角色后，才具有该角色对应的权限。
- **角色授权：** 对应于安全设计原则中的最小特权原则，即用户被授予某个角色之后，仅能完成所授予权限内的活动。
- **权限授权：** 是指仅当某个角色被授予权限后，该角色被分配的用户才具有此角色所授予的权限。

这三条规则之间，构成了一个用户→角色→权限的关系链，这个链上的任何一个环节出了问题，均无法完成正确的授权访问，这是 RBAC 模型的核心授权思路。用户、角色、权限是多对多；先看简图，再看带「分配 / 授权」关系的 E-R：

![RBAC 用户—角色—权限（多对多）](assets/28b-identity-auth/18.png)

![RBAC 角色分配与角色授权（E-R）](assets/28b-identity-auth/19.png)

**为了满足业务发展的需求，RBAC模型在上述核心授权思路上做了相应的拓展，被称为RBAC1、RBAC2、RBAC3。**

- RBAC1模型主要增加了角色继承的概念，很多业务场景中，角色存在上下级关系。比如银行业务中省行的行长和地市分行的行长之间的关系、大型集团公司业务中大区经理和片区经理之间的关系；
- RBAC2模型主要增加了责任分离关系，面向授权访问添加了诸多约束，这也是为了满足业务的需要。比如在企业内部，出纳和会计是两个不同的角色，这两个角色如果由一个人来担任，则可能会出现资金流失而无人知晓的情况，所以在RBAC模型实现时，通过授权约束，限制同一个人被授予出纳和会计这两个角色，以规避风险；
- RBAC3模型是RBAC1和RBAC2的组合，既添加了角色继承，又有访问控制约束，以满足更加复杂的业务需求。

在实际的互联网应用中，大多数场景下RBAC3能满足业务需求，但随着近些年数据安全监管和业务风控的需要，很多企业在RBAC3的基础上做了进一步的延伸。

### 功能权限与数据权限

在调用API的可视化组件中，最常见的是前端Web页面。通常来说，一个前端Web页面包含以下元素。

- **模块：** 是指多个业务功能相近的功能组合，比如用户管理模块中有用户注册、用户信息修改、用户注销、用户锁定等。
- **菜单：** 通常对应某个具体的业务功能页面，有上级菜单和子菜单的区别。
- **按钮：** 是指页面上的操作按钮，比如新增按钮、修改按钮、删除按钮等。
- **链接：** 页面主体部分显示的除按钮外需要进行访问控制的超链接。
- **数据：** 页面显示的业务数据、资源、文件等。

Web 应用程序通过以上元素的不同组合，融合不同的业务流程，完成所支撑的业务功能，这里离不开授权与访问控制。

- 一个模块，可能员工A具有操作权限，而员工B不具有操作权限；
- 一个菜单，员工A具有部分上级菜单的操作权限，而员工B可能具有所有子菜单的权限；
- 一个页面上的多个按钮，可能员工A具有新增权限，而员工B具有审计和查询权限；
- 同一个页面上的链接，当员工A和员工B打开时，显示的数据是完全不一样的，比如员工A显示的是北京地区的数据，而员工B显示的却是上海地区的数据。

这些场景的授权与访问控制过程在RBAC3模型都有着对应的解决方案。

工程上常在 RBAC 之上把「权限」拆成 **功能权限**（菜单 / 按钮 / 链接）和 **数据权限**（维度 + 范围）。下图即该拆分（此前若有配图写成「RBAC3 概念模型」但未画出数据维，以本图为准）：

![功能权限与数据权限拆分](assets/28b-identity-auth/20.png)

功能权限主要对应于功能菜单，通过分配功能菜单，再由菜单去关联其中的按钮和链接；而数据权限是通过数据维度去控制，先分配数据维度，再关联数据维度所分配的数据范围。在实际业务中，经常会遇到这样的场景，比如某个银行柜员角色只能看到它所在地区的、部分渠道的信息，假设地区是北京，渠道是电话客服和在线客服，那么此处的数据权限包含两个维度，一个是地区，一个是渠道；地区的数据范围是北京市所有网点，渠道的范围是电话客服和在线客服接入的业务。这就是数据维度和数据范围对于访问控制的作用。对于非用户参与的API接口的访问也是如此，通过功能级权限可以限制API的调用和访问，通过数据级权限控制可以防止过度的接口数据响应。

当然在实际的业务中，数据库建模往往更为复杂。比如通过角色对象中父子ID的关联，构建上下级角色关系；通过权限组，构建组内多个权限之间的互斥、依赖、包含等关系；定义按钮实体为枚举类型，减少冗余的关联关系数据等，这都是要系统设计人员根据实际业务情况去考量的。

### 补注：RBAC 解决什么——和 OAuth scope 怎么叠

**痛点：** 人一多，不能给每个人直接勾权限；也不能「登录成功 = 全能管理员」。

**RBAC 回答：** 人 → 角色 → 权限（菜单/按钮/API/数据范围）。与 OAuth 的关系：

| 层 | 典型产物 | 例子 |
|----|----------|------|
| OAuth / OIDC | access token 上的 **scope / 角色 claim** | `orders:read`、`role:cashier` |
| 应用内 RBAC | 用 claim 或本地角色表做**细粒度**判定 | 柜员只能看本网点订单 |

```mermaid
flowchart LR
  T[Access Token<br/>粗粒度 scope] --> GW[API 网关]
  GW --> APP[业务服务]
  APP --> RBAC[RBAC/ABAC<br/>细粒度：角色·数据范围]
```

**何时不够：** 权限取决于资源属性（密级、部门、协作关系）→ 考虑 **ABAC / ReBAC**（§14.2）。互斥角色（出纳≠会计）是 RBAC2/3 的约束，别只建「大而全超级角色」。

**Keycloak：** realm role ≈ 人格，client role ≈ API 权限点；先从 JWT claim 做 RBAC，再考虑 Authorization Services。见 [§13.5](#135-token-中的角色映射)。


## 12. IAM 与 IDaaS

IAM（Identity and Access Management 的缩写），身份识别与访问管理（又称4A）。具有单点登录、强大的认证管理、基于策略的集中式授权和审计、动态授权、企业可管理性等功能。

**4A是指：**认证Authentication、授权Authorization、账号Account、审计Audit，中文名称为统一安全管理平台解决方案。即将身份认证、授权、记账和审计定义为网络安全的四大组成部分，从而确立了身份认证在整个网络安全系统中的地位与作用。

> **勘误：** 上一句里的「记账」容易和 AAA 里的 Accounting 搅在一起。国内 **4A 的第三个 A 是 Account（账号 / 生命周期）**，不是计费记账。后文与 §0.1 一律按「账号」理解。

![IAM 能力拼图示意（认证 / 授权 / 用户与存储）](assets/28b-identity-auth/17.png)

> 英文资料里的 IAM 切分（Authentication / Authorization / User Management / Storage），与国内 **4A** 用语不完全一一对应；图中把 SSO 放在 Authorization 一侧，教学上更宜把 SSO 看作**认证入口与会话**问题。4A 口径见 §0.1。

### IDaaS

IDaaS 的全称是 Identity as a Service，身份即服务，是一种构架在云上的身份服务。IDaaS 是云化的身份和访问管理（IAM），IDaaS = SaaS + IAM

> **人话：** IAM 是「把认证、授权、开销户、审计凑成一套可运营能力」；IDaaS 就是这套能力别自己机房硬扛，向云厂商按订阅买（Entra、Okta、阿里云 IDaaS…）。买的是**托管 IdP + 治理**，不是又一个业务数据库。

阿里的：

[阿里云 · 什么是 IDaaS](https://help.aliyun.com/zh/idaas/eiam/product-overview/what-is-idaas)

腾讯的：

[腾讯云 · 账号连接器（TCID）](https://cloud.tencent.com/product/tcid)

### 开源与产品形态

IAM（身份与访问管理，Identity and Access Management）是一种框架，用于确保在企业或组织中，正确的用户能够访问相应的资源。这种框架有助于提高安全性并降低风险。IAM涉及用户身份验证、授权、角色和权限管理等方面。

IAM主要分为以下几种类型：

- 身份管理（Identity Management）：负责创建、维护和删除用户帐户和属性。
- 认证（Authentication）：确认用户身份的过程，通常通过用户名和密码、多因素身份验证或单点登录（SSO）等方式实现。
- 授权（Authorization）：确定经过认证的用户可以访问哪些资源以及他们可以执行哪些操作。
- 角色管理（Role Management）：通过将权限分配给特定角色，然后将角色分配给用户，简化授权过程。
- 审计与合规（Audit and Compliance）：监控和记录用户对资源的访问，以确保合规性和安全性。

### 有哪些知名的开源IAM？

有一些知名的开源IAM解决方案，包括：

- **Keycloak（由Red Hat支持）：**一个提供单点登录、身份管理和访问管理的解决方案。支持多种身份验证协议，如OpenID Connect、OAuth 2.0和SAML。
- **WSO2 Identity Server：**一个提供身份验证和授权服务的平台，支持多种认证协议和标准，如OAuth 2.0、OpenID Connect、SAML和WS-Federation。
- **FreeIPA：**一个基于LDAP和Kerberos的集成身份认证和授权解决方案，适用于Linux/Unix环境。
- **Gluu Server：**一个基于OpenID Connect、UMA和SAML的开源身份和访问管理解决方案，支持多种认证和授权协议。

## 13. Keycloak

[Keycloak](https://www.keycloak.org/) 是开源 **单点登录 / IAM** 服务器：用 **OpenID Connect、OAuth 2.0、SAML** 保护 Web 与 REST 应用；可联邦 LDAP/AD；可把认证委托给外部 IdP（Identity Brokering）或社交登录。当前发行版基于 **Quarkus** 运行。权威文档：

- [Documentation 总览](https://www.keycloak.org/documentation)
- [Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/)（概念、Realm、Client、Brokering、角色）
- [Securing apps · OIDC](https://www.keycloak.org/securing-apps/oidc-layers)（应用对接端点）
- [Authorization Services](https://www.keycloak.org/docs/latest/authorization_services/)（细粒度授权，可选）

官方功能摘要（Server Admin · Features）：浏览器 SSO / 单点登出；OIDC / OAuth 2.0 / SAML；**Identity Brokering**；Social Login；**User Federation**（LDAP/AD）；Admin / Account Console；主题；灵活认证（含 passkey、口令、证书、step-up）；双因素（passkey、恢复码、TOTP/HOTP）；Token / Protocol mappers；SPI 扩展等。

> 产品形态：Keycloak 是**独立认证服务器**。应用把浏览器重定向到 Keycloak；应用**看不到用户密码**，只拿到经签名的 identity / access token（或 SAML assertion）。见 Server Admin · *Basic Keycloak operations*。

### 13.1 核心概念（官方术语）

下列定义摘自 Server Admin · *Core concepts and terms*（表述压缩，含义以官网为准）：

| 术语 | 官方含义 |
|------|----------|
| **Realm** | 管理一组用户、凭证、角色、组的隔离空间；用户登录到某个 realm |
| **User** | 可登录主体；可有属性、组、角色 |
| **Credentials** | 用于验证身份的数据（密码、OTP、证书等） |
| **Role** | 用户类别（如 `admin`、`employee`）；应用常按角色授权 |
| **User role mapping** | 用户与角色的绑定；可写入 token |
| **Composite role** | 可包含其他角色的复合角色 |
| **Group** | 用户集合；可挂属性与角色，成员继承 |
| **Client** | 请求 Keycloak 认证用户的实体（多数是应用/服务）；也可只为了拿 token 调其他服务 |
| **Client role** | 某 Client 自己的角色命名空间 |
| **Client scope** | 可复用的 protocol mapper / role scope 配置；也可配合 `scope` 参数 |
| **Protocol mapper** | 定制写入 OIDC token / SAML assertion 的声明 |
| **Identity token / Access token** | OIDC 身份令牌 / 访问令牌 |
| **Service account** | 每个 Client 内置的服务账号，可拿专属 access token（Client Credentials） |
| **Direct grant** | 客户端用 REST 直接代用户换 token（即密码模式类能力） |
| **User federation provider** | 对接外部用户库（LDAP/AD），校验凭证并拉取身份 |
| **Identity provider (IDP)** | 能认证用户的服务；Keycloak 自身也是 IdP |
| **Identity provider federation / Brokering** | 把认证委托给外部 OIDC/SAML IdP 或社交登录 |
| **Identity provider mapper** | 把上游 token/断言映射到本地用户属性、角色等 |

**OIDC Client 能力开关（Admin Console · Capability Config，官方说明摘要）：**

| 控制台项 | 含义 |
|----------|------|
| **Client authentication ON** | Confidential client（服务端可保管 secret） |
| **Client authentication OFF** | Public client（SPA 等；靠精确 redirect URI，勿塞 secret） |
| **Standard Flow** | 允许 Authorization Code Flow |
| **Direct Access Grants** | 允许 Direct Access Grants（密码类直授） |
| **Implicit Flow** | 允许 Implicit（现代应用勿开） |
| **Service account roles** | 允许 Client Credentials Grant |
| **PKCE method** | 要求的 PKCE 挑战方法（防授权码被截获后换票） |
| **Valid Redirect URIs** | 回调白名单；生产勿用任意 `*` |

### 13.2 Identity Brokering

官方定位：用户不必把凭证交给某个业务 realm 本地库；Keycloak 展示已配置的外部 IdP，用户在上游认证后，Keycloak **导入/链接用户**，并**签发自己的 token** 给业务 Client。业务 Client 只需信任 Keycloak，不必理解上游协议细节。见 Server Admin · *Identity brokering* / Red Hat 文档 *Integrating identity providers*。

**官方描述的主流程（压缩）：**

1. 未认证用户访问受保护资源。  
2. Client 把用户重定向到 Keycloak。  
3. Keycloak 登录页列出已配置 IdP（或默认 IdP / `kc_idp_hint`）。  
4. 用户选择 IdP → Keycloak 向该 IdP 发起认证并重定向。  
5. 用户在上游完成认证（含上游 MFA）。  
6. 上游带着认证响应回到 Keycloak；Keycloak 校验后做 **identity federation**（无则建用户）或 **account linking**。  
7. Keycloak 完成本地认证会话，向 Client **签发 Keycloak 自己的 token**。  
8. Client 用该 token 访问资源。

```mermaid
sequenceDiagram
  actor U as User
  participant App as Client (RP)
  participant KC as Keycloak
  participant IdP as External IdP
  U->>App: 访问受保护资源
  App->>KC: 重定向认证
  KC->>U: 选择 Identity Provider
  U->>IdP: 上游登录（可含 MFA）
  IdP->>KC: 认证响应 / token
  KC->>KC: 校验 · 导入或链接用户 · 映射
  KC->>App: 签发 Keycloak token
```

两种接外部目录/身份的官方能力（勿混用概念）：

| 能力 | 用途 |
|------|------|
| **Identity Brokering** | 认证发生在外部 OIDC/SAML/社交 IdP；Keycloak 当中间 IdP |
| **User Federation** | Keycloak 直连 LDAP/AD 等用户存储校验账密、同步用户 |

行业常见落地（自研多系统 + 公司已用 Microsoft 365）：业务 Client → Keycloak（Broker）→ **Microsoft Entra ID**；Outlook/Teams 仍直连 Entra，不经 Keycloak。步骤见 [§13.6](#136-对接-microsoft-entra-id--microsoft-365)；微软侧认证见 [§15.2](#152-microsoftentra-id--microsoft-365-认证)。

### 13.3 OIDC 端点

应用对接时优先拉 Discovery（[Securing apps · OIDC](https://www.keycloak.org/securing-apps/oidc-layers)）：

```text
{base}/realms/{realm-name}/.well-known/openid-configuration
```

相对路径（`{realm-name}` 换成 realm；根为 Keycloak 对外 base URL）：

| 端点 | 路径 | 用途 |
|------|------|------|
| Authorization | `/realms/{realm-name}/protocol/openid-connect/auth` | 浏览器认证 / 授权码 |
| Token | `/realms/{realm-name}/protocol/openid-connect/token` | code 换 token、刷新、Client Credentials 等 |
| UserInfo | `/realms/{realm-name}/protocol/openid-connect/userinfo` | 用户声明（Bearer） |
| Logout | `/realms/{realm-name}/protocol/openid-connect/logout` | 登出 |
| Certs (JWKS) | `/realms/{realm-name}/protocol/openid-connect/certs` | 验签公钥 |
| Revoke | `/realms/{realm-name}/protocol/openid-connect/revoke` | RFC 7009 撤销 |
| Introspection | `/realms/{realm-name}/protocol/openid-connect/token/introspect` | 令牌自省（机密客户端） |

Server Admin 还列出 Device、CIBA、backchannel-logout 等扩展端点，按需查同一章 *Keycloak server OIDC URI endpoints*。

### 13.4 创建与配置 OIDC Client

官方步骤（Server Admin · *Creating an OpenID Connect client*）：

1. **Clients** → **Create client** → Client type = OpenID Connect。  
2. 填写 **Client ID** → Save。  
3. **Settings**：配置 **Valid Redirect URIs**（必填；生产用精确 URI）、Web Origins（CORS）等。  
4. **Capability Config**：按客户端类型打开 Standard Flow；Public 客户端关 Client authentication，并配置 **PKCE**；机密后端可开 Client authentication；机机开 **Service account roles**。  
5. 浏览器授权码示例：

```text
https://keycloak.example.com/realms/acme/protocol/openid-connect/auth
  ?client_id=erp-spa
  &response_type=code
  &scope=openid profile email
  &redirect_uri=https%3A%2F%2Ferp.example.com%2Fcallback
  &state=...
  &nonce=...
  &code_challenge=...
  &code_challenge_method=S256
```

6. 回调 `code` → `POST .../token`（`grant_type=authorization_code`，Public 客户端带 `code_verifier`）。  
7. 用 realm JWKS 校验 token；API 资源服务器校验 **access token**（见 §9）。

库与适配说明见 [Securing applications](https://www.keycloak.org/guides#securing-applications-and-services)。

### 13.5 Token 中的角色映射

Server Admin · *Role mappings in the token*：

- 默认 **Realm roles** → access token 的 `realm_access`。  
- 默认 **Client roles** → `resource_access`。  
- 实际进入 token 的角色 = **用户已有角色** ∩ **该 Client 的 role scope mappings**。  
- 用户若属某些 **Group**，组上角色一并生效；**Composite role** 在 token 中展开为子角色列表。  
- 内置 client scope **`roles`**（realm 默认 client scope）含 protocol mapper：`realm roles`、`client roles`、`audience resolve`。默认角色写入 **access token**（及 introspection）；ID Token 是否带角色可在 mapper 中改。

官网示例形态：

```json
{
  "realm_access": {
    "roles": ["role1", "role2"]
  },
  "resource_access": {
    "target-client1": {
      "roles": ["target-client1-role"]
    },
    "account": {
      "roles": ["manage-account", "manage-account-links"]
    }
  }
}
```

业务 RBAC：验签后读上述 claim（或你们用 Protocol mapper 改过的 claim 名）。需要 Keycloak 侧资源/策略引擎时再启用 [Authorization Services](https://www.keycloak.org/docs/latest/authorization_services/)，与「先吃透 token 角色」是两条路径。

### 13.6 对接 Microsoft Entra ID / Microsoft 365

目标：员工用公司 Microsoft 工作账号登录自研应用；**认证在 Entra**（可含 Microsoft Authenticator MFA，见 §15.2）；**业务只验证 Keycloak 签发的 token**。

Keycloak 侧有两条官方入口，企业接 Entra 时都常见：

| 方式 | 官方入口 | 说明 |
|------|----------|------|
| **Microsoft** 社交/微软提供者 | Identity Providers → **Microsoft** | 按文档在 Azure **App registrations** 登记 Redirect URI，回填 Client ID / Secret。[Server Admin · Microsoft](https://www.keycloak.org/docs/latest/server_admin/#microsoft) |
| **OpenID Connect v1.0** | Identity Providers → **OpenID Connect v1.0** | 通用 OIDC Broker；可填 Discovery / Authorization / Token / JWKS 等。接 Entra 时 Discovery 常用：`https://login.microsoftonline.com/{tenant}/v2.0/.well-known/openid-configuration` |

**Redirect URI 形态（Brokering）：**

```text
https://{keycloak-host}/realms/{realm}/broker/{alias}/endpoint
```

`{alias}` 为 IdP 别名；以 Admin Console 该 IdP 页顶部显示的 Redirect URI 为准（先建 IdP 再复制到 Entra）。

**Entra（Azure）侧（与官网 Microsoft 提供者步骤一致，并补齐租户级字段）：**

1. [Entra admin center](https://entra.microsoft.com/) → **App registrations** → New registration。  
2. Redirect URI 选 **Web**，粘贴 Keycloak 给出的 Broker Redirect URI。  
3. **Certificates & secrets** 新建 client secret；记下 **Application (client) ID**、**Directory (tenant) ID**、secret Value。  
4. 登录所需权限/scope 至少覆盖 OIDC 登录（如 `openid` `profile` `email`）。  
5. 授权声明：优先在应用中定义 **App roles** 并赋给用户/组；若导出 `groups` claim，注意 Entra 对组数量有 **overage** 行为（组过多时 token 内组列表会被省略，需改 Graph 查询或减少声明）。Keycloak **不会**自动替你补拉被省略的组。

**Keycloak 侧（OIDC IdP 示例字段）：**

| 项 | 典型值 |
|----|--------|
| Alias | 如 `entra`（进入 redirect 路径） |
| Discovery endpoint | `https://login.microsoftonline.com/{tenant}/v2.0/.well-known/openid-configuration` |
| Client ID / Secret | Entra 应用的 ID 与 secret |
| Default Scopes | `openid email profile`（按需） |
| Validate Signatures / JWKS | 建议开启并由 JWKS URL 取微软公钥 |

**Identity provider mappers（官方能力）：** 把上游 claim 映到用户名、邮箱、**Claim to Role**（例如特定 app role / group object id → Keycloak realm/client role）。**Sync Mode = FORCE** 时，后续登录可强制用上游属性刷新（含邮箱信任等行为，见 IdP 配置说明）。

```mermaid
sequenceDiagram
  actor U as 员工
  participant App as 业务 Client
  participant KC as Keycloak
  participant Entra as Microsoft Entra ID
  participant MA as Microsoft Authenticator
  U->>App: 打开应用
  App->>KC: OIDC 授权码 + PKCE
  KC->>Entra: Broker 重定向
  U->>Entra: 工作账号认证
  Entra->>MA: 若策略要求 MFA
  MA-->>Entra: 批准 / TOTP
  Entra->>KC: 回跳 Broker endpoint
  KC->>KC: First broker login / 链接 · IdP mappers
  KC->>App: Keycloak code → token（含角色 claim）
```

**验收（工程常识，对照官方模型）：**

- 禁用 Entra 账号后，无法再完成 Broker 登录换取新的 Keycloak 会话。  
- Access token 的 `iss` 指向 Keycloak realm；API 用该 realm 的 JWKS 验签。  
- 角色变更：改 Entra app role / Keycloak mapper 或 role mapping 后，需重新登录（或按你们 refresh / 会话策略）才能在新 token 中看到。

### 13.7 常见误配

| 现象 / 做法 | 按官方模型应如何 |
|-------------|------------------|
| 打开 **Direct Access Grants**「图省事」 | 等同允许 Direct Grant；新系统默认应关，改走授权码 |
| Public Client 塞 `client_secret` | Client authentication 保持 OFF + PKCE + 精确 Redirect URI |
| 登录走 Keycloak Broker，API 却验 Entra access token | Client 拿到的是 **Keycloak** token；验 Keycloak `iss` / JWKS |
| 依赖 Entra 全量 `groups` 进 token 再映射 | 注意 overage；改 App roles 或可控的 Claim to Role |
| Client 勾选过宽的角色范围 | 使用 **Role scope mappings**，只放行该 Client 需要的角色 |
| 只清应用 Cookie | 按 OIDC Logout / 会话管理清 Keycloak 会话；上游 Entra 登出按是否配置 IdP logout 决定 |

集群、主题、密码策略、暴力检测、Admin REST 等见 Server Admin 对应章节；以当前发行版为准。

### 13.8 适用边界

- **适合：** 需要自建 / 可控的 IdP；多应用统一 OIDC/SAML；Broker 到 Entra、LDAP 或其他 IdP；避免完全按 MAU 绑定单一商业 IDaaS。  
- **不替代：** Microsoft 365 客户端（Outlook/Teams 等）的登录平面——它们直连 Entra。  
- **对照：** 业务也愿意全部做 Entra App registration + MSAL → 可不用 Keycloak；要「自研统一门岗 + 微软账号」→ Keycloak Brokering（本节）。

## 14. 选型与安全基线

下面把选型对照、产品位与安全基线收成一页。细节以 RFC / 厂商文档为准。

### 14.1 协议与合同对照

先问「我卡在哪」，再选合同：

```mermaid
flowchart TD
  P{卡点是什么?}
  P -->|多系统重复登录| SSO[要 SSO 目标]
  SSO --> Q{客户/遗留约束?}
  Q -->|采购点名 SAML| SAML[SAML 2.0]
  Q -->|内网传统 Web / 已有 CAS| CAS[CAS 或产品多协议]
  Q -->|新应用 / SPA / 移动| OIDC[OIDC]
  P -->|第三方要访问用户数据不交密码| OAuth[OAuth 授权码]
  P -->|只要机机调 API| CC[Client Credentials]
  P -->|云应用自动开销户| SCIM[SCIM]
```

| 名称 | 解决什么 | 典型场景 | 不解决什么 | 今日位置 |
|------|----------|----------|------------|----------|
| **SSO（目标）** | 一次认证、多应用访问 | 员工进 OA/ERP/邮箱免重复登录 | 不规定报文 | 目标；下列是手段 |
| **OAuth 2.0** | 委托授权、发 access token | 开放平台、API 网关 | 单独不定义标准「登录画像」 | 基座；+OIDC 才标准登录 |
| **OIDC** | 认证 + 授权 | SaaS、SPA、移动、企业现代登录 | 替不掉全部 SAML 存量合同 | **绿地默认** |
| **SAML 2.0** | 浏览器联邦 SSO | 大企业采购、老 SP | 移动/SPA 原生偏重 | **存量刚需**；双栈 |
| **CAS** | 票根式内网 SSO | 高校、传统 Java Web 群 | 不是唯一现代选择 | 产品常兼 OIDC/SAML |
| **OpenID 2.0** | 去中心化标识 | 历史 | 已被 OIDC 取代 | 略读即可 |

```mermaid
flowchart TB
  LDAP[LDAP/AD] --> IdP[IdP / OP<br/>可兼 CAS 产品]
  LDAP --> SCIM[SCIM → 云应用账号]
  IdP --> SAML[SAML Assertion]
  IdP --> OIDC[OIDC ID Token]
  IdP --> Tick[CAS ST/TGT]
  IdP --> AT[OAuth Access Token]
  SAML --> SP[企业 SP]
  OIDC --> RP[RP]
  Tick --> WEB[CAS 客户端]
  AT --> API[Resource Server]
  RP --> AT
  OAuth[OAuth 授权框架] -.-> IdP
  OAuth --> OIDC
```

### 14.2 目录、供给与授权模型

| 能力 | 常见技术 | 学习要点 |
|------|----------|----------|
| 企业目录 | **LDAP** / Active Directory | 读多写少、树形；常作「真相源」而非互联网登录协议 |
| 跨云供给 | **SCIM 2.0** | 用 REST 在 IdP 与 SaaS 间同步 User / Group；云应用常无 LDAP 口 |
| 功能授权 | **RBAC**（原文十四） | 用户→角色→权限；RBAC3 = 继承 + 约束；可再拆功能 / 数据权限 |
| 属性 / 关系授权 | **ABAC** / ReBAC | 按属性（部门、密级、资源标签）或关系（「是文档协作方」）判定；Keycloak 等支持策略引擎 |
| 平台拼装 | **IAM / IDaaS** | 认证 + 授权 + 生命周期 + 审计；IDaaS = 云交付的 IAM |

**零信任语境下的补充（原文未展开，学习时需知道名字）：** MFA / 通行密钥（Passkeys、WebAuthn）提高「你是谁」的保证；设备与会话风险参与持续评估；网络位置不再默认信任。它们多挂在 IdP 登录策略上，而不是替代 OAuth 报文。

### 14.3 产品与部署地图

| 类型 | 代表 | 何时想到它 |
|------|------|------------|
| 开源 IdP / IAM | **Keycloak**（Quarkus 发行）、Apereo **CAS**、Authentik、ORY Hydra/Kratos 等 | 要自建、可改、避免按 MAU 付费 |
| 云 IDaaS / 客户身份 | **Microsoft Entra ID**、**Okta**、Auth0、Amazon Cognito、阿里云 IDaaS、腾讯 TCID | 要托管、合规认证、与办公套件 / 云账号打通 |
| 目录 | AD / Entra Domain Services、OpenLDAP、FreeIPA | 员工作业系统、Kerberos / LDAP 绑定 |
| 开发者向登录 | 各开放平台 OAuth（微信、GitHub…） | B2C 社交登录；注意与企业 OIDC 不是同一产品线 |

上文开源列表仍然有效；补一句产业趋势：**新项目文档示例大量转向 OIDC + PKCE**；Keycloak 等已用 Quarkus 发行面向云原生，缓解原文「WildFly 偏重」的批评——选型时以**当前发行版**为准。

### 14.4 安全基线（学习用清单）

对照 OWASP OAuth2 Cheat Sheet 与 OAuth Security BCP，落地前至少能答「是 / 否」：

1. 浏览器与原生客户端是否走 **Authorization Code + PKCE**，且未再开 Implicit？  
2. `redirect_uri` 是否**精确匹配**预注册值（禁止宽泛通配）？  
3. 是否使用 `state`（及 OIDC `nonce`）绑定浏览器会话，防 CSRF / 注入？  
4. Access token 是否**短寿命**；Refresh 是否可轮换、可吊销、存储位置受限？  
5. Resource Server 是否校验 **iss / aud / 签名 / 过期**，而不是「能解码 JWT 就放行」？  
6. 机密是否只在机密客户端？前端包、移动包、仓库里有没有 `client_secret`？  
7. 管理员与高危操作是否强制 **MFA**（微软侧多为 Authenticator + Conditional Access，见 §15.2）？离职账号是否有 SCIM / 工单驱动的停用闭环？  
8. 日志是否能回答 4A 里的 Audit：谁在何时对哪类资源做了认证 / 授权失败？  
9. **登出**是否定义清楚：只退本应用，还是连带 IdP（SLO）？残留 IdP 会话会不会造成「以为退出了又被自动登入」？  
10. SPA 是否考虑 **BFF** 或等价：refresh / access 是否避免长期裸放在 `localStorage`？

### 14.5 建议学习顺序

与 [§0.6](#06-怎么读) 一致。最短路径：

1. §0 导读 → OAuth 补注 → OIDC → JWT 补注 → §14.4  
2. §15：一家标准 OIDC +（可选）一家开放平台，走通注册 → redirect → code → token  
3. 需要企业联邦时再补 CAS / SAML 补注

---


## 15. 厂商实战

下列链接均指向**厂商官网 / Learn / 开放文档**（可直接点开）。各厂同时做两件事的很多：**① 当社交 / 开放平台 IdP**（让你的 App 用「微信 / Google 账号」登录）；**② 当企业 IAM / 云身份**（员工 SSO、OIDC 进自家系统）。对接前先认清自己买的是哪条线。

### 15.1 先分清两条产品线

| 产品线 | 客户是谁 | 典型协议体验 | 代表 |
|--------|----------|--------------|------|
| **开放平台 / 社交登录** | 互联网 App、网站要「一键登录」 | 授权码 OAuth；用户信息多走**平台私有 API**（不一定给标准 ID Token） | 微信、QQ、支付宝、抖音、Google Sign-In |
| **企业 / 云身份（IDaaS）** | 公司把员工登录交给云 IdP | **OIDC / SAML** 标准端点 + Discovery / JWKS | Entra ID、阿里云 IDaaS、飞书企业应用、腾讯云 CAM/数字身份 |

> **学习口诀：** 社交登录练手感；企业 OIDC 练标准。微信案 ≠ Entra 案。

**客户对接共通骨架（各厂字段名不同，步骤同构）：**

```mermaid
flowchart LR
  R[1. 注册应用<br/>client_id/secret] --> U[2. 登记 redirect_uri]
  U --> A[3. 302 授权端点<br/>state · PKCE]
  A --> C[4. 回调拿到 code]
  C --> T[5. POST 换 token]
  T --> S[6. 验 id_token<br/>或拉用户信息 → 建会话]
```

### 15.2 Microsoft（Entra ID / Microsoft 365 认证）

本节依据 [Microsoft identity platform](https://learn.microsoft.com/entra/identity-platform/v2-overview)、[Entra MFA](https://learn.microsoft.com/entra/identity/authentication/concept-mfa-howitworks)、[Microsoft Authenticator](https://learn.microsoft.com/entra/identity/authentication/concept-authentication-authenticator-app)、[Microsoft 365 MFA](https://learn.microsoft.com/microsoft-365/admin/security-and-compliance/multi-factor-authentication-microsoft-365) 等官方材料，说明**员工在微软云上如何认证**。Keycloak 作为 Broker 接入 Entra 的配置见 [§13.6](#136-对接-microsoft-entra-id--microsoft-365)。

#### 15.2.1 名字怎么叠：Office 365 · Microsoft 365 · Entra

| 口头说法 | 更准确的意思 | 认证里扮演什么 |
|----------|--------------|----------------|
| **Office 365** | 旧品牌；现多称 **Microsoft 365**（Exchange、Teams、SharePoint、Office 客户端等） | **消费身份结果**的办公套件，不是独立 IdP |
| **Microsoft Entra ID**（原 Azure AD） | 微软云目录与身份平台 | **真正的 OP / IdP**：验密、MFA、发 token、做 SSO |
| **工作账号 / 学校账号** | `user@contoso.com` 这类组织账号 | 存在 Entra 租户里的用户主体 |
| **个人微软账号（MSA）** | outlook.com / hotmail 等 | 另一套消费者身份；企业租户通常不用它当员工账号 |

人话：**员工登录「Office 365」时，浏览器/客户端其实在跟 Entra 做认证**；通过后才进入 Outlook / Teams / 门户。自研系统若 Broker 到 Entra，复用的是**同一套员工身份与 MFA 策略**，不是另起一套 Office 密码。

```mermaid
flowchart TB
  M365[Microsoft 365 / Office 365<br/>邮箱 · Teams · 文档<br/>「用身份」]
  Entra[Microsoft Entra ID<br/>验密 · MFA · 发 token<br/>「管身份」]
  Auth[Microsoft Authenticator<br/>手机第二因素]
  M365 -->|登录时跳到| Entra
  Entra <--> Auth
```

自研系统经 Keycloak Broker 复用的也是这套 **Entra + Authenticator**，总图见 [§13.2](#132-identity-brokering)。

#### 15.2.2 员工登录时实际发生了什么

典型交互（浏览器或 Office 客户端）：

1. 用户打开 Outlook / Teams / 公司门户，或点业务系统的「Office 365 登录」（经 Keycloak 跳转）。  
2. 落到 `login.microsoftonline.com`（权威路径含租户 ID / `organizations` 等，见 §15.2.6）。  
3. **第一因素：** 工作账号 + 密码；或已启用的无密方式（Authenticator 电话登录、Windows Hello、通行密钥等）。  
4. **策略评估：** Security defaults 或 **Conditional Access** 判断本次是否还要 MFA、是否允许旧协议、是否要求合规设备。  
5. **第二因素（你们在用的）：** 手机上的 **Microsoft Authenticator** 推送批准 / 数字匹配，或 App 内 **OATH TOTP** 验证码。  
6. Entra 建立会话（客户端侧还常有 Primary Refresh Token 等，支撑 Word/Teams「好久不用再输密」的 SSO 体验）。  
7. 向**当前应用**签发 token / 断言：微软云应用直接消费；Keycloak Broker 则拿上游结果后签发**自己的** JWT 给业务（§13.6）。

```mermaid
sequenceDiagram
  actor U as 员工
  participant App as Outlook / 门户 / Keycloak Broker
  participant Entra as login.microsoftonline.com
  participant Phone as Microsoft Authenticator
  U->>App: 打开应用
  App->>Entra: 302 到授权 / 登录
  Entra->>U: 输入工作账号
  U->>Entra: 密码（或无密入口）
  Note over Entra: Conditional Access / Security defaults
  Entra->>Phone: MFA：推送 / 数字匹配 / 要 TOTP
  Phone->>U: 批准或显示 6 位码
  U->>Entra: 完成 MFA
  Entra->>App: code / token / 会话 Cookie
  App->>U: 进入邮箱或回跳业务门岗
```

> **和「只验密码」的差别：** 偷到密码不够；还要控制用户手机上的 Authenticator（或已注册的其他第二因素）。这就是「还需要 Authenticator 进行认证」在架构上的位置——它挂在 **Entra 登录策略**上，不是挂在 Keycloak 业务 Client 上。

#### 15.2.3 认证因素与 Microsoft Authenticator

[Microsoft Authenticator](https://learn.microsoft.com/entra/identity/authentication/concept-authentication-authenticator-app) 是 Entra 官方推荐的一等认证方法（Android / iOS）。同一 App 可承担多种能力：

| 能力 | 员工看到什么 | 安全含义 |
|------|--------------|----------|
| **推送通知（Approve / Deny）** | 手机弹出「是否登录？」 | 第二因素：持有注册设备 |
| **数字匹配（Number matching）** | 登录页显示两位数，App 里选相同数字再批准 | 降低「盲点批准」疲劳攻击 |
| **OATH TOTP 验证码** | App 显示 6 位码，网页手输 | 无推送通道时仍可用；与通用 Authenticator 同类机制 |
| **无密电话登录（Passwordless）** | 输账号后在手机批准，可不再输密码 | 密码不再是第一因素 |
| **通行密钥 / passkey（Authenticator 内）** | 生物识别或设备 PIN | 抗钓鱼方向；按租户策略逐步启用 |

Entra MFA 还可配置短信、语音、硬件 OATH、FIDO2、Windows Hello for Business 等（以租户 **Authentication methods** 策略为准）。[MFA 工作原理](https://learn.microsoft.com/entra/identity/authentication/concept-mfa-howitworks)

**员工注册路径（常见）：** 首次被策略要求 MFA 时引导到 <https://aka.ms/mfasetup> 或「我的账户 / 安全信息」；扫码把工作账号加进 Authenticator。管理员在 Entra → **Protection** → **Authentication methods** 决定允许哪些方法。

**运维注意：**

- **备用访问 / 破窗账号** 不要绑在同一部日常手机上且无恢复手段；至少保留应急管理员流程。  
- 换机：先在新设备注册方法，再卸旧设备；否则 MFA 锁死。  
- SSPR（自助重置密码）常与 MFA 方法共用；Authenticator 也可作重置验证之一。

#### 15.2.4 谁强制 MFA：Security defaults 与 Conditional Access

微软 365 / Entra 租户里，强制「登录还要 Authenticator」通常不是写在应用代码里，而是身份策略：

| 机制 | 许可大致要求 | 特点 | 适用 |
|------|--------------|------|------|
| **Security defaults** | Entra Free 即有 | 一键基线：注册 MFA、管理员几乎每次 MFA、阻断大量旧协议（如过时邮件客户端纯密认证）等 | 中小租户、先要有底线 |
| **Conditional Access（条件访问）** | 通常 Entra ID **P1/P2**（含在不少 M365 E3/E5、Business Premium 等） | 按用户/应用/位置/设备/风险精细要求「必须 MFA / 必须合规设备 / 阻断」等 | 要「办公网可松、外网必 Authenticator」时 |
| **旧版每用户 MFA** | 历史开关 | 微软**不推荐**新开；与上面两套策略叠用易混乱 | 迁移走，勿新建 |

要点（官方口径摘要）：

- Security defaults 与「可启用的 Conditional Access」**互斥管理**：要细粒度 CA，需关掉 defaults，并把「全员 MFA」等基线**用 CA 策略重建**，避免空窗。[Microsoft 365 上的 MFA](https://learn.microsoft.com/microsoft-365/admin/security-and-compliance/multi-factor-authentication-microsoft-365)  
- 常见 CA 模板：所有用户 + 所有云应用 → **Grant：Require multifactor authentication**（或更强的 Authentication strength）。先 **Report-only**，再改 On。[要求 MFA 的 CA](https://learn.microsoft.com/entra/identity/conditional-access/howto-policy-all-users-mfa)  
- **Authentication strength**：可要求「一般 MFA」「无密 MFA」「抗钓鱼 MFA」等强度档，而不只勾一个「要 MFA」。

```mermaid
flowchart TB
  SignIn[登录请求到达 Entra] --> Eval{策略引擎}
  Eval -->|Security defaults 或 CA 判定| NeedMFA{需要 MFA?}
  NeedMFA -->|否| Token[发 token / 建会话]
  NeedMFA -->|是| Factor[Authenticator 推送/匹配/TOTP 等]
  Factor -->|成功| Token
  Factor -->|失败或超时| Deny[拒绝访问]
```

#### 15.2.5 和你们 Keycloak 栈怎么叠

| 问题 | 答案 |
|------|------|
| Authenticator 配在哪？ | **Entra 租户**（认证方法 + Security defaults / CA），不是 Keycloak Realm 里再配一套微软 MFA |
| 员工进 Outlook？ | 直连 Entra；MFA 在 Entra 完成 |
| 员工进自研 ERP？ | ERP → Keycloak → Broker Entra → **同一套**密码 + Authenticator → 回 Keycloak 发业务 JWT |
| Keycloak 还要不要开自己的 OTP？ | 对「只允许微软账号登录」的用户通常**不必**再叠一层 Keycloak OTP，避免双重折磨；本地/破窗账号另说 |
| 业务 API 怎么知道做过 MFA？ | 默认只信 Keycloak JWT；若合规要「认证强度」声明，需单独设计（映射 Entra `amr` 等进 Keycloak，或业务直接连 Entra）。多数企业 Broker 场景：**策略在 Entra 强制 MFA，业务只要求有效会话** |

端到端案例仍见 [§13.6](#136-对接-microsoft-entra-id--microsoft-365)。

#### 15.2.6 应用注册与 Authorize URL（开发侧）

**实施角色：** [Microsoft identity platform](https://learn.microsoft.com/entra/identity-platform/v2-overview)（Entra ID）作 **OP**；你的应用（或 Keycloak Broker 客户端）作 RP。SPA / 移动默认 **授权码 + PKCE**（MSAL），不要 Implicit。

**控制台：** [Entra admin center](https://entra.microsoft.com/) → **Entra ID** → **App registrations** → **New registration**。

**对接步骤：**

1. 注册应用，记下 **Application (client) ID**、**Directory (tenant) ID**。[快速注册](https://learn.microsoft.com/entra/identity-platform/quickstart-register-app)  
2. **Authentication** 登记 **Redirect URI**（Web / SPA / Mobile 类型要选对）。[redirect URI](https://learn.microsoft.com/entra/identity-platform/how-to-add-redirect-uri)  
3. Discovery：`https://login.microsoftonline.com/{tenant}/v2.0/.well-known/openid-configuration`  
4. 协议说明：[授权码流](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) · [OIDC](https://learn.microsoft.com/entra/identity-platform/v2-protocols-oidc)

`{tenant}` 常用值：

| 值 | 谁能登录 |
|----|----------|
| 具体租户 ID / 域名 | 仅该组织 |
| `organizations` | 任意公司/学校账号（不含个人 MSA） |
| `common` | 组织账号 + 个人微软账号 |
| `consumers` | 仅个人微软账号 |

##### 读懂一条真实 Authorize URL（Azure Portal / MSAL）

打开 [Azure Portal](https://portal.azure.com/) 未登录时，浏览器会被带到形如下列的地址（参数已整理；`code_challenge` / `state` 每次随机，勿当永久密钥抄进仓库）：

```text
https://login.microsoftonline.com/organizations/oauth2/v2.0/authorize
  ?client_id=…                 # 应用（客户端）ID；Portal 为一等方公开客户端
  &response_type=code          # 授权码流（不是 Implicit 的 token）
  &redirect_uri=https%3A%2F%2Fportal.azure.com%2Fauth%2Flogin%2F
  &scope=https%3A%2F%2Fmanagement.core.windows.net%2F%2F.default
         %20openid%20profile%20offline_access
  &response_mode=fragment      # code 回到 redirect 的 hash（SPA 常见）
  &prompt=select_account       # 弹出选账号，削弱静默 SSO 误登
  &state=…                     # 防 CSRF / 关联本次请求
  &nonce=…                     # 绑进 ID Token，防重放
  &code_challenge=…            # PKCE
  &code_challenge_method=S256
  &x-client-SKU=msal.js.browser
  &x-client-VER=…              # 由 MSAL.js 发起
```

| 字段 | 行业含义 |
|------|----------|
| 路径里的 `organizations` | 权威（authority）受众：任意 Entra 工作/学校账号 |
| `response_type=code` | 只要授权码；token 在后端或 MSAL 再换 |
| `scope` 里的 `openid profile` | OIDC 登录声明 |
| `offline_access` | 可发 refresh token |
| `…/.default` | 微软「应用权限/已同意静态权限」写法，这里指向 Azure 管理面资源 |
| `code_challenge` + `S256` | **PKCE**：公开客户端（浏览器里的 MSAL）标配 |
| `response_mode=fragment` | 回调用 `#code=…`；机密 Web 更常见 `query` |
| `prompt=select_account` | 强制账号选择器 |

```mermaid
sequenceDiagram
  participant Portal as Azure Portal (MSAL.js)
  participant Entra as login.microsoftonline.com
  participant Phone as Authenticator
  Portal->>Entra: GET /organizations/oauth2/v2.0/authorize<br/>code + PKCE + openid…
  Entra->>Phone: 若策略要求：MFA 挑战
  Phone-->>Entra: 用户批准 / TOTP
  Entra->>Portal: redirect#code=…（fragment）
  Portal->>Entra: POST /token（code + code_verifier）
  Entra->>Portal: access_token + id_token (+ refresh)
```

自研应用照抄骨架即可：换自己的 `client_id` / `redirect_uri` / `scope`（常先用 `openid profile offline_access` + 你的 API Audience）；库优先 [MSAL](https://learn.microsoft.com/entra/identity-platform/msal-overview)。Resource API 侧仍须验 **iss / aud / 签名 / exp**。

与 Keycloak 对照：Entra 的 `/oauth2/v2.0/authorize` ≈ Keycloak 的 `/realms/{realm}/protocol/openid-connect/auth`；都是 **OIDC 授权码 + PKCE**（tenant ≈ realm）。若 Entra/Microsoft 365 只负责员工登录（含 Authenticator MFA）、自研系统统一走 Keycloak，用 **Identity Broker** 接法，完整案例见 [§13.6](#136-对接-microsoft-entra-id--microsoft-365)。

### 15.3 Google

**实施角色：** Google 账号作 IdP；**Sign in with Google** 基于 OAuth 2.0 + **OIDC（OpenID Certified）**；另有「调 Google API」的纯授权线。

**控制台（官方）：** [Google Cloud Console](https://console.cloud.google.com/) → **APIs & Services** → **Credentials** / **Clients**；同意屏幕在 **OAuth consent screen**。[Clients 页入口说明见 OIDC 指南](https://developers.google.com/identity/openid-connect/openid-connect)

**客户对接步骤：**

1. 创建 OAuth 客户端（Web / Desktop / iOS / Android 等类型要选对）。  
2. 配置 **Authorized redirect URIs**。  
3. 发现文档（可浏览器打开）：[`https://accounts.google.com/.well-known/openid-configuration`](https://accounts.google.com/.well-known/openid-configuration)  
4. 授权端点：`https://accounts.google.com/o/oauth2/v2/auth`；换 token：`https://oauth2.googleapis.com/token`。  
5. 文档：[OpenID Connect（登录）](https://developers.google.com/identity/openid-connect/openid-connect) · [Using OAuth 2.0 to Access Google APIs](https://developers.google.com/identity/protocols/oauth2) · [Sign in with Google](https://developers.google.com/identity/siwg) · 交互试验 [OAuth 2.0 Playground](https://developers.google.com/oauthplayground/)

**客户侧要点：** 登录要 `scope` 含 `openid`（常加 `email` `profile`）；服务端校验 **ID Token**；网站按钮用 GIS 库时仍要理解背后是 OIDC。

### 15.4 腾讯（微信 · QQ · 云上身份）

#### 微信开放平台（社交 / 网站应用登录）

**实施：** 基于 OAuth 2.0 **authorization_code**；网站应用 scope 固定为 `snsapi_login`；**不是**标准 OIDC ID Token 课。

**控制台：** [微信开放平台](https://open.weixin.qq.com/) → 管理中心 → **网站应用**（审核通过后配 **授权回调域**）。开发者平台说明：[网站应用功能介绍](https://developers.weixin.qq.com/doc/oplatform/developers/product/webapp/)

**客户对接：**

1. 注册并审核网站应用，取得 `AppID` / `AppSecret`，开通微信登录。  
2. 引导用户打开二维码授权（官方 URL）：  
   `https://open.weixin.qq.com/connect/qrconnect?appid=APPID&redirect_uri=REDIRECT_URI&response_type=code&scope=snsapi_login&state=STATE#wechat_redirect`  
3. 回调带 `code` → 服务端换 token：  
   `https://api.weixin.qq.com/sns/oauth2/access_token?appid=APPID&secret=SECRET&code=CODE&grant_type=authorization_code`  
4. 再用 access_token 调用户信息（UnionID 等）。  

**官方文档：** [网站应用微信登录开发指南](https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Wechat_Login.html) · [授权后接口（UnionID）](https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Authorized_Interface_Calling_UnionID.html) · [网站应用授权登录（新版开发者平台）](https://developers.weixin.qq.com/doc/oplatform/developers/dev/auth/web.html)

#### QQ 互联（社交登录）

**控制台：** [QQ 互联](https://connect.qq.com/) → 应用管理 → 创建应用（`appid` / `appkey`）。

**客户对接（授权码）：**  
授权：`https://graph.qq.com/oauth2.0/authorize?response_type=code&client_id=APPID&redirect_uri=...` → 换 token → `/oauth2.0/me` 取 openid → OpenAPI。  

**官方文档：** [OAuth2.0 开发文档](https://wiki.connect.qq.com/oauth2-0%E5%BC%80%E5%8F%91%E6%96%87%E6%A1%A3/) · [Server-side 开发攻略](https://wiki.connect.qq.com/%E5%BC%80%E5%8F%91%E6%94%BB%E7%95%A5_server-side/)（含放置 QQ 登录按钮与 UI 说明）

#### 腾讯云（企业 SSO / 云资源）

员工用外部 IdP 进腾讯云资源：CAM 支持 **SAML / OIDC** 用户或角色 SSO。[SSO 概览](https://cloud.tencent.com/document/product/598/96014)  
企业数字身份产品侧有 **OIDC 应用对接** 指南：[数字身份管控平台 · OIDC 应用对接](https://cloud.tencent.com/document/product/1442/62492)  
社交源接入 OneID 示例（QQ）：[Tencent OneID · QQ 登录](https://cloud.tencent.com/document/product/1441/62653)

### 15.5 阿里（支付宝 · 云 IDaaS）

#### 支付宝（用户信息授权 / 网站登录）

**实施：** OAuth 风格 **用户信息授权**（`scope=auth_user` 等）；换票接口是 `alipay.system.oauth.token`，不是通用 OIDC Discovery。

**控制台：** [支付宝开放平台](https://open.alipay.com/) → 开发者中心 → 创建**网页&移动应用**等并申请能力。

**客户对接：**

1. 拼接授权页（官方）：  
   `https://openauth.alipay.com/oauth2/publicAppAuthorize.htm?app_id=APPID&scope=auth_user&redirect_uri=ENCODED_URL`  
2. 回调得 `auth_code` → 服务端调 **alipay.system.oauth.token**（`grant_type=authorization_code`）换 `access_token` / 用户标识。  
3. 需要资料时再调会员信息共享类接口。  

**官方文档：** [获取会员信息 / 网站支付宝登录接入指南](https://opendocs.alipay.com/open/01emu5) · [产品介绍（OAuth2.0 授权得令牌）](https://opendocs.alipay.com/open/220/) · [用户信息授权 vs 第三方应用授权](https://opendocs.alipay.com/support/01ratt)

> 注意：支付宝文档里的「第三方应用授权」是 **ISV 代商户调 API**，与「用户登录授权」不是同一条链路。

#### 阿里云 IDaaS（企业 OIDC SSO）

**实施：** 标准 **OIDC 授权码**；自研应用拿 `client_id` / `client_secret`，配 Redirect URI；支持 PKCE、refresh、device 等模式（以控制台勾选为准）。

**控制台：** 阿里云控制台 → **应用身份服务 IDaaS** → 应用 → 创建自研 / OIDC 应用。[什么是 IDaaS](https://help.aliyun.com/zh/idaas/eiam/product-overview/what-is-idaas)

**客户对接（官方步骤摘要）：**

1. 创建应用，在通用配置取 `client_id` / `client_secret`。  
2. 302 到 **Authorization Endpoint**（`response_type=code`，`scope` 含 `openid`…，带 `state`）。  
3. 回调 `code` → POST **Token Endpoint** 换 `access_token` + **`id_token`**。  
4. 用 **JWKS** 验 `id_token`，或带 access_token 调 UserInfo。  

**官方文档：** [自研应用接入 SSO（OIDC）](https://help.aliyun.com/zh/idaas/eiam/developer-reference/integrate-sso-with-oidc) · [OIDC SSO 配置项](https://help.aliyun.com/zh/idaas/eiam/user-guide/oidc-sso-configurations) · [Spring Boot 示例](https://help.aliyun.com/zh/idaas/eiam/developer-reference/sample-sso-integration-java-application-with-springboot) · [支持的标准协议](https://help.aliyun.com/zh/idaas/eiam/user-guide/applications-using-standard-protocols)

### 15.6 字节（抖音 · 飞书）

#### 抖音开放平台（社交 / 网站应用）

**实施：** OAuth 2.0 授权码；PC 扫码或端内授权；换票字段名为 `client_key` / `client_secret`。

**控制台：** [抖音开放平台](https://developer.open-douyin.com/) → 控制台 → 网站应用 → 取 ClientKey / ClientSecret，配置**授权回调**。

**客户对接：**

1. 打开授权页：  
   `https://open.douyin.com/platform/oauth/connect/?client_key=...&response_type=code&scope=user_info&redirect_uri=https://...&state=...`  
2. 回调 `code` → `POST https://open.douyin.com/oauth/access_token/`（`application/x-www-form-urlencoded`，`grant_type=authorization_code`）。  
3. 用 access_token 调用户信息等 OpenAPI。  

**官方文档：** [手机号和扫码登录授权](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/sdk/web-app/web/permission/) · [获取授权码](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-permission/douyin-get-permission-code/) · [获取 access_token](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-permission/get-access-token/)

#### 飞书（企业应用 OAuth 登录）

**实施：** 网页应用登录基于 **OAuth 2.0**；可走授权码，文档支持 **PKCE**（`code_challenge`）；企业场景更接近「标准对接课」。

**控制台：** [飞书开放平台开发者后台](https://open.feishu.cn/app) → 创建应用 → **安全设置** 配置重定向 URL → 取得 App ID / App Secret。

**客户对接：**

1. 重定向到：  
   `https://accounts.feishu.cn/open-apis/authen/v1/authorize?client_id=APP_ID&response_type=code&redirect_uri=...&scope=...&state=...`  
2. 回调 `code` → 换 `user_access_token` → 调获取用户信息等 API，实现飞书账号登录。  

**官方文档：** [登录流程概述](https://open.feishu.cn/document/sso/web-application-sso/login-overview) · [获取授权码](https://open.feishu.cn/document/authentication-management/access-token/obtain-oauth-code)

### 15.7 对照总表与动手入口

| 厂商 | 控制台（点开即用） | 标准 OIDC？ | 客户最小闭环 |
|------|-------------------|-------------|--------------|
| **Microsoft** | [entra.microsoft.com](https://entra.microsoft.com/) App registrations | **是**（v2 OIDC） | 注册 → redirect → authorize → token → 验 ID Token |
| **Google** | [console.cloud.google.com](https://console.cloud.google.com/) Credentials | **是**（OpenID Certified） | 建 Client → consent → code → ID Token；或 GIS 按钮 |
| **微信** | [open.weixin.qq.com](https://open.weixin.qq.com/) 网站应用 | 授权码 OAuth，**非**完整 OIDC 教材 | 审核应用 → qrconnect → code → sns/oauth2/access_token → 用户信息 API |
| **QQ** | [connect.qq.com](https://connect.qq.com/) | 授权码 OAuth | 放登录按钮 → authorize → token → openid → OpenAPI |
| **支付宝** | [open.alipay.com](https://open.alipay.com/) | 平台 OAuth 变体 | publicAppAuthorize → auth_code → oauth.token → 会员信息 |
| **阿里云 IDaaS** | 阿里云控制台 IDaaS | **是** | 自研应用 → authorize → token（含 id_token）→ JWKS |
| **抖音** | [developer.open-douyin.com](https://developer.open-douyin.com/) | 授权码 OAuth | oauth/connect → access_token → OpenAPI |
| **飞书** | [open.feishu.cn/app](https://open.feishu.cn/app) | OAuth 2.0（可 PKCE） | authorize → user_access_token → 用户信息 |

**建议练习顺序：**  
1. 按 Keycloak 文档建 realm / OIDC client，打通授权码 + PKCE（§13.3～13.4）。  
2. 按 §13.6 + 官网 Microsoft / OIDC IdP 接 Entra；对照 §15.2 完成一次含 Authenticator 的登录。  
3. 解码 Keycloak access token，核对 `realm_access` / `resource_access`（§13.5）。  
对照 §14.4。

---


## 本章要点

1. **关系：** 目录喂 IdP；SAML/CAS/OIDC 并行联邦；OIDC ⊃ OAuth；JWT 是编码；SCIM 管开销户。  
2. **常见落地栈：** Entra/Microsoft 365 认证员工（常强制 **Authenticator MFA**，§15.2）→ Keycloak Broker → 业务 OIDC 拿 JWT → RBAC；细节 §13。  
3. **SSO** 要设计登出；默认 **授权码 + PKCE**。  
4. **JWT** 分清 ID / access / refresh；Keycloak 角色看 `realm_access` / `resource_access`。  
5. **Entra groups 进 token 有数量上限（overage）**；权限映射优先 App roles 或可控 Claim to Role。清单 §14.4。  
6. **Keycloak 术语与端点以官网为准：** Server Admin + Securing apps（§13 已给链接）。


## 结束语

普普通通的登录认证，随着软件系统的演进变得越来越复杂。但我们畅想着有一天，这种百花齐放的场景开始归一，会有一个超级系统，如始皇帝般横扫六合一统天下。畅想着有这么一种可能：国家队入场建立中央认证中心，将用户的身份认证前置到入网阶段，所有网上的系统都接入中央认证中心，所有网上系统都实现单点登录。


## 参考文献

1. summer_fish，《SSO、OAuth2、JWT、CAS、OpenID、LDAP、RBAC》，CSDN，2024-06-20：<https://sailfish.blog.csdn.net/article/details/134271013>（本文归档正文来源，CC BY-SA 4.0）  
2. RFC 6749，*The OAuth 2.0 Authorization Framework*；RFC 6750（Bearer）；RFC 7519（JWT）；RFC 7636（PKCE）；RFC 8252（Native Apps）；RFC 8628（Device Authorization）  
3. IETF OAuth 2.1 Authorization Framework（Internet-Draft，汇入 PKCE 并移除 Implicit / Password 等）：<https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1> · 概述 <https://oauth.net/2.1/>  
4. RFC 9700，*OAuth 2.0 Security Best Current Practice*；OWASP *OAuth2 Cheat Sheet*：<https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html>  
5. OpenID Connect Core 1.0；OpenID Foundation：<https://openid.net/>  
6. OASIS SAML 2.0；Microsoft Learn，*SAML versus OpenID Connect*（选型）：<https://learn.microsoft.com/entra/identity/enterprise-apps/saml-vs-oidc-decision-guide>  
7. CAS Protocol；Apereo CAS：<https://www.apereo.org/projects/cas>  
8. RFC 7643 / 7644（SCIM）；Keycloak 文档（以当前发行版为准）  
9. pac4j，*SAML, CAS, OAuth and OpenID Connect: a brief history*：<https://www.pac4j.org/blog/a-brief-history-of-the-security-protocols.html>  
10. IAM Roadmap，*Identity Protocols Learning Path*（SAML → OAuth → OIDC → JWT → SCIM）：<https://iamroadmap.com/learning-paths/protocols>  
11. GitHub Docs，*Authorizing OAuth apps*（开放平台对照案）：<https://docs.github.com/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps>  
12. Microsoft Learn：注册应用 / OIDC / redirect URI（见 §15.2）；控制台 <https://entra.microsoft.com/>  
13. Google：OIDC <https://developers.google.com/identity/openid-connect/openid-connect>；OAuth for APIs <https://developers.google.com/identity/protocols/oauth2>；Playground <https://developers.google.com/oauthplayground/>  
14. 微信开放平台登录指南 <https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Wechat_Login.html>；QQ 互联 OAuth <https://wiki.connect.qq.com/oauth2-0%E5%BC%80%E5%8F%91%E6%96%87%E6%A1%A3/>；腾讯云 SSO 概览 <https://cloud.tencent.com/document/product/598/96014>  
15. 支付宝获取会员信息 <https://opendocs.alipay.com/open/01emu5>；阿里云 IDaaS OIDC 接入 <https://help.aliyun.com/zh/idaas/eiam/developer-reference/integrate-sso-with-oidc>  
16. 抖音网站登录授权 <https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/sdk/web-app/web/permission/>；飞书获取授权码 <https://open.feishu.cn/document/authentication-management/access-token/obtain-oauth-code>  
17. Keycloak Securing Apps · OIDC 端点：<https://www.keycloak.org/securing-apps/oidc-layers>  
18. Microsoft 授权码流：<https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow>
19. Keycloak Server Admin（Identity Brokering / Roles）：<https://www.keycloak.org/docs/latest/server_admin/>  
20. Keycloak Authorization Services：<https://www.keycloak.org/docs/latest/authorization_services/>  
