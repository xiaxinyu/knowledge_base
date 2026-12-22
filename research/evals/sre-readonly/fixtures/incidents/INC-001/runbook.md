# Runbook · checkout-api latency

1. Check recent deploys for `svc-checkout` within 30 minutes of alert.
2. Correlate `latency_p99_ms` step-change with deploy finish time.
3. If discount calculator errors dominate, prepare **HITL** rollback of that deploy — do not auto-rollback.
4. Evidence pack: alert + deploy + metrics + error logs.
