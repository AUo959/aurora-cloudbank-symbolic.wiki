## Chain Topologies

Patterns for composing VectorChain operations for reliability and throughput.

### Topologies
- Linear: deterministic step-by-step processing
- Fan-out: parallel branches, later merge
- Map/Reduce: shard + aggregate for scale
- Guarded: policy gates between phases

### Guidance
- Keep critical sections short; checkpoint often
- Prefer idempotent steps; include context_tag
- Surface structured errors early with reason codes

### Related Pages
- [VectorChain](VectorChain)
- [Injection Modes](Injection-Modes)
- [Synergy Bottlenecks](Synergy-Bottlenecks)
