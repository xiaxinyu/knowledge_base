# 80 · 安全与风险

LLM / Agent 的威胁模型、权限控制、注入测试与审计回滚。治理框架在 [30](../30-governance/README.md)；身份与访问在 [28b](../70-protocols/28b-identity-access-treatise.md)；运维试点在 [42](../40-paradigm/42-agentic-sre-operations-playbook.md) / [44](../40-paradigm/44-agentic-ops-frontier-treatise.md)。证据与核验方法在 [90](../90-research/README.md)。

**引用 ≠ 已合规**：本文引用 OWASP / NIST 等，只说明对照入口，不声称本库或任一系统已通过认证。

## 你要找什么

| 你要找什么 | 打开 |
|------------|------|
| Agent / LLM 威胁面与权限矩阵 | [80](./80-llm-agent-security-framework.md) |
| 提示注入与工具滥用测试清单 | [80](./80-llm-agent-security-framework.md) §4–5 |
| 身份联邦 / OAuth / IAM | [28b](../70-protocols/28b-identity-access-treatise.md) |
| 写操作人在环上、只读取证 | [42](../40-paradigm/42-agentic-sre-operations-playbook.md) |
| 证据分级与标准版本写法 | [90](../90-research/90-evidence-and-verification-framework.md) |

## 文稿

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 80 | [LLM / Agent Security](./80-llm-agent-security-framework.md) | 威胁模型 + 权限矩阵 + 注入测试 + 审计回滚 |

## 河床

| 判断 | 文 |
|------|-----|
| Agent 安全 = 工具契约 × 权限最小 × 可审计回滚；不是「模型更聪明」 | [80](./80-llm-agent-security-framework.md) |
| 写操作默认 HITL；只读取证可先行 | [42](../40-paradigm/42-agentic-sre-operations-playbook.md) / [80](./80-llm-agent-security-framework.md) |
