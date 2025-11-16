## Synergy Topology

The Synergy Dashboard maps runtime relationships across services to surface chokepoints and high-value flows.

### Views
- Service graph: routers, modules, external backends
- Data paths: memory, ethics, telemetry, quantum
- Dependency heatmap: latency, error rates, saturation

### Topology Sources
- FastAPI route registry and middleware hooks
- OpenTelemetry spans and metrics
- Resilience Sentinel health and alerts

### Typical Bottlenecks
- Fan-in on shared model gateways
- Hot memory tiers or slow vector searches
- Guardrail bursts under load (ethics/drift)

### Operations
- Pinpoint hot nodes and edges by SLO impact
- Drill into traces, alerts, and audit trails
- Simulate “what-if” reroutes and caching

### Related Pages
- [Dashboard Overview](Dashboard-Overview)
- [Metrics Dashboard](Metrics-Dashboard)
- [Distributed Tracing](Distributed-Tracing)
- [Synergy Bottlenecks](Synergy-Bottlenecks)
