"""Rebuild both readings. Test the difference between missing, overlapping and ahead."""

from pathlib import Path
from shutil import copytree
from xml.etree import ElementTree

import pytest

from tools import e1, regenerate


@pytest.mark.parametrize(
    ("direction", "left", "right", "expected"),
    [
        ("higher", ("11", "10"), ("8", "9"), "first"),
        ("lower", ("11", "10"), ("8", "9"), "second"),
        ("higher", ("8", "11"), ("9", "10"), "overlap"),
        ("lower", ("8", "9"), ("9", "10"), "overlap"),
        ("lower", ("0", "0"), ("0", "0"), "overlap"),
        ("lower", ("NA", "0"), ("1", "1"), "missing"),
        ("higher", ("10", "10"), ("0", "NA"), "missing"),
    ],
)
def test_two_against_two(
    direction: str, left: tuple[str, str], right: tuple[str, str], expected: str
) -> None:
    assert e1.compare(direction, left, right) == expected


def test_missing_never_hides_a_bad_count() -> None:
    with pytest.raises(ValueError, match="counts"):
        e1.compare("lower", ("NA", "-1"), ("0", "1"))
    with pytest.raises(ValueError, match="direction"):
        e1.compare("either", ("0", "0"), ("1", "1"))


def test_all_reported_values_and_their_provenance_match(capsys: pytest.CaptureFixture[str]) -> None:
    readings = e1.check()
    assert len(readings) == 10
    deciding = [r for r in readings if r.deciding]
    assert [
        (r.count("first"), r.count("second"), r.count("overlap"), r.count("missing"))
        for r in deciding
    ] == [(0, 0, 0, 55), (1, 8, 46, 0), (4, 0, 36, 15), (1, 8, 46, 0)]
    assert deciding[1].outcomes == deciding[3].outcomes
    a = deciding[2].outcomes
    assert [c for c, result in a if result == "first"] == ["dev family A"] * 4
    assert [c for c, result in a if result == "missing"] == ["E1 fresh contract"] * 15
    assert e1.main() == 0
    assert "Matched 40 recorded leads and 10 pair summaries" in capsys.readouterr().out


def test_figure_encodes_every_pair_and_distinguishes_absence() -> None:
    svg = e1.ComparisonChart("data/e1_measures.csv").render(e1.ROOT)
    tree = ElementTree.fromstring(svg)
    assert len(tree.findall(".//{*}rect")) == 1 + 4 + 4 * 55
    assert svg.count('stroke="#778c9a"') == 1 + 55 + 15  # key plus absent draft values
    assert "Discepta ahead 4, chat ahead 0, missing 15, overlapping 36" in svg


@pytest.mark.parametrize(
    ("file", "old", "new", "diagnostic"),
    [
        ("e1_ahead_cells", "8 8 against 9 9", "7 8 against 9 9", "e1_ahead_cells"),
        ("e1_like_for_like", "yes,55,0,0", "yes,55,1,0", "e1_like_for_like"),
        ("e1_measures", "11,11,11,10,9,NA", "11,11,11,10,8,NA", "outside the two"),
        ("e1_measures", "11,11,11,10,9,NA", "8,11,11,10,9,NA", "e1_ahead_cells"),
        ("e1_measures", "fixed,higher", "fixed,descriptive", "55 distinct"),
        ("e1_measures", "fixed,higher", "fixed,unknown", "direction"),
        ("e1_measures", ",11,11,9,9\n", ",11,11,9,NA\n", "Missing amended"),
        (
            "e1_measures",
            "planted problems fixed,higher,dev family A,claude",
            "planted problems fixed,higher,dev family A,gpt",
            "55 distinct",
        ),
    ],
)
def test_drift_fails_closed(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    file: str,
    old: str,
    new: str,
    diagnostic: str,
) -> None:
    copytree(e1.ROOT / "data", tmp_path / "data")
    path = tmp_path / "data" / f"{file}.csv"
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    assert e1.main(tmp_path) == 1
    assert diagnostic in capsys.readouterr().err


def test_duplicate_lead_is_not_collapsed_to_a_set(tmp_path: Path) -> None:
    copytree(e1.ROOT / "data", tmp_path / "data")
    p = tmp_path / "data/e1_ahead_cells.csv"
    lines = p.read_text(encoding="utf-8").splitlines()
    p.write_text("\n".join([*lines, lines[-1]]) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="e1_ahead_cells"):
        e1.check(tmp_path)


def test_rendering_can_pass_with_the_wrong_count(tmp_path: Path) -> None:
    copytree(e1.ROOT / "data", tmp_path / "data")
    path = tmp_path / "data/e1_like_for_like.csv"
    original = path.read_text(encoding="utf-8")
    path.write_text(original.replace("yes,55,4,0", "yes,55,5,0", 1), encoding="utf-8")
    registry = (regenerate.Table("data/e1_like_for_like.csv", "E1 summaries"),)
    assert regenerate.main([], root=tmp_path, registry=registry) == 0
    assert regenerate.main(["--check"], root=tmp_path, registry=registry) == 0
    with pytest.raises(ValueError, match="e1_like_for_like"):
        e1.check(tmp_path)
