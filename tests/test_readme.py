"""Keep the public introduction connected to the evidence and the offline exercise."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_film_and_studies_are_distinguished_before_the_timeline() -> None:
    opening = " ".join(README.split("<picture>", 1)[0].split())
    assert "[Watch The Other Side (3:55)](https://discepta.com/)" in opening
    assert "fictional deal" in opening
    assert "studies below report what we measured" in opening


def test_every_local_link_including_the_exercise_has_a_file() -> None:
    targets = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", README)
    assert "examples/repairs.html" in targets
    for target in targets:
        if target == "https://discepta.com/":
            continue
        path = (ROOT / target).resolve()
        assert path.is_relative_to(ROOT), target
        assert path.is_file(), target


def test_quick_start_reproduces_the_withheld_verdict() -> None:
    report = (ROOT / "demo/output/report.txt").read_text(encoding="utf-8").splitlines()
    commands = README.split("## Quick start\n", 1)[1].split("\n## ", 1)[0]
    verdict = next(line for line in report if "WITHHELD" in line)
    assert verdict in commands
    assert "1 of 78 ratings missing" in commands
