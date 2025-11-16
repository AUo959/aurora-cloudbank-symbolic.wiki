## Synergy Bottlenecks

Identify and remediate systemic constraints that degrade user-visible performance or reliability.

### Common Patterns
- Serialization where parallelism is possible
- Over-constrained model routing (one hot backend)
- Contended memory tiers or long vector scans
- Guardrail cascades under bursty load

### Playbooks
- Add async batching, concurrency, or caching layers
- Introduce fallback chains and shadow traffic
- Split hot routes; add backpressure and queues
- Tune memory tier policies; add selective precompute

### Detection Toolkit
- OpenTelemetry traces: long edges and spans
- Sentinel alerts: repeated threshold breaches
- Audit trails: frequent interventions on same path

### Related Pages
- [Distributed Tracing](Distributed-Tracing)
- [Fallback Chains](Fallback-Chains)
- [Synergy Scores](Synergy-Scores)
