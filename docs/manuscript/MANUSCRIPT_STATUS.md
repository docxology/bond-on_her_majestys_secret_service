# Manuscript Status — on_her_majestys_secret_service (PIZ GLORIA)

Repo type: PROJECT BOND film mission package (`on_her_majestys_secret_service`
0.1.0 — a deterministic mission-software package for *On Her Majesty's Secret
Service* (1969), mission codename **PIZ GLORIA**; Python).

Manuscript title: *On Her Majesty's Secret Service: PIZ GLORIA — Special-Agent
Mission Software*.

## Current record

The maintained manuscript source is this directory, `docs/manuscript/`, moved
from the repository root `manuscript/` on 2026-12-11. At revision
`fe2df2d8ed9d2be8495182c72d00b810a1dd3962` it holds 17 tracked files: the
numbered sections `00_abstract.md` through `99_references.md`, `config.yaml`
(paper identity, mission scenario, render toggles), `references.bib`,
`preamble.md`, `config.yaml.example`, `layer_contract.yaml`, and the
render/editing guides `README.md`, `AGENTS.md`, and `SYNTAX.md`. It is a
technical report on the aerosol-dispersion, alpine-route, and cover models and
their measured outputs, not a publication edition.

## Location

`docs/manuscript/` — canonical and maintained. The data-role counterpart is the
generated render tree `output/manuscript/`, which is git-ignored output and
never a source copy; this repository has no `_template_resources/` fixture.

## Evidence boundary

The report is derived from this package's own deterministic computation: every
measured number in the sections is a `{{TOKEN}}` produced by
`src/on_her_majestys_secret_service/manuscript_variables.py` from
`docs/manuscript/config.yaml` plus live mission results, and resolved by
`scripts/z_generate_manuscript_variables.py`. No external dataset, survey, or
independent experiment is reported. The evidence for this record is the tracked
`docs/manuscript/` tree and `CITATION.cff` at the revision above; the package's
tests, not this record, are the authority on whether those numbers regenerate.

## Publication boundary

Unpublished and unsubmitted. The citation metadata declares the software
package; no DOI, target venue, edition, or archive record is declared for this
manuscript. Record the edition, venue, and source manifest here before adding
publication sources.
