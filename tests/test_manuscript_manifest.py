"""Check the ordered manuscript sources with both supported YAML readers."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "docs" / "manuscript"
SECTIONS = [
    "00_abstract.md",
    "01_introduction.md",
    "02_methodology.md",
    "03_results.md",
    "04_conclusion.md",
    "05_experimental_setup.md",
    "06_reproducibility.md",
    "07_scope_and_related_work.md",
    "99_references.md",
]


@pytest.mark.parametrize("config", ["config.yaml", "config.yaml.example"])
def test_manuscript_manifest(config: str, tmp_path: Path) -> None:
    metadata = yaml.safe_load((MANUSCRIPT / config).read_text(encoding="utf-8"))
    assert metadata["files"] == SECTIONS
    assert sorted(p.name for p in MANUSCRIPT.glob("[0-9][0-9]_*.md")) == SECTIONS

    # Run the standalone check without site packages, as in a bare CI job.
    source = tmp_path / "docs" / "manuscript"
    source.mkdir(parents=True)
    shutil.copyfile(MANUSCRIPT / config, source / "config.yaml")
    for name in [*SECTIONS, "references.bib"]:
        shutil.copyfile(MANUSCRIPT / name, source / name)
    declarations = Path("src/on_her_majestys_secret_service/manuscript_variables.py")
    (tmp_path / declarations).parent.mkdir(parents=True)
    shutil.copyfile(ROOT / declarations, tmp_path / declarations)
    command = [
        sys.executable,
        "-I",
        "-S",
        str(ROOT / ".github" / "scripts" / "check_manuscript.py"),
        "--root",
        str(tmp_path),
    ]
    valid = subprocess.run(command, capture_output=True, text=True, check=False)
    assert valid.returncode == 0, valid.stdout + valid.stderr
    assert f"passed: {len(SECTIONS)} section(s)" in valid.stdout

    # The results section was previously missing from the validation scope.
    results = source / "03_results.md"
    for marker in ("{{UNDECLARED_RESULT}}", "<<UNDECLARED_RESULT>>"):
        results.write_text(marker, encoding="utf-8")
        invalid = subprocess.run(command, capture_output=True, text=True, check=False)
        assert invalid.returncode == 1
        assert "[FAIL] manuscript.placeholders: 03_results.md" in invalid.stdout
