# Code Style

Consistent, production-grade conventions for Aurora CloudBank Symbolic. Follow these to keep diffs small, APIs stable, and systems observable.

## ✳️ Language & Tooling

- Python: 3.11+ (CI also runs 3.12)
- Line length: 120 chars (flake8/black/isort aligned)
- Async-first: Prefer `async def` and non-blocking IO throughout
- Optional deps: Wrap with `try/except ImportError` + graceful fallbacks
- Docstrings: Short, imperative, focus on behavior & invariants

## 🧵 Async Patterns

- Do not block the event loop; use `await` for IO and CPU offloading when necessary
- For FastAPI endpoints, keep handlers async; use background tasks for long jobs
- Use `asyncio.gather` carefully; fail fast with proper exception aggregation when needed

```python
@router.post("/simulate")
async def simulate(req: SimulationRequest):
    result = await orchestrator.run(req)
    return {"success": True, "result": result}
```

## 🔒 DLP & Security

- All reflex logs and agent outputs must include `context_tag` and `symbolic_hash_validation`
- Sanitize tool info (remove handler/callables) before returning to clients
- Dual endpoint pattern:
  - Secured wrapper w/ token
  - Public implementation for internal calls/tests

```python
@router.post("/agent/execute")
async def execute_tool(token: HTTPAuthorizationCredentials, body: ToolRequest):
    return await _execute_tool_public(body)

async def _execute_tool_public(body: ToolRequest):
    # sanitize, route, track DLP, return structured result
    ...
```

## 🧰 Imports & Structure

- Group imports: stdlib, third-party, local; sorted via `isort`
- Use absolute imports from `src/...` and `modules/...` to avoid path ambiguity
- Guard optional module imports and provide mocks if needed

## 🧪 Tests

- Use pytest markers to scope runs: `unit`, `integration`, `slow`, `smoke`, `security`, `api`, `cli`, `quantum`
- Async test style only; no blocking calls
- Add tests for new agent tools (success + error paths), and verify tool sanitization

```bash
pytest -m unit -q
pytest -m "not slow" -q
```

## 🧼 Lint & CI

- `make check` runs scoped lint + full tests; local mirror of CI
- `make lint-tools` focuses on modernized tool surfaces
- Keep PRs within style constraints; long lines or sync patterns will fail CI

## 🧯 Error Handling

- Use structured errors; include `context_tag` and hints to resolution
- Never expose internal stack traces in API responses; log with DLP tags instead

## 🧪 Example: Optional Dependency

```python
try:
    import pennylane as qml
except ImportError:
    qml = None  # graceful fallback

async def run_quantum_job(job):
    if qml is None:
        raise HTTPException(503, "Quantum module unavailable")
    return await _run(job)
```

## 📎 References

- [[Project-Structure]]
- [[Testing]]
- [[API-Catalog]]
- [[Architecture-Overview]]

---

**Next Steps:** Run `make check` before opening a PR; align imports and async patterns; annotate DLP tags in all new outputs.
