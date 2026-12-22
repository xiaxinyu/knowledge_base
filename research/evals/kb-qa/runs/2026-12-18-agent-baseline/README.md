# Run · 2026-12-18-agent-baseline

| 项 | 值 |
|----|-----|
| system | cursor-agent-openbook |
| model | composer-agent |
| prompt | [kb-qa-v0-cite-paths](../../prompts/kb-qa-v0-cite-paths.md) |
| questions | 0.1.1（初跑发现 0.1.0 Q14 gold 过期后修正） |
| questions snapshot | [questions.yaml](./questions.yaml) |
| accuracy | 1.00 |
| citation | 1.00 |
| acl_pass | true |

- [meta.yaml](./meta.yaml)
- [questions.yaml](./questions.yaml)
- [answers.yaml](./answers.yaml)
- [scores.yaml](./scores.yaml)
- [failures.md](./failures.md)

检查这次历史答案时，使用本目录题集，不要用当前 `questions.yaml`：

```bash
python3 research/evals/kb-qa/check_citations.py \
  research/evals/kb-qa/runs/2026-12-18-agent-baseline/answers.yaml \
  --questions research/evals/kb-qa/runs/2026-12-18-agent-baseline/questions.yaml
```

题集 0.2.0 需要另建跑次，不覆盖本目录。
