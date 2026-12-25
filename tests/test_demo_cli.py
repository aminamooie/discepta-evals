"""The demo end to end: the committed output is reproducible, and the entry point works."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from demo import cli, study
from demo.freeze import DIGEST, MANIFEST, build_manifest, freeze
from demo.settings import DEFAULT, Settings
from demo.simulate import FalseAlarms

REPO = Path(__file__).resolve().parent.parent
COMMITTED = REPO / "demo" / "output"


def test_the_committed_output_is_what_a_fresh_run_produces(
    tmp_path: Path, equal_arms_check: FalseAlarms
) -> None:
    digest = freeze(build_manifest(DEFAULT, equal_arms_check), tmp_path)
    study.run(tmp_path, digest)
    committed = sorted(path.name for path in COMMITTED.iterdir())
    assert committed == sorted(path.name for path in tmp_path.iterdir())
    for name in committed:
        assert (tmp_path / name).read_bytes() == (COMMITTED / name).read_bytes(), name


def test_run_prints_the_report_and_writes_every_table(
    tmp_path: Path,
    equal_arms_check: FalseAlarms,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def reuse_check(settings: Settings) -> dict[str, object]:
        return build_manifest(settings, equal_arms_check)

    monkeypatch.setattr(cli, "build_manifest", reuse_check)
    assert cli.main(["run", "--out", str(tmp_path)]) == 0
    printed = capsys.readouterr().out
    assert "reproduces none of my studies" in printed
    # Whoever reads on has already seen that the test is incomplete.
    assert printed.index("INCOMPLETE: 1 run cut short") < printed.index("6. Each rater alone")
    assert "Verdict              none. The test is incomplete" in printed
    assert "23 of 32 needed, p = 0.0070) -> better" in printed
    for family in DEFAULT.family_names:
        assert f"{family}: " in printed
    # The guide explains the same nine steps under the same numbers.
    guide = (REPO / "demo/README.md").read_text(encoding="utf-8")
    steps = re.findall(r"^(\d)\. \S", printed, flags=re.MULTILINE)
    assert steps == re.findall(r"^\*\*(\d)\. ", guide, flags=re.MULTILINE)
    assert steps == list("123456789")
    for name in ("reading.csv", "family_readings.csv", "harm.csv", "cut_short.csv", "report.txt"):
        assert (tmp_path / name).exists(), name


def test_the_entry_point_rates_the_committed_manifest(tmp_path: Path) -> None:
    for name in (MANIFEST, DIGEST):
        shutil.copy(COMMITTED / name, tmp_path / name)
    result = subprocess.run(
        [sys.executable, "-m", "demo", "rate", "--out", str(tmp_path)],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "reproduces none of my studies" in result.stdout
    assert (tmp_path / "report.txt").read_bytes() == (COMMITTED / "report.txt").read_bytes()
