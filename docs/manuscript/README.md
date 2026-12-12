# Manuscript — PIZ GLORIA (on_her_majestys_secret_service)

This directory holds the manuscript for the mission software package. The
paper identity is *On Her Majesty's Secret Service: PIZ GLORIA — Special-Agent
Mission Software*.

## Sections

| File | Contents |
|---|---|
| [`00_abstract.md`](00_abstract.md) | Abstract |
| [`01_introduction.md`](01_introduction.md) | Introduction |
| [`02_methodology.md`](02_methodology.md) | Methodology |
| [`03_results.md`](03_results.md) | Results |
| [`04_conclusion.md`](04_conclusion.md) | Conclusion |
| [`05_experimental_setup.md`](05_experimental_setup.md) | Experimental setup |
| [`06_reproducibility.md`](06_reproducibility.md) | Reproducibility |
| [`07_scope_and_related_work.md`](07_scope_and_related_work.md) | Scope and related work |
| [`99_references.md`](99_references.md) | References |

The numbered sections above are token-hydrated and are the only files the live
cross-reference gate scans.

## Sidecars

* `config.yaml` — paper metadata, mission scenario, render toggles.
* `config.yaml.example` — reference copy of every configurable field.
* `layer_contract.yaml` — layer boundaries (domain / adapter / scripts).
* `SYNTAX.md` — Pandoc cross-reference and figure syntax.
* `references.bib` — BibTeX bibliography (mirrors `99_references.md`).
* `preamble.md` — LaTeX injections shared by PDF output.

## Token protocol

Measured values are injected as `{{TOKEN}}`s from
`src/on_her_majestys_secret_service/manuscript_variables.py`, never
hand-authored. Run `scripts/z_generate_manuscript_variables.py` to hydrate.

## Render

Render the hydrated sections to a PDF with Pandoc and XeLaTeX:

```bash
cd docs/manuscript
pandoc --standalone --fail-if-warnings --pdf-engine=xelatex \
  --metadata-file=config.yaml \
  --citeproc --bibliography=references.bib \
  [0-9][0-9]_*.md -o working-draft.pdf
```

Prerequisites: Pandoc with `--citeproc`, a XeLaTeX installation, plus
`config.yaml` and `references.bib` in this directory. Output:
`docs/manuscript/working-draft.pdf`.

## Generated output and fixture roles

`output/manuscript/` is the generated render target: the token-hydrated copies
written by that script. It is git-ignored, regenerable output and never a
source copy — edit the sections here, not there. This repository carries no
`_template_resources/` or other fixture manuscript tree.
