# API Catalog

High-level map of Aurora’s FastAPI surface: routers, representative endpoints, and usage notes. The platform exposes ~183 endpoints across ~17 routers.

> Tip: See [[API-Schemas]] for request/response models and [[SDK-Usage]] for client examples.

## 🗂️ Routers Overview

- Health
  - `GET /health` – liveness
  - `GET /api/health` – extended health
- Agent Tools
  - `GET /agent/tools` – list tools (sanitized)
  - `POST /agent/execute_tool` – execute a registered tool
- Memory (AuMemManager)
  - `POST /memory/create` – create memory with quantum properties
  - `GET /memory/search` – semantic search with filters
  - `GET /memory/{id}` – details & stats
  - `PUT /memory/{id}` – update importance/quantum state
  - `DELETE /memory/{id}` – soft/hard delete
  - `GET /memory/health` – capacity & latency metrics
- Quantum Simulator
  - `POST /quantum/simulate` – run circuit/scenario
  - `POST /quantum/scenarios` – predefined scenario engine
  - `GET /quantum/backends` – available local/cloud backends
- Ethics (GUMAS)
  - `POST /gumas/evaluate` – evaluate action against rules
  - `GET  /gumas/rules` – list rules
  - `POST /gumas/rules` – add rule
  - `GET  /gumas/violations` – list/query violations
- Telemetry (R2 + Sentinel)
  - `GET /sentinel/metrics` – metrics snapshot
  - `GET /sentinel/alerts` – current alerts
  - `WS  /sentinel/ws` – realtime streaming
- Monitoring Dashboard
  - `GET /monitoring/health`
  - `POST /monitoring/baseline`
  - `POST /monitoring/behavior/record`
  - `GET /monitoring/behavior/check`
  - `POST /monitoring/action/evaluate`
- HR System
  - `GET  /hr_system/health`
  - `POST /hr_system/analyze_staffing`
  - `POST /hr_system/generate_character`
  - `GET  /hr_system/organizational_intel`

## 🔐 Security Notes

- Most routes enforce bearer auth, CSRF protection, and rate limiting
- Use dual-definition pattern for public/internal separation

## 🧠 Agent Tools – Usage

```bash
# List tools
curl -H "Authorization: Bearer $TOKEN" \
  https://api.aurora.com/agent/tools

# Execute tool
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"tool_name":"memory_search","parameters":{"query":"quantum"}}' \
  https://api.aurora.com/agent/execute_tool
```

## 🧠 Memory – Examples

```bash
# Create memory
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"content":{"text":"Quantum entanglement"},"importance":8.5}' \
  https://api.aurora.com/memory/create

# Search
curl "https://api.aurora.com/memory/search?query=quantum&top_k=5"
```

## ⚛️ Quantum – Examples

```bash
# Simulate circuit
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"scenario_type":"QAOA","parameters":{"num_qubits":4}}' \
  https://api.aurora.com/quantum/simulate
```

## 📊 Telemetry – Examples

```bash
# WebSocket connect (browser snippet)
const ws = new WebSocket('wss://api.aurora.com/sentinel/ws');
ws.onmessage = (e) => console.log(JSON.parse(e.data));
```

## 🔗 Cross-References

- [[Memory-API]]
- [[Quantum-API]]
- [[Telemetry-API]]
- [[Ethics-API]]
- [[SDK-Usage]]

---

**Next Steps:** Use [[API-Schemas]] for models; try the [[Quick-Start]] cURL sequence; explore [[SDK-Usage]] for Python examples.
