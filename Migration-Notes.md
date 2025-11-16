# Migration Notes

Guidance for upgrading dependencies, Python versions, and module surfaces while preserving stability and DLP compliance.

## 🔧 Supported Runtimes

- Python 3.11 (primary), 3.12 (CI)
- FastAPI 0.117.x
- HTTPX 0.28.x

## 🧭 Upgrade Playbook

1. Baseline health
   - `make status` – confirm python/venv
   - `make check` – fast lint + tests
2. Branch & isolate
   - Create a feature branch; keep changes scoped
3. Incremental upgrades
   - Prefer minor upgrades; pin with `requirements-lock.txt`
4. Verify optional deps
   - Guard imports; provide mocks
5. Security & DLP
   - Preserve `context_tag` pathways; maintain audit manifest creation
6. Tests & CI
   - Run critical suites; ensure `@critical` and `@smoke` pass

## 🧵 Python Version Bumps

- Validate uvloop / asyncio behavior does not change endpoint latencies
- Scan for deprecated `fastapi` or `pydantic` surfaces
- Verify async test fixtures and client adapters

## 🧪 Dependency Updates

- Use `python scripts/validate_dependencies.py` for conflict detection
- Re-run `scripts/setup_environment.sh` to normalize versions

## 🧲 Backward Compatibility

- Maintain endpoint shapes; deprecate with warnings first
- Gate new behaviors via feature flags when practical
- For agent tools, keep response schema stable (`success`, `data`, `message`)

## 📦 Packaging & Images

- Rebuild Docker images after dependency bumps; validate health endpoints
- Regenerate SBOM / scan artifacts where applicable

## 🕵️ Post-Upgrade Validation

- `make check` then targeted integration tests (`-m integration`)
- Load-test sensitive routes (memory search, quantum run, telemetry ws)
- Review R2 telemetry for latency/regression signals

## 📎 References

- [[Code-Style]]
- [[Testing]]
- [[API-Catalog]]
- [[Architecture-Overview]]

---

**Next Steps:** Propose upgrade PRs with impact analysis; include test evidence and rollback plan.
