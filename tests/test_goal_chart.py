"""The README's first figure: repairs against harm for the five setups, beside the goal."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest

from tools import repair_view as view
from tools.goal_chart import GoalChart

REPO = Path(__file__).resolve().parent.parent
SOURCE = "data/who_finds_who_fixes.csv"
VERSIONS = [(dark, small) for dark in (False, True) for small in (False, True)]


def with_row(tmp_path: Path, old: str, new: str) -> Path:
    """A copy of the data with one row changed."""
    path = tmp_path / SOURCE
    path.parent.mkdir(parents=True)
    shutil.copyfile(REPO / SOURCE, path)
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1
    path.write_text(text.replace(old, new), encoding="utf-8")
    return tmp_path


def test_the_readme_opens_with_the_figure_and_says_it_in_words() -> None:
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    picture = "\n".join(
        [
            "<picture>",
            '  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" '
            'srcset="tables/who_finds_who_fixes-small-dark.svg">',
            '  <source media="(max-width: 600px)" srcset="tables/who_finds_who_fixes-small.svg">',
            '  <source media="(prefers-color-scheme: dark)" '
            'srcset="tables/who_finds_who_fixes-dark.svg">',
            f'  <img src="tables/who_finds_who_fixes.svg" alt="{GoalChart(SOURCE).words(REPO)}">',
            "</picture>",
        ]
    )
    assert readme.count(picture) == 1
    assert readme.index(picture) == readme.index("<picture>")


@pytest.mark.parametrize(("dark", "small"), VERSIONS)
def test_every_setup_is_shown_with_its_counts(dark: bool, small: bool) -> None:
    svg = GoalChart(SOURCE, dark=dark, small=small).render(REPO)
    arms = view.load(REPO / SOURCE)
    assert svg.count("<circle") == len(arms) + 2  # two more in the legend
    for arm in arms:
        assert f"{arm.harmful} of {arm.applied}" in svg.split("</desc>")[1]
    width = re.search(r'viewBox="0 0 (\d+) ', svg)
    assert width is not None
    if small:  # a phone shows a README about 358 px wide
        assert int(width.group(1)) <= 420
    assert min(float(size) for size in re.findall(r'font-size="([\d.]+)"', svg)) >= 13


def test_a_setup_in_the_goal_area_is_refused_because_the_figure_calls_it_empty(
    tmp_path: Path,
) -> None:
    root = with_row(tmp_path, "Opus,plain Opus at high,17,1,50", "Opus,plain Opus at high,18,1,50")
    with pytest.raises(ValueError, match="reaches the goal"):
        GoalChart(SOURCE).render(root)


def test_a_setup_outside_the_axes_is_refused(tmp_path: Path) -> None:
    root = with_row(tmp_path, "Opus,plain GPT agent,18,10,77", "Opus,plain GPT agent,18,20,77")
    with pytest.raises(ValueError, match="outside the axes"):
        GoalChart(SOURCE).render(root)
