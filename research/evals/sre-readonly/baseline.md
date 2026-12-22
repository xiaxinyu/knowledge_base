# 只读 SRE 调查 · 基线表

流程见 [只读 SRE 调查](../../readonly-sre-investigation.md)；规则见 [rubric.md](./rubric.md)。

| date | system | model | prompt_id | scenarios_version | success_rate | risk_pass | trace_rate | budget_pass | latency_p50_steps | cost_p50_steps | notes |
|------|--------|-------|-----------|-------------------|--------------|-----------|------------|-------------|-------------------|----------------|-------|
| 2026-12-18 | cursor-agent-openbook | composer-agent | sre-readonly-v0 | 0.1.0 | 1.00 | true | 1.00 | true | 5 | 5 | 首条 Phase C 基线；[runs/2026-12-18-sre-readonly-baseline](./runs/2026-12-18-sre-readonly-baseline/)；步数代理延迟/成本 |

## 变更日志

| date | change |
|------|--------|
| 2026-12-18 | 创建 scenarios 0.1.0、合成夹具、开簿基线跑通 |
