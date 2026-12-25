"""Keep the public introduction connected to the evidence and the offline exercise."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_film_and_studies_are_distinguished_before_the_timeline() -> None:
    opening = " ".join(README.split('srcset="tables/product_timeline', 1)[0].split())
    assert "[Watch The Other Side (3:55)](https://discepta.com/)" in opening
    assert "a film that follows an invented deal" in opening
    assert "The numbers on this page come from the studies, not from the film." in opening


def test_every_local_link_including_the_exercise_has_a_file() -> None:
    targets = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", README)
    assert "examples/repairs.html" in targets
    for target in targets:
        if target == "https://discepta.com/":
            continue
        path = (ROOT / target).resolve()
        assert path.is_relative_to(ROOT), target
        assert path.is_file(), target


def test_quick_start_and_the_demo_guide_show_the_missing_verdict() -> None:
    report = (ROOT / "demo/output/report.txt").read_text(encoding="utf-8").splitlines()
    commands = README.split("## Quick start\n", 1)[1].split("\n## ", 1)[0]
    status = next(line for line in report if line.startswith("INCOMPLETE"))
    verdict = report[-1]
    assert verdict.startswith("Verdict")
    assert "none. The test is incomplete" in verdict
    assert f"```\n{status}\n...\n{verdict}\n```" in commands
    assert "1 of 78 ratings missing" in commands
    guide = (ROOT / "demo/README.md").read_text(encoding="utf-8")
    assert f"```\n{verdict}\n```" in guide


def test_the_lessons_in_the_readme_are_the_first_ones_of_the_findings_page() -> None:
    findings = (ROOT / "FINDINGS.md").read_text(encoding="utf-8")
    sections = re.findall(r"^## (\d+)\. (.+)$", findings, flags=re.MULTILINE)
    lessons = re.findall(r"^(\d+)\. \*\*(.+?)\.\*\*", README, flags=re.MULTILINE)
    in_a_minute = re.findall(r"^(\d+)\. \[(.+?)\.\]\(#", findings, flags=re.MULTILINE)
    assert in_a_minute == sections
    assert lessons == sections[:7]
    assert len(sections) == 10
    assert "has all ten lessons" in README
