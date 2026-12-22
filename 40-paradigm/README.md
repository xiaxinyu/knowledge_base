# 40 · 智

智能如何协作；复杂系统如何被分析。

## 按主题

| 主题 | 文稿 | 一句话 |
|------|------|--------|
| **AI 工程** | [41](./41-ai-engineering-paradigm.md) · [42](./42-agentic-sre-operations-playbook.md) · [44](./44-agentic-ops-frontier-treatise.md) · [45](./45-agent-teams-collaboration-treatise.md) · [49](./49-ai-software-engineering-treatise.md) | 组织如何接住提效；压缩可证据化 MTTR；产业前沿；协议通道 ≠ Team；代码变便宜后工程中心移到规格、约束与验证 |
| **系统哲学** | [40](./40-unix-agent-stateless-philosophy.md) · [43](./43-entropy-complex-systems-philosophy.md) · [46](./46-systems-thinking-philosophy.md) · [47](./47-no-silver-bullet-ai-essential-difficulty-philosophy.md) | 可组合与遗忘；控制是搬运熵；要素·连接·目标；偶然之难与本质之难 |
| **数学基础** | [48](./48-ai-mathematical-foundations-treatise.md) | 表示 / 计算 / 度量 |

Agent 工具协议语境见 `44`；传输与身份协议正文在 [70](../70-protocols/README.md)。安全与权限矩阵在 [80](../80-security/README.md)；评测入口在 [90](../90-research/README.md)。

## 按问题找知识

| 你的问题 | 打开 |
|----------|------|
| 压缩可证据化的 MTTR / 只读取证试点 | [42](./42-agentic-sre-operations-playbook.md) · 评测 [92](../90-research/92-readonly-sre-investigation-playbook.md) |
| MCP / OTel 与产业动向 | [44](./44-agentic-ops-frontier-treatise.md) |
| 堆 Agent 是否加法？Team 怎么立 | [45](./45-agent-teams-collaboration-treatise.md) |
| 个人写码变快后组织如何接 | [41](./41-ai-engineering-paradigm.md) |
| 代码变便宜后，需求、约束、测试和评审守什么 | [49](./49-ai-software-engineering-treatise.md) |
| 遗忘 vs 记忆；Unix → Agent | [40](./40-unix-agent-stateless-philosophy.md) |
| 控制与熵、系统脆性 | [43](./43-entropy-complex-systems-philosophy.md) |
| 要素、连接、目标 | [46](./46-systems-thinking-philosophy.md) |
| 本质之难 / 有没有银弹 | [47](./47-no-silver-bullet-ai-essential-difficulty-philosophy.md) |
| 线代 / 微积分 / 概率 / 优化支柱 | [48](./48-ai-mathematical-foundations-treatise.md) |
| Agent 工具权限与注入测试 | [80](../80-security/80-llm-agent-security-framework.md) |

## 文稿（全表）

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 40 | [Unix–Agent Stateless](./40-unix-agent-stateless-philosophy.md) | 职责明确、可组合；遗忘有时强于记忆 |
| 41 | [AI Engineering Paradigm](./41-ai-engineering-paradigm.md) | 个人提效后组织如何接 |
| 42 | [Agentic SRE Playbook](./42-agentic-sre-operations-playbook.md) | 压缩可证据化的 MTTR |
| 43 | [Entropy Complex Systems](./43-entropy-complex-systems-philosophy.md) | 控制是搬运熵 |
| 44 | [Agentic Ops Frontier](./44-agentic-ops-frontier-treatise.md) | MCP / OTel 与产业动向 |
| 45 | [Agent Teams Collaboration](./45-agent-teams-collaboration-treatise.md) | 协议通道 ≠ Team |
| 46 | [Systems Thinking](./46-systems-thinking-philosophy.md) | 要素、连接、目标 |
| 47 | [No Silver Bullet / AI](./47-no-silver-bullet-ai-essential-difficulty-philosophy.md) | 偶然之难与本质之难 |
| 48 | [AI Mathematical Foundations](./48-ai-mathematical-foundations-treatise.md) | 表示 / 计算 / 度量 |
| 49 | [AI Software Engineering](./49-ai-software-engineering-treatise.md) | 代码变便宜后，工程中心移到意图、约束、验证与反馈 |

## 长文操作块（本域标准）

工程向长文（尤其 `playbook`）建议在文首提供五块，便于临场扫读：

| 块 | 写什么 |
|----|--------|
| **适用场景** | 什么岗位、什么故障阶段打开这篇 |
| **关键判断** | 一两句可核对的结论（非口号） |
| **操作步骤** | 有序、可停在 HITL 的动作 |
| **验证方式** | 用什么基线 / 评测证明有效 |
| **限制** | 不适用边界、须本组织复核的数字 |

试点：[42](./42-agentic-sre-operations-playbook.md) 文首「操作块」。全库不强制立刻重写。模板纪律见 [conventions](../conventions.md)。

## 河床

跨篇之后仍站得住的余数——不替代正文。论证在对应文稿。

| 判断 | 文 |
|------|-----|
| 遗忘有时强于记忆；个人写出代码变快之后，组织交付未必变快 | [40](./40-unix-agent-stateless-philosophy.md) / [41](./41-ai-engineering-paradigm.md) |
| 控制是搬运熵；系统是要素、连接与目标；堆 Agent 不是加法 | [43](./43-entropy-complex-systems-philosophy.md) / [46](./46-systems-thinking-philosophy.md) / [45](./45-agent-teams-collaboration-treatise.md) |
| AI 主清偶然之难；本质之难仍在；局部十倍不是银弹 | [47](./47-no-silver-bullet-ai-essential-difficulty-philosophy.md) |
| 代码生成变快之后，更稀缺的是可验证的规格、可执行的约束和能守住不变量的测试 | [49](./49-ai-software-engineering-treatise.md) |
| 智能落地是表示、计算、度量；线代 / 微积分 / 概率 / 优化是支柱 | [48](./48-ai-mathematical-foundations-treatise.md) |
