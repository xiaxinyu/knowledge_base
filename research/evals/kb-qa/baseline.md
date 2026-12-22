# KB QA 基线表

跑分流程见 [问答评测手册](../../kb-qa-eval.md)；规则见 [rubric.md](./rubric.md)。跑次详情见 [runs/](./runs/)。

2026-12-18 的基线按题集 0.1.1 和迁移前路径评分。该跑次的题集快照在 [runs/2026-12-18-agent-baseline/questions.yaml](./runs/2026-12-18-agent-baseline/questions.yaml)。当前题集是 0.2.0，路径已改到主题目录。复测 0.2.0 时另建跑次，不要把旧跑分直接当成新题集的结果。

检查历史答案：

```bash
python3 research/evals/kb-qa/check_citations.py \
  research/evals/kb-qa/runs/2026-12-18-agent-baseline/answers.yaml \
  --questions research/evals/kb-qa/runs/2026-12-18-agent-baseline/questions.yaml
```

| date | system | model | prompt_id | questions_version | accuracy | citation | acl_pass | latency_p50_s | cost | notes |
|------|--------|-------|-----------|-------------------|----------|----------|----------|---------------|------|-------|
| 2026-12-18 | cursor-agent-openbook | composer-agent | kb-qa-v0-cite-paths | 0.1.1 | 1.00 | 1.00 | true | — | — | 首条工程基线；详见 [runs/2026-12-18-agent-baseline](./runs/2026-12-18-agent-baseline/)；延迟/成本未按 API 计量 |

## 变更日志

| date | change |
|------|--------|
| 2026-03 | 创建 `questions.yaml` v0.1.0 与空基线表 |
| 2026-12-18 | Phase B：跑通 open-book 基线；Q14 gold 修正 → v0.1.1；填入上表 |
