"""Rebuild both readings. Test the difference between missing, overlapping and ahead."""

from fractions import Fraction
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


def test_four_different_drafts_lead_in_two_of_six_ways() -> None:
    drafts = ("9", "8", "7", "6")
    assert e1.by_chance([("A", "higher", drafts)]) == e1.Chance(6, 1, 0, 2, Fraction(1, 3))
    assert e1.by_chance([("A", "lower", drafts)]) == e1.Chance(6, 0, 1, 2, Fraction(1, 3))


def test_one_deal_counts_for_every_measure_of_its_set() -> None:
    cell = ("higher", ("9", "8", "7", "6"))
    # Two measures of one set lead together. Two sets are dealt apart, so they rarely agree.
    assert e1.by_chance([("A", *cell), ("A", *cell)]) == e1.Chance(6, 2, 0, 2, Fraction(2, 3))
    assert e1.by_chance([("A", *cell), ("B", *cell)]) == e1.Chance(36, 2, 0, 2, Fraction(2, 3))


def test_a_tie_or_a_missing_draft_never_leads() -> None:
    nobody = e1.Chance(6, 0, 0, 6, Fraction(0))
    assert e1.by_chance([("A", "lower", ("0", "0", "0", "0"))]) == nobody
    assert e1.by_chance([("A", "lower", ("1", "1", "0", "NA"))]) == nobody


def test_measures_match_only_when_every_draft_has_the_same_numbers() -> None:
    def row(measure: str, case: str, drafts: str, direction: str = "lower") -> e1.Row:
        return dict(measure=measure, direction=direction, case=case, reader="gpt", drafts=drafts)

    rows = [
        row("harm", "A", "1 1 0 0"),
        row("harm", "B", "0 0 0 0"),
        row("new problems", "B", "0 0 0 0"),
        row("new problems", "A", "1 1 0 0"),
        row("broken facts", "A", "1 1 0 0"),
        row("broken facts", "B", "0 1 0 0"),
        row("repairs", "A", "1 1 0 0", "higher"),
        row("repairs", "B", "0 0 0 0", "higher"),
    ]
    groups = [["harm", "new problems"], ["broken facts"], ["repairs"]]
    assert e1.same_numbers(rows) == groups


def test_the_second_count_takes_the_three_matching_measures_once() -> None:
    assert e1.chances(once=True) == {
        "Discepta-Opus": e1.Chance(216, 1, 4, 60, Fraction(2)),
        "Discepta-GPT": e1.Chance(216, 4, 0, 60, Fraction(5, 3)),
    }


def test_no_side_leads_on_the_new_contract() -> None:
    opus = next(r for r in e1.check() if r.first == "Discepta-Opus" and r.deciding)
    leads = [case for case, outcome in opus.outcomes if outcome in ("first", "second")]
    assert len(leads) == 9
    assert set(leads) == {"dev family A", "dev family B"}


def test_the_pages_quote_the_chance_that_the_script_computes(
    capsys: pytest.CaptureFixture[str],
) -> None:
    planned, once = e1.chances(), e1.chances(once=True)
    opus, gpt = planned["Discepta-Opus"], planned["Discepta-GPT"]
    assert opus == e1.Chance(216, 1, 8, 10, Fraction(10, 3))
    assert gpt == e1.Chance(216, 4, 0, 60, Fraction(5, 3))
    opus_once = once["Discepta-Opus"]

    def page(name: str) -> str:
        return " ".join((e1.ROOT / name).read_text(encoding="utf-8").split())

    def ways(chance: e1.Chance) -> str:
        share = f"{float(100 * chance.as_large / chance.ways):.0f}%"
        return f"{chance.as_large} of {chance.ways} ({share})"

    findings, studies, readme = page("FINDINGS.md"), page("STUDIES.md"), page("README.md")
    for label, c in (
        ("All 11 measures, as planned", opus),
        ("The three matching measures counted once", opus_once),
    ):
        assert f"| {label} | {c.second} | {c.first} | {ways(c)} |" in findings
        assert ways(c).replace(" (", " ways (") in studies
    assert f"it's {opus_once.second} to {opus_once.first}" in findings
    assert f"it's {opus_once.second} to {opus_once.first}" in studies
    assert f"it's {opus_once.second} to {opus_once.first}, a gap that chance alone" in readme
    assert opus_once.as_large / opus_once.ways > 1 / 4
    assert "gives more than 1 time in 4" in readme
    assert f"a gap of four comes up in {ways(gpt).replace(' (', ' ways (')}" in studies
    for text in (findings, studies):
        assert "on the new contract nobody led" in text.casefold()
    held_out = "on the one contract held out from development, neither side"
    assert f"{held_out} had a clear advantage" in findings.casefold()
    cells = next(r for r in e1.check() if r.first == "Discepta-Opus" and r.deciding).outcomes
    fresh = [outcome for case, outcome in cells if case == "E1 fresh contract"]
    assert not {"first", "second", "missing"} & set(fresh)
    claim = f"{held_out} showed a clear advantage across {len(fresh)} comparisons"
    assert claim in readme.casefold()
    assert opus.leads + gpt.leads == 5
    by_model = f"{float(opus.leads):.1f} with Opus, {float(gpt.leads):.1f} with GPT"
    for table in ("e1_ahead_cells", "e1_like_for_like"):
        assert f"it's 5 on average ({by_model}, " in page(f"tables/{table}.md")
    assert f"give 5 on average, {by_model.replace(', ', ' and ')}, because" in studies
    assert e1.main() == 0
    printed = capsys.readouterr().out
    for line in (
        "Discepta-Opus against the Opus chat: 1 to 8, a gap as large in 10 ways (5%)",
        "Discepta-GPT against the GPT chat, repeated: 4 to 0, a gap as large in 60 ways (28%)",
        "changes rated harmful, problems introduced, unasked terms",
        "Discepta-Opus against the Opus chat: 1 to 4, a gap as large in 60 ways (28%)",
    ):
        assert line in printed


def test_figure_encodes_every_pair_and_distinguishes_absence() -> None:
    svg = e1.ComparisonChart("data/e1_measures.csv").render(e1.ROOT)
    tree = ElementTree.fromstring(svg)
    assert len(tree.findall(".//{*}rect")) == 1 + 4 + 3 * 55  # the Opus pair is drawn once
    assert svg.count('stroke="#778c9a"') == 1 + 55 + 15  # key plus absent draft values
    assert "GPT, first reading. Discepta leads 0, chat leads 0, draft missing 55, no clear" in svg
    assert "Discepta leads 4, chat leads 0, draft missing 15, no clear lead 36" in svg
    assert "Opus, both readings. Discepta leads 1, chat leads 8, draft missing 0" in svg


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
