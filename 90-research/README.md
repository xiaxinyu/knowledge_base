# 90 · 方法与元知识

证据怎么分级、标准怎么引用、本库问答与 Agent 实验怎么评——本区管「怎么知道自己没写错 / 没测错」。技术正文在 10–80；本区不替代各域河床，只提供**可复现的核验与评测入口**。

## 你要找什么

| 你要找什么 | 打开 |
|------------|------|
| 证据分级、核验流程、引用写法 | [90](./90-evidence-and-verification-framework.md) |
| 换模型/改提示/改文档后如何比准确率·引用·权限·延迟·成本 | [91](./91-kb-qa-eval-playbook.md) |
| 只读 SRE 调查：轨迹·预算·故障注入 | [92](./92-readonly-sre-investigation-playbook.md) |
| 最小问答评测资产 | [evals/kb-qa/](./evals/kb-qa/) |
| 只读 SRE 评测资产 | [evals/sre-readonly/](./evals/sre-readonly/) |
| Agent / LLM 安全对照 | [80](../80-security/README.md) |
| 文首元数据与区号约定 | [conventions](../conventions.md) |

## 文稿

| 编号 | 文稿 | 一句话 |
|------|------|--------|
| 90 | [证据与核验](./90-evidence-and-verification-framework.md) | 证据状态、核验流程、标准引用（含 OTel GenAI 迁仓提示） |
| 91 | [KB 问答评测手册](./91-kb-qa-eval-playbook.md) | 问题集、评分维、基线表、失败案例模板 |
| 92 | [只读 SRE 调查手册](./92-readonly-sre-investigation-playbook.md) | 轨迹、预算、故障注入；成功率·风险·延迟·成本 |

## 评测资产

| 路径 | 用途 |
|------|------|
| [evals/kb-qa/](./evals/kb-qa/) | 本库河床问答（Phase B 基线已跑） |
| [evals/sre-readonly/](./evals/sre-readonly/) | 合成事故只读调查（Phase C 基线已跑） |

## 河床

| 判断 | 文 |
|------|-----|
| 引用规范名 ≠ 已合规 / 已证实 | [90](./90-evidence-and-verification-framework.md) |
| 无固定评测集就无法回答「改完变好了吗」 | [91](./91-kb-qa-eval-playbook.md) / [92](./92-readonly-sre-investigation-playbook.md) |
| 只读取证可回归；写操作默认 HITL | [92](./92-readonly-sre-investigation-playbook.md) · [42](../40-paradigm/42-agentic-sre-operations-playbook.md) |

## 路线

- **Phase B（已跑）**：`evals/kb-qa` 开簿基线 → [baseline](./evals/kb-qa/baseline.md)  
- **Phase C（已跑）**：只读 SRE 调查（接 [42](../40-paradigm/42-agentic-sre-operations-playbook.md) / [44](../40-paradigm/44-agentic-ops-frontier-treatise.md)）→ [sre-readonly baseline](./evals/sre-readonly/baseline.md) · [run](./evals/sre-readonly/runs/2026-12-18-sre-readonly-baseline/)；治理/安全/观测对照 NIST AI RMF · ISO 42001 · OWASP · OTel——**引用 ≠ 已合规**  
