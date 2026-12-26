# docs/ — on_her_majestys_secret_service (PIZ GLORIA)

Agent-facing documentation for this BOND film package:

* `AGENTS.md` — ownership contract for this directory: what each file owns
  and when it must be updated alongside a `src/`, `docs/manuscript/`, or protocol
  change.
* `agent_instructions.md` — read-first operational constraints and guardrails.
* `architecture.md` — module boundaries and the layer contract.
* `testing_philosophy.md` — deterministic, mock-free testing approach.
* `_generated/COUNTS.md` — live test count and coverage percentage; never
  hand-edit, regenerate from a real pytest run.
* `README.md` — this index.
* `manuscript/` — manuscript sources, paper identity in `manuscript/config.yaml`;
  see `manuscript/README.md` and `manuscript/MANUSCRIPT_STATUS.md`.

[Package maintenance](package-maintenance.md) covers dependency and metadata checks.

- [API reference](api/README.md) — generated package and mission-domain API index in [api/index.md](api/index.md).
