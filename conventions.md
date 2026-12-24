# Conventions

文稿命名、体裁与读写纪律。查找入口见 [README.md](./README.md)；缩写见 [glossary.md](./glossary.md)；旧编号与旧路径见 [maps/paths.md](./maps/paths.md)。

## 目录

一篇文章只有一个主位置。其他关联写在专题地图里，不复制第二份正文。

| 目录 | 收什么 |
|------|--------|
| `engineering/architecture/` | 企业架构、服务演进、Facebook 架构演进、架构思维、分布式一致性 |
| `engineering/platform/` | 计算与云、平台工程与 IDP、平台规划 |
| `engineering/platform/kubernetes/` | Kubernetes 控制面与集群数据面 |
| `engineering/networking/` | 互联网史、HTTP、TCP/IP、分帧、MQTT、服务间调用、入口代理 |
| `engineering/data/` | 事件日志、存储合同 |
| `engineering/hardware/` | 访存、指令流水线 |
| `engineering/security/` | 浏览器代管、身份与访问、PKI、LLM / Agent 安全 |
| `ai/foundations/` | 人工智能编年、大语言模型、AI 数学基础、脑模仿预测 |
| `ai/software-engineering/` | 个人提效与组织承接、代码变便宜之后的软件工程 |
| `ai/agents/` | 从 Unix 到 Agent 的无状态设计、Agent Teams |
| `ai/operations/` | Agentic SRE、Agentic Ops |
| `systems-thinking/` | 信息论、熵、系统思维、无银弹、历史认识论 |
| `management/` | 治理、项目、平台质量、组织与商业决策、品牌译介 |
| `economy-society/` | 经济、产业迁移、货币秩序与社会历史 |
| `languages/writing-systems/` | 字母与文字系统 |
| `languages/grammar/` | 句子、时态、介词与信息包装 |
| `languages/vocabulary-speaking/` | 语源、日历名称、口语词块 |
| `research/` | 证据分级、评测方法与实验 |
| `maps/` | 跨目录专题与阅读路线 |

技术史归入所属技术主题。编年是体裁，不单独决定物理位置。平台工程与 Kubernetes 平台分开存放。

## 文件名

```
主题[-必要限定].md
```

| 规则 | 含义 |
|------|------|
| 主题 | 稳定的英文主题名，便于链接和命令行 |
| 必要限定 | 同主题多篇时用具体问题区分，例如 `platform-engineering-idp` 与 `platform-engineering-planning` |
| 体裁 | 写入文首元数据的 `kind`，通常不进入文件名 |
| 一级标题 | 中文标题是阅读入口，不必与文件名逐字相同，不得指到另一篇 |
| 摘要 | 目录前用一段话交代问题、主线与结论，不替代正文论证 |
| 旧编号 | `21a`、`47` 等保留在 `aliases` 和 [旧路径表](./maps/paths.md)，不再表示位置或阅读顺序 |

标题调整时，文件名只要仍准确就保持稳定。

## 迁移

允许受控迁移。迁移必须同时完成：

1. 写出旧路径到新路径的映射。
2. 更新文章、图片、README 和评测里的相对链接。
3. 保留旧编号，方便沿用检索习惯。

不因阅读顺序单独改名。未完成链接更新的搬迁不算完成。

## 文首元数据

新稿和修订稿使用少量字段：

```yaml
---
title: TCP 消息分帧：粘包、半包与应用层边界
aliases:
  - TCP 粘包
  - TCP 半包
  - 16b
topics:
  - TCP
  - 消息分帧
kind: treatise
---
```

目录回答主要属于哪里，专题回答和什么相关，别名回答读者可能用什么词来找。`topics` 使用可跨文章共享的检索词，例如 `TCP`、`消息分帧`，不把每篇标题缩短后当作唯一主题。`aliases` 保留旧编号，并补中文查找说法。`former_path` 只用于迁移对照，不是阅读入口。

## 体裁

| 体裁 | 含义 | 适用 |
|------|------|------|
| `chronicle` | 编年叙事 | 长时段技术史或产业地理演进 |
| `treatise` | 系统专论 | 概念、理论、实践的完整梳理 |
| `evolution` | 代际演进 | 风格或架构如何一代代迁移 |
| `doctrine` | 设计原则 | 不可轻易动摇的设计哲学 |
| `framework` | 治理框架 | 可实施的标准与控制目标 |
| `case-study` | 实证案例 | 单一组织的诊断、改进与回测 |
| `philosophy` | 思想脉络 | 从工程传统到当代形态的连续推理 |
| `paradigm` | 范式提案 | 新的组织 / 工程操作系统 |
| `playbook` | 落地手册 | 分工、架构、试点顺序与度量 |
| `strategy` | 竞争战略 | 产业冲击、护城河与路径选择 |
| `translation` | 跨界译介 | 价值、符号与叙事如何跨语境传递 |

## 技术文证据字段

技术 / 工程 / 战略类新稿与重大修订，建议在「直接答案」附近保留下表。字段定义见 [证据与核验](./research/evidence-and-verification.md)。

| 字段 | 含义 |
|------|------|
| **适用场景** | 何时用这篇做决策或排障 |
| **前置知识** | 建议先读的文稿或概念 |
| **来源** | 规范 / 论文 / 厂商文档 / 二手报道，**分级标注** |
| **最后核验** | `YYYY-MM` |
| **适用版本** | 标准、产品或模型版本（含迁移说明） |
| **证据状态** | 已证实 · 实验观察 · 厂商声明 · 教学比喻 · 个人预测 |
| **实验入口** | 指向 `research/evals/` 或脚本（可空） |

有引用不等于引用支持整段结论。标准章节须写清版本、状态与迁移。

## 长文操作块

工程向长文，尤其是 playbook / framework，建议提供：适用场景、关键判断、操作步骤、验证方式、限制。试点见 [Agentic SRE](./ai/operations/agentic-sre.md)。

长文先补章节入口。出现独立维护需求时再拆文章。

## 读写纪律

- **读**：先问为何此时出现，再记是什么；先求结构，再攒事实。
- **写**：关键判断对照可核验来源；提案与史实、标准与个人见解，边界分明。同一篇内引用体例须统一。
- **用**：知识若不进入决策与实践，不过是书架上的装饰。评测入口见 [research](./research/README.md)。

本地不公开的文稿见根目录 `.gitignore`，不进入公开索引。
