"""Check arm selection, exact decision boundaries and the committed offline view."""

import shutil
from pathlib import Path

import pytest

from tools import repair_view as view


def test_selects_only_the_five_setups_of_study_17() -> None:
    arms = view.load(view.ROOT / view.SOURCE)
    assert [(a.fixed, a.harmful, a.applied) for a in arms] == [
        (19, 4, 66),
        (18, 2, 58),
        (18, 10, 77),
        (17, 1, 50),
        (16, 0, 47),
    ]
    assert [a.result() for a in arms] == ["Too much harm"] * 3 + ["Too few repairs"] * 2
    assert [a.result(16, 0) for a in arms].count("Meets both") == 1
    assert [a.result(17, 30) for a in arms].count("Meets both") == 1


def test_the_readme_names_who_passes() -> None:
    arms = view.load(view.ROOT / view.SOURCE)

    def passes(minimum: int, tenths: int) -> list[str]:
        return [a.label for a in arms if a.result(minimum, tenths) == "Meets both"]

    assert passes(18, 30) == []
    assert passes(17, 30) == ["Opus agent, high effort"]
    assert passes(16, 0) == ["Discepta, final draft"]
    readme = " ".join((view.ROOT / "README.md").read_text(encoding="utf-8").split())
    assert (
        "With the limits that I had set, nobody passes. Ask for 17 repairs instead of 18, and a "
        "plain Opus agent does. Ask for 16 and no harm at all, and only Discepta's final draft "
        "does."
    ) in readme


def test_ratio_is_inclusive_and_unrounded() -> None:
    arm = view.Arm("Example", 18, 2, 58)
    assert arm.result(18, 34) == "Too much harm"
    assert arm.result(18, 35) == "Meets both"
    assert arm.result(19, 34) == "Misses both"
    assert view.Arm("Exact", 18, 3, 100).result() == "Meets both"


@pytest.mark.parametrize("counts", [(23, 0, 1), (1, 0, 0), (0, 4, 3), (2, -1, 20)])
def test_reject_invalid_counts(counts: tuple[int, int, int]) -> None:
    with pytest.raises(ValueError, match="Invalid counts"):
        view.Arm("Invalid", *counts)


def test_bad_threshold_and_html_label() -> None:
    arm = view.Arm("<A>", 15, 0, 10)
    with pytest.raises(ValueError, match="Invalid development"):
        arm.result(-1, 100)
    assert "&lt;A&gt;" in view.row(arm)


@pytest.fixture
def checkout(tmp_path: Path) -> Path:
    for file in (view.SOURCE, Path("tools/repairs.template")):
        (tmp_path / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(view.ROOT / file, tmp_path / file)
    return tmp_path


@pytest.mark.parametrize(
    ("reason", "change"), [("Duplicate", "duplicate"), ("Missing", "missing"), ("header", "header")]
)
def test_malformed_source(checkout: Path, reason: str, change: str) -> None:
    path = checkout / view.SOURCE
    text = path.read_text(encoding="utf-8")
    if change == "duplicate":
        text += text.splitlines()[-1] + "\n"
    elif change == "missing":
        text = "\n".join(text.splitlines()[:-1])
    else:
        text = text.replace("fixed_of_22", "fixed_of_23")
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match=reason):
        view.load(path)


def test_reject_silent_clipping(checkout: Path) -> None:
    path = checkout / view.SOURCE
    path.write_text(path.read_text(encoding="utf-8").replace(",10,77", ",14,77"), encoding="utf-8")
    with pytest.raises(ValueError, match="chart scale"):
        view.render(checkout)


def test_rebuild_and_detect_stale_copy(checkout: Path) -> None:
    assert view.main(["--check"]) == 0
    assert view.main(["--check"], root=checkout) == 1
    assert view.main(["--write"], root=checkout) == 0
    assert view.main(["--check"], root=checkout) == 0
    assert (checkout / view.OUTPUT).read_bytes() == (view.ROOT / view.OUTPUT).read_bytes()
    path = checkout / view.SOURCE
    path.write_text(
        path.read_text(encoding="utf-8").replace(",16,0,47", ",16,1,47"), encoding="utf-8"
    )
    assert view.main(["--check"], root=checkout) == 1
