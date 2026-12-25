"""The README's timeline figure: generated from its CSV, light and dark, wide and for a phone."""

from __future__ import annotations

import csv
import re
import shutil
from html import escape
from pathlib import Path

import pytest

from tools import regenerate
from tools.regenerate import REGISTRY, TIMELINE_KINDS, TimelineChart, read_csv

REPO = Path(__file__).resolve().parent.parent
SOURCE = "data/product_timeline.csv"
LONG = "a line of text far longer than any column of the figure could ever hold"


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A copy of the table sources and the committed tables."""
    shutil.copytree(REPO / "data", tmp_path / "data")
    shutil.copytree(REPO / "demo" / "output", tmp_path / "demo" / "output")
    shutil.copytree(REPO / "tables", tmp_path / "tables")
    shutil.copy(REPO / "STUDIES.md", tmp_path)
    return tmp_path


def load(root: Path) -> list[dict[str, str]]:
    header, body = read_csv(root / SOURCE)
    return [dict(zip(header, row, strict=True)) for row in body]


def rewrite(root: Path, change: dict[str, str], where: int = 0) -> None:
    """Change one row of the copied CSV, keeping its notes."""
    path = root / SOURCE
    lines = path.read_text(encoding="utf-8").splitlines()
    notes = [line for line in lines if line.startswith("#")]
    rows = list(csv.DictReader(line for line in lines if not line.startswith("#")))
    rows[where].update(change)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write("".join(f"{note}\n" for note in notes))
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def words(svg: str) -> list[str]:
    """The figure's visible text, line by line, without markup."""
    return [re.sub(r"<[^>]+>", "", text) for text in re.findall(r"<text[^>]*>.*?</text>", svg)]


def dots(svg: str) -> list[str]:
    return re.findall(r"<circle [^>]*/>", svg)


def test_every_version_and_the_table_are_registered() -> None:
    targets = {entry.target for entry in REGISTRY if entry.source == SOURCE}
    assert targets == {
        "tables/product_timeline.svg",
        "tables/product_timeline-dark.svg",
        "tables/product_timeline-small.svg",
        "tables/product_timeline-small-dark.svg",
        "tables/product_timeline.md",
    }


@pytest.mark.parametrize("small", [False, True])
def test_light_and_dark_show_the_same_words_in_their_own_colours(small: bool) -> None:
    light = TimelineChart(SOURCE, small=small).render(REPO)
    dark = TimelineChart(SOURCE, dark=True, small=small).render(REPO)
    assert words(light) == words(dark)
    assert 'fill="#ffffff"' in light
    assert "#0d1117" not in light
    assert 'fill="#0d1117"' in dark
    assert "#ffffff" not in dark


def test_every_hero_row_appears_in_order_with_its_kind_of_dot() -> None:
    rows = load(REPO)
    hero = [row for row in rows if row["hero"] == "yes"]
    for dark in (False, True):
        svg = TimelineChart(SOURCE, dark=dark).render(REPO)
        shown = words(svg)
        lines = " ".join(shown)  # what was compared and found may wrap onto a second line
        places = [shown.index(escape(row["when"])) for row in hero]
        assert places == sorted(places)
        for row in hero:
            assert f"{escape(row['compared'])}: {escape(row['found'])}" in lines
            assert escape(row["product_change"]) in shown
        # The legend draws one dot per kind; then each row shown has one.
        row_dots = dots(svg)[len(TIMELINE_KINDS) :]
        assert len(row_dots) == len(hero)
        for dot, row in zip(row_dots, hero, strict=True):
            colour = TIMELINE_KINDS[row["kind"]][2 if dark else 1]
            if colour:
                assert f'fill="{colour}"' in dot
            else:
                assert 'r="5"' in dot  # an open ring
        assert f"Showing {len(hero)} of the {len(rows)} rows in {SOURCE}." in svg


def test_a_finding_too_long_for_one_line_takes_a_second(root: Path) -> None:
    first = load(root)[0]
    assert first["hero"] == "yes"
    rewrite(root, {"found": LONG}, 0)
    after = TimelineChart(SOURCE).render(root).split(f">{escape(first['when'])}</text>", 1)[1]
    (top, one), (below, two) = re.findall(r'<text x="122" y="([\d.]+)">(.*?)</text>', after)[:2]
    assert float(below) - float(top) == 17
    assert re.sub(r"<[^>]+>", "", f"{one} {two}") == f"{first['compared']}: {LONG}"
    assert re.sub(r"<[^>]+>", "", two) in LONG  # the second line is all finding, in bold
    assert two.startswith('<tspan font-weight="600">')


def test_the_phone_version_shows_each_date_and_change_in_order_with_its_kind_of_dot() -> None:
    rows = load(REPO)
    hero = [row for row in rows if row["hero"] == "yes"]
    for dark in (False, True):
        svg = TimelineChart(SOURCE, dark=dark, small=True).render(REPO)
        shown = words(svg)
        lines = " ".join(shown)  # a change may wrap onto more lines
        places = [shown.index(escape(row["when"])) for row in hero]
        assert places == sorted(places)
        for row in hero:
            assert escape(row["product_change"]) in lines
            assert escape(row["era"]) in shown
        # What the wide figure shows, less what was compared and found; a dot for no other row.
        for row in hero:
            assert escape(row["compared"]) not in lines
            assert escape(row["found"]) not in lines
        row_dots = dots(svg)[len(TIMELINE_KINDS) :]
        assert len(row_dots) == len(hero)
        for dot, row in zip(row_dots, hero, strict=True):
            colour = TIMELINE_KINDS[row["kind"]][2 if dark else 1]
            assert f'fill="{colour}"' in dot if colour else 'r="5"' in dot
        assert f"Showing {len(hero)} of the {len(rows)} rows in" in lines


def test_the_phone_version_is_narrow_and_its_type_reads_on_a_phone() -> None:
    # A phone shows a README about 358 px wide: 400 wide, 13 px type shows at 11.6 px.
    for dark in (False, True):
        svg = TimelineChart(SOURCE, dark=dark, small=True).render(REPO)
        width = re.search(r'viewBox="0 0 ([\d.]+) ', svg)
        assert width is not None
        assert float(width.group(1)) <= 420
        assert min(float(size) for size in re.findall(r'font-size="([\d.]+)"', svg)) >= 13


def test_the_readme_embeds_every_version_and_its_alt_text_is_the_figure_in_words() -> None:
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    alt = TimelineChart(SOURCE).words(REPO)
    # A <picture> shows its first source whose media match: the phone's two come first.
    picture = "\n".join(
        [
            "<picture>",
            '  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" '
            'srcset="tables/product_timeline-small-dark.svg">',
            '  <source media="(max-width: 600px)" srcset="tables/product_timeline-small.svg">',
            '  <source media="(prefers-color-scheme: dark)" '
            'srcset="tables/product_timeline-dark.svg">',
            f'  <img src="tables/product_timeline.svg" alt="{alt}">',
            "</picture>",
            "</p>",
            "",
            f"[The full timeline](tables/product_timeline.md) lists all {len(load(REPO))} rows.",
        ]
    )
    assert readme.count(picture) == 1
    hero = [row for row in load(REPO) if row["hero"] == "yes"]
    count = {kind: sum(row["kind"] == kind for row in hero) for kind in TIMELINE_KINDS}
    for phrase in (
        f"Of the {len(hero)} evaluations shown",
        f"{count['product changed']} changed the product",
        f"{count['held back or dropped']} held something back or dropped it",
        f"{count['testing changed']} changed how I test",
        f"{count['no change recorded']} recorded no change",
    ):
        assert phrase in alt
    for row in hero:
        assert f"{row['when']}: {row['compared']}: {row['found']}" in alt
        assert f"{TIMELINE_KINDS[row['kind']][0]}: {row['product_change']}" in alt


@pytest.mark.parametrize(
    ("change", "where", "message"),
    [
        ({"kind": "improved"}, 0, "unknown kind"),
        ({"hero": "maybe"}, 0, "hero must be yes or no"),
        ({"when": "from the middle of August"}, 0, "too wide"),
        ({"found": f"{LONG}, {LONG}"}, 0, "too wide"),  # one line too long takes a second
        ({"product_change": LONG}, 0, "too wide"),
    ],
)
def test_a_row_the_figure_cannot_show_is_refused(
    root: Path, change: dict[str, str], where: int, message: str
) -> None:
    assert load(root)[where]["hero"] == "yes"
    rewrite(root, change, where)
    with pytest.raises(ValueError, match=message):
        TimelineChart(SOURCE).render(root)


@pytest.mark.parametrize(
    "change",
    [
        {"when": "from the middle of August"},
        {"era": f"Early on: {LONG}"},
        {"product_change": f"{LONG}, {LONG}"},
    ],
)
def test_a_row_the_phone_version_cannot_show_is_refused(root: Path, change: dict[str, str]) -> None:
    assert load(root)[0]["hero"] == "yes"
    rewrite(root, change, 0)
    with pytest.raises(ValueError, match="too wide for the phone version"):
        TimelineChart(SOURCE, small=True).render(root)


def test_an_era_that_returns_is_refused(root: Path) -> None:
    rewrite(root, {"era": load(root)[0]["era"]}, -1)
    with pytest.raises(ValueError, match="returns"):
        TimelineChart(SOURCE).render(root)


def test_a_timeline_with_no_hero_row_is_refused(root: Path) -> None:
    for index in range(len(load(root))):
        rewrite(root, {"hero": "no"}, index)
    with pytest.raises(ValueError, match="no row is marked"):
        TimelineChart(SOURCE).render(root)


@pytest.mark.parametrize(
    ("change", "drifted"),
    [
        # The phone version shows no finding, so a changed finding leaves it as it was.
        ({"found": "nothing finished"}, ("", "-dark")),
        ({"product_change": "Checkpoint built"}, ("", "-dark", "-small", "-small-dark")),
    ],
)
def test_check_catches_drift_in_every_version(
    root: Path,
    capsys: pytest.CaptureFixture[str],
    change: dict[str, str],
    drifted: tuple[str, ...],
) -> None:
    rows = load(root)
    first = next(index for index, row in enumerate(rows) if row["hero"] == "yes")
    rewrite(root, change, first)
    assert regenerate.main(["--check"], root=root) == 1
    errors = capsys.readouterr().err
    for version in ("", "-dark", "-small", "-small-dark"):
        problem = f"tables/product_timeline{version}.svg: differs from its data"
        assert (problem in errors) == (version in drifted)
    assert "tables/product_timeline.md: differs from its data" in errors
