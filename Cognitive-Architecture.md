## Cognitive Architecture

How Aurora organizes perception, memory, deliberation, and action with explicit guardrails and lineage.

### Layers
- Interface: FastAPI routers and agent tools
- Memory: AuMemManager tiers + vector search
- Reasoning: chain execution + model routing
- Oversight: ethics, drift, anomaly interventions

### Data Contracts
- DLP context tags across layers
- Anchors (T1/SRB) for progression and boundaries
- Structured errors with consistent reason codes

### Extensibility
- Optional modules via guarded imports and mocks
- Tool registry with sanitized metadata for clients

### Related Pages
- [Architecture Overview](Architecture-Overview)
- [System Topology](System-Topology)
- [Ethics Engine](Ethics-Engine)
