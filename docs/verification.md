# Verification — bond-on_her_majestys_secret_service

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | `python .github/scripts/check_manuscript.py` checks listed sections, source digests and token declarations. The live cross-reference test verifies resolution. |
| Documentation | `docs/` pages and local links resolve |
| Versioning | version `0.1.0` is consistent across metadata files |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
