# Testing

Aurora uses a robust pytest suite with async-first tests, selective markers, and critical smoke coverage. This guide shows how to run and extend tests efficiently.

## 🧪 Markers & Conventions

- Speed-based
  - `@pytest.mark.unit` – Fast (<1s)
  - `@pytest.mark.integration` – 1–10s
  - `@pytest.mark.slow` – >10s
  - `@pytest.mark.smoke` – Critical paths
- Component-based
  - `@pytest.mark.api`, `@pytest.mark.cli`, `@pytest.mark.quantum`, `@pytest.mark.aurora`, `@pytest.mark.native`
- Priority-based
  - `@pytest.mark.critical`, `@pytest.mark.regression`

Async style is mandatory:

```python
import pytest

@pytest.mark.unit
@pytest.mark.asyncio
async def test_memory_create(client):
    resp = await client.post("/memory/create", json={"content": {"text": "hi"}})
    assert resp.status_code == 200
```

## 🚀 Running Tests

```bash
# Full suite
make test

# Fast local mirror of CI (lint + all tests)
make check

# Only unit tests
pytest -m unit -q

# Skip slow tests
pytest -m "not slow" -q

# Specific file
pytest tests/test_chatgpt_agent_mode.py -v
```

## 🔍 Critical Suites to Run After Changes

- `tests/test_chatgpt_agent_mode.py` – Tool registry, sanitization, error paths
- `tests/test_aurora_symbolic.py` – Core symbolic engine and anchors
- Module-specific tests for touched code

## 🧩 Adding Tests for Agent Tools

- Add success path + error path (unknown tool raises `HTTPException`)
- Verify sanitization removes handler details from responses
- Validate structured payloads (`success` boolean and message)

```python
@pytest.mark.unit
async def test_unknown_tool(client):
    r = await client.post("/agent/execute_tool", json={"tool_name": "nope"})
    assert r.status_code == 404
```

## 🧯 Troubleshooting

- Ensure environment is bootstrapped with `make setup` (do not pip install directly)
- If httpx/httpcore conflicts arise, re-run `scripts/setup_environment.sh`
- Use `scripts/dev-status.py` for environment verification

## 📎 References

- [[Code-Style]]
- [[Project-Structure]]
- [[API-Catalog]]

---

**Next Steps:** Run `make check` before PRs; add at least one test per new endpoint; mark long-running tests `slow`.
