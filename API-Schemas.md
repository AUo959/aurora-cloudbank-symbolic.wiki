## API Schemas

Canonical request/response shapes for core services. Use these as references when building clients or validating payloads.

### Conventions
- JSON with snake_case fields
- Structured errors: `{ "success": false, "code": "...", "message": "..." }`
- Security: HTTP Bearer + CSRF; rate limiting middleware

### Examples
#### Ethics Evaluate (POST `/gumas/evaluate`)
Request
```json
{ "action": "generate_summary", "context_tag": "dlp_001", "metadata": {"source": "api"} }
```
Response
```json
{ "success": true, "violations": [], "decision": "allow" }
```

#### Telemetry Record (POST `/monitoring/behavior/record`)
Request
```json
{ "metric": "latency_ms", "value": 123.4, "labels": {"route":"/agent/infer"} }
```
Response
```json
{ "success": true }
```

### See Also
- [API Catalog](API-Catalog)
- [Ethics API](Ethics-API)
- [Telemetry API](Telemetry-API)
- [Dashboard API](Dashboard-API)
