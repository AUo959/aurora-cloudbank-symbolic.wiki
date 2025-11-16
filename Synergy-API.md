## Synergy API

Programmatic access to Synergy metrics and topology for automation and dashboards.

### Endpoints
- GET `/monitoring/health` — dashboard health
- POST `/monitoring/baseline` — set behavioral baseline
- POST `/monitoring/behavior/record` — record metrics
- GET `/monitoring/behavior/check` — drift check
- POST `/monitoring/action/evaluate` — ethics validation
- GET `/monitoring/alerts` — active alerts
- GET `/monitoring/audit/log` — audit summaries

Note: Some endpoints are provided via Monitoring Dashboard and GUMAS modules; see linked references for schemas.

### Security
- HTTP Bearer, CSRF, and rate limiting via middleware
- Structured errors with `success=false` and reason codes

### Related Pages
- [Dashboard API](Dashboard-API)
- [Ethics API](Ethics-API)
- [Telemetry API](Telemetry-API)
