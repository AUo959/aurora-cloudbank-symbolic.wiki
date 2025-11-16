## Interventions

Aurora’s ethics and drift system can actively intervene when behavior breaches configured guardrails. Interventions are policy-driven actions that mitigate, throttle, or halt operations while preserving DLP lineage and anchor integrity.

### When Interventions Trigger
- Threshold breaches: drift z-scores, ethics rule violations, anomaly spikes
- Critical categories: privacy, safety, compliance, data exfiltration
- Multi-signal consensus: ethics + drift + anomaly agreement escalates severity

### Intervention Types
- Soft: warn, rate-limit, redact fields, degrade to safe models
- Moderate: sandbox route, switch to read-only, require human review
- Hard: circuit breaker, job cancelation, endpoint quarantine

### Execution Pattern
1. Detect condition (GUMAS/Monitoring)
2. Decide action (policy engine)
3. Apply action (router/middleware)
4. Log DLP event (context_tag, symbolic hash)
5. Emit alert and audit entry

### Code Integration
- FastAPI middleware applies policy outcomes before handler execution
- Agent tools return `success=False` with structured reason codes
- All actions recorded via `NativeDLPTracker.create_export_manifest`

### Related Pages
- [Ethics Engine](Ethics-Engine)
- [Drift Detection](Drift-Detection)
- [Audit Trails](Audit-Trails)
- [Telemetry API](Telemetry-API)

### Next Steps
- Calibrate thresholds per environment tier
- Enable human-in-the-loop for hard interventions
- Add playbooks for recurring incidents
