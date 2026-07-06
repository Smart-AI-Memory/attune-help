# attune-help tests

## Running locally

```bash
# Full suite
pip install -e ".[dev]"
pytest

# With coverage (matches CI's ubuntu x py3.11 cell)
pytest --cov --cov-report=term-missing
```

The `slow` marker covers tests that create real venvs
(`test_zero_dep_install.py`). Skip with `pytest -m "not slow"` for fast
iteration.

## LLM mocking standard, `live` marker, CI guard, cost policy

See **`testing-conventions.md`** in the attune workspace umbrella —
the canonical reference (mocking pattern, `live` marker semantics, CI
guard expectation, cost & quota policy). Applies to all four layers.

attune-help itself makes no LLM calls today; the `live` marker is
registered in `pyproject.toml` so future tests have a consistent home.

## What's tested vs. not

Tracked in
`/Users/patrickroebuck/attune/specs/test-strategy/current-state.md`. After
pass 1, the highest-value remaining gaps in this layer are:

- `cli.py` (~70% branch coverage) — argparse error paths
- `engine.py` (~86%) — depth-progression edge cases
- `transformers.py` (~78%) — channel-specific render branches

Pass 2 will revisit thresholds and target those areas if needed.

## Architectural contracts under test

- **`tests/test_zero_dep_install.py`** — guards
  [tech.md](../../tech.md) ADR-002 (zero required deps beyond
  `python-frontmatter`). Spins up a fresh venv per test case; marked
  `@pytest.mark.slow`.
- **`tests/test_storage_protocol.py`** — reusable mixin verifying the
  `SessionStorage` Protocol contract. New backends (Redis, DB) inherit
  from `StorageProtocolTester` and override `_make_storage()`.
- The deprecated authoring re-export shims (and `tests/test_authoring_shims.py`)
  were removed in 0.12.0; `test_zero_dep_install.py` now guards that the
  removed module paths stay removed.
