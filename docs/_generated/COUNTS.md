# Live counts — PIZ GLORIA (on_her_majestys_secret_service)

Generated counts (do not hand-edit; re-run the test gate to refresh).

- Test count: 221 passed (0 skipped, 0 failed)
- Coverage (line + branch) on `src/`: 97.72% (887 statements, 296 branches,
  13 missed lines, 14 partial branches)
- Lint: `ruff check src/ scripts/ tests/` — All checks passed
- Format: `ruff format --check src/ scripts/ tests/` — 35 files already formatted
- Types: `mypy src/ scripts/` — no issues found in 20 source files
- Recorded copies: `scripts/vendor.py --check` — ok, 0 finding(s)

Measured 2026-12-24 on Python 3.15.2 with ruff 0.16.1 (the lock's pin).

Command:
```
uv run python -m pytest tests/ --cov=src --cov-fail-under=90
```
