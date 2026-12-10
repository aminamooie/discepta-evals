"""The dispute list: where the two families disagree, item by item. A diagnostic, kept for
re-checking; it no longer decides the reading."""

from __future__ import annotations

import csv
from fractions import Fraction
from pathlib import Path

import pytest

from demo import study
from demo.blinding import Verdicts
from demo.disputes import (
    AGREE,
    CUT_SHORT,
    DISPUTE,
    MISSING,
    ONE_SIDED,
    OPPOSITE,
    compare,
    not_rated,
)
from demo.reading import BETTER, read
from demo.settings import DEFAULT

ARMS = ("baseline", "candidate")


@pytest.mark.parametrize(
    ("verdicts", "status", "note"),
    [
        (("baseline", "baseline"), AGREE, ""),
        (("candidate", "candidate"), AGREE, ""),
        (("even", "even"), AGREE, ""),
        (("candidate", "even"), DISPUTE, ONE_SIDED),
        (("even", "baseline"), DISPUTE, ONE_SIDED),
        (("baseline", "candidate"), DISPUTE, OPPOSITE),
        (("candidate", "baseline"), DISPUTE, OPPOSITE),
        (("candidate", None), MISSING, "one rating missing"),
        ((None, "even"), MISSING, "one rating missing"),
        ((None, None), MISSING, "both ratings missing"),
    ],
)
def test_each_case_of_the_comparison(verdicts: Verdicts, status: str, note: str) -> None:
    outcome = compare("item-01", verdicts)
    assert (outcome.status, outcome.note, outcome.verdicts) == (status, note, verdicts)


def test_an_item_with_a_run_cut_short_is_listed_without_verdicts() -> None:
    outcome = not_rated("item-12")
    assert (outcome.status, outcome.verdicts) == (CUT_SHORT, (None, None))


def test_disputes_are_listed_but_do_not_decide_the_reading() -> None:
    # Each family prefers the candidate on 24 of 30 items, but not on the same items:
    # 12 items are disputed, and each family's own reading still clears the allowance.
    first = ["candidate"] * 24 + ["baseline"] * 6
    second = ["baseline"] * 6 + ["candidate"] * 24
    verdicts = list(zip(first, second, strict=True))
    outcomes = [compare(f"item-{number}", pair) for number, pair in enumerate(verdicts)]
    assert sum(1 for outcome in outcomes if outcome.status == DISPUTE) == 12
    assert read(verdicts, ("x", "y"), ARMS, (), Fraction(1, 20)).verdict == BETTER


def test_the_demo_lists_every_item_and_every_dispute(frozen_dir: Path) -> None:
    study.run(frozen_dir)
    with (frozen_dir / "outcomes.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    with (frozen_dir / "disputes.csv").open(encoding="utf-8", newline="") as handle:
        listed = {row["item"]: row for row in csv.DictReader(handle)}
    assert len(rows) == DEFAULT.n_items
    disputed = [row for row in rows if row["status"] == DISPUTE]
    assert disputed
    assert set(listed) == {row["item"] for row in disputed}
    for row in disputed:
        pair = (row["strict-on-harm"], row["strict-on-completeness"])
        assert pair[0] != pair[1]
        entry = listed[row["item"]]
        assert (entry["strict-on-harm"], entry["strict-on-completeness"]) == pair
