## Audit Trails

Audit Trails provide immutable, queryable records of operations, guardrails, and outcomes across Aurora services while preserving DLP lineage.

### Principles
- Completeness: capture request, decision, action, outcome
- Integrity: T1/SRB anchors, symbolic hash validation
- Minimality: record necessary facts, avoid sensitive payloads

### What Gets Logged
- Request metadata: actor, route, context_tag
- Policy decisions: rules matched, severity, rationale
- Actions taken: throttled, redacted, blocked, quarantined
- Outcomes: success/failure, duration, correlated alerts

### Storage & Access
- Append-only ledger with integrity checks
- Filtered views for security, compliance, and SRE
- Export via `create_export_manifest` for investigations

### Queries
- By actor, route, time range, severity
- By rule/rationale, intervention type
- By DLP context_tag or chain notation

### Related Pages
- [Ethics Engine](Ethics-Engine)
- [Interventions](Interventions)
- [Distributed Tracing](Distributed-Tracing)
- [Telemetry API](Telemetry-API)

### Next Steps
- Define retention policies by severity level
- Integrate SIEM forwarding and redaction rules
