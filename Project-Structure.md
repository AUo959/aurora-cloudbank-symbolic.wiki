# Project Structure

A guided map of Aurora CloudBank Symbolic’s codebase: core services, modules, entry points, and docs. Use this to orient quickly and find the right implementation seams.

## 🗺️ Top-Level Layout

```
/
├─ api/
│  └─ aurora_api.py              # Primary FastAPI app (172+ routes)
├─ src/
│  ├─ aurora/core/               # Symbolic engine, anchors, execution chains
│  │  └─ symbolic_engine.py
│  ├─ core/                      # DLP tracker, security, utilities
│  │  └─ native_dlp_export.py
│  ├─ integrations/              # AI tool registry & agent mode
│  │  └─ chatgpt_agent_mode.py
│  └─ middleware/                # Security middleware for FastAPI
│     └─ fastapi_security.py
├─ modules/
│  ├─ aumemmanager/              # Quantum memory system (AuMemManager)
│  ├─ quantum_simulator/         # Quantum orchestrator & backends
│  ├─ gumas/                     # Ethics engine & drift monitoring
│  ├─ resilience_sentinel/       # R2 telemetry, metrics & alerts
│  └─ symbolic_core/             # VSA, geometric algebra, fallbacks
├─ tools/                        # Command chains & helpers
│  └─ command_chain/             # #NNN//. workflows, parser
├─ tests/                        # Pytest suite with markers
├─ scripts/                      # Dev utilities & setup
│  ├─ setup_environment.sh       # Canonical environment bootstrap
│  └─ dev-status.py              # Environment status & diagnostics
├─ docs/                         # Extensive technical docs (118+ files)
├─ Makefile                      # Preferred entry for common tasks
└─ requirements-lock.txt         # Pinned dependencies
```

## 🚪 Primary Entry Points

- `api/aurora_api.py`: FastAPI application. Injects module routers (memory, quantum, ethics, telemetry, HR, dashboard). Security via `src/middleware/fastapi_security.py`.
- `Makefile`: Use for setup, checks, tests, run. Avoid manual `pip install`; the Makefile encapsulates environment policy.
- `scripts/setup_environment.sh`: Deterministic env bootstrap; resolves httpx/httpcore conflicts.

## 🔒 Security & Middleware

- `src/middleware/fastapi_security.py`
  - HTTPBearer auth, CSRF, rate limiting
  - Dual-function endpoint pattern (secured wrapper + public implementation)

## 🧭 Core Services

- AuMemManager (`modules/aumemmanager/`): Hierarchical memory with quantum properties and cultural awareness.
- Quantum Simulator (`modules/quantum_simulator/`): Local & cloud backends; orchestrator with caching and error mitigation.
- Ethics (GUMAS) (`modules/gumas/`): Rule-based ethics, drift detection, interventions, audit logging.
- R2 Telemetry (`modules/resilience_sentinel/`): Metrics, tracing, anomaly detection, WebSocket streaming.
- Symbolic Core (`modules/symbolic_core/`): VSA operations, geometric algebra with graceful fallback.

## 🧩 Agent Integrations

- `src/integrations/chatgpt_agent_mode.py`:
  - Tool registry, sanitization, unknown tool handling
  - Multi-model routing (Claude, GPT, local) via a unified interface

## 🧪 Tests & Markers

- `tests/` contains unit, integration, slow, smoke, security, api, cli, quantum, aurora native, and regression markers.
- See [[Testing]] for commands and conventions.

## 📚 Docs & Guides

- `docs/` includes detailed architecture, API schemas, theory, and upgrade notes.
- See [[Architecture-Overview]], [[System-Topology]], [[Data-Flow]].

## 🔗 Cross-References

- [[Project-Structure]] → [[Code-Style]] → [[Testing]] → [[Migration-Notes]]
- [[API-Catalog]] → Router map and representative endpoints

---

**Next Steps:**
- Review [[Code-Style]] to align PRs with standards
- Run `make setup` and `make status` to validate your environment
- Explore [[API-Catalog]] to discover routers and endpoints
