# Agent 与 SRE

解决的问题：Agent 怎样分工、怎样取证、怎样限制权限，以及恢复时间怎样被核对。

## 先读

1. [无状态设计](../ai/agents/unix-agent-stateless.md)：工具怎样职责明确、可组合。
2. [Agent Teams](../ai/agents/agent-teams-collaboration.md)：多开执行者不等于团队。
3. [LLM / Agent 安全](../engineering/security/llm-agent-security.md)：权限矩阵、注入测试和默认拒绝。

## 接着读

- 运行手册：[Agentic SRE](../ai/operations/agentic-sre.md)。先读文首操作块，再看试点顺序。
- 产业动向：[Agentic Ops](../ai/operations/agentic-ops.md)。协议动向不等于已经可无人值守。
- 只读调查怎样评：[只读 SRE 调查](../research/readonly-sre-investigation.md)，资产在 [evals/sre-readonly](../research/evals/sre-readonly/)。
- 换模型或改提示后怎样比：[问答评测](../research/kb-qa-eval.md)。
