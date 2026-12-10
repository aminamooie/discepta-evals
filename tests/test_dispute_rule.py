"""4. The dispute rule: every case, and how the reading treats what it leaves uncounted."""

from __future__ import annotations

import csv
from fractions import Fraction
from pathlib import Path

import pytest

from demo import study
from demo.blinding import Verdicts
from demo.reading import (
    COUNTED,
    DISPUTE,
    INCONCLUSIVE,
    MISSING,
    ONE_SIDED,
    OPPOSITE,
    Outcome,
    combine,
    goes_against,
    read,
)

ARMS = ("arm-1", "arm-2")
ALPHA = Fraction(1, 20)


@pytest.mark.parametrize(
    ("verdicts", "status", "counted_as", "note"),
    [
        (("arm-1", "arm-1"), COUNTED, "arm-1", ""),
        (("arm-2", "arm-2"), COUNTED, "arm-2", ""),
        (("even", "even"), COUNTED, "even", ""),
        (("arm-1", "even"), DISPUTE, None, ONE_SIDED),
        (("even", "arm-2"), DISPUTE, None, ONE_SIDED),
        (("arm-1", "arm-2"), DISPUTE, None, OPPOSITE),
        (("arm-2", "arm-1"), DISPUTE, None, OPPOSITE),
        (("arm-1", None), MISSING, None, "one rating missing"),
        ((None, "even"), MISSING, None, "one rating missing"),
        ((None, None), MISSING, None, "both ratings missing"),
    ],
)
def test_each_case_of_the_dispute_rule(
    verdicts: Verdicts, status: str, counted_as: str | None, note: str
) -> None:
    outcome = combine("item-01", verdicts)
    assert (outcome.status, outcome.counted_as, outcome.note) == (status, counted_as, note)
    assert outcome.verdicts == verdicts


@pytest.mark.parametrize(
    ("verdicts", "against"),
    [
        (("arm-2", "arm-2"), False),  # counted for the leader
        (("arm-2", "even"), False),  # both families agree arm-1 is not better
        (("even", "arm-1"), True),
        (("arm-1", "arm-2"), True),
        (("arm-2", None), True),  # the missing rating could have said anything
        ((None, None), True),
    ],
)
def test_the_least_favourable_value_of_an_item_for_the_leader(
    verdicts: Verdicts, against: bool
) -> None:
    assert goes_against(combine("item-01", verdicts), "arm-2") is against


def outcomes(**counts: int) -> list[Outcome]:
    """Outcomes with the given number of items of each kind, leader arm-2 where it matters."""
    kinds: dict[str, Verdicts] = {
        "first": ("arm-1", "arm-1"),
        "second": ("arm-2", "arm-2"),
        "even": ("even", "even"),
        "one_sided_for_second": ("arm-2", "even"),
        "one_sided_for_first": ("even", "arm-1"),
        "opposite": ("arm-1", "arm-2"),
        "missing": ("arm-2", None),
    }
    made: list[Outcome] = []
    for kind, count in counts.items():
        made += [combine(f"{kind}-{number}", kinds[kind]) for number in range(count)]
    return made


def test_a_difference_that_survives_every_dispute_is_claimed() -> None:
    reading = read(outcomes(second=20, first=2, one_sided_for_second=3, opposite=1), ARMS, ALPHA)
    assert reading.against == 1
    assert (reading.needed, reading.worst_needed) == (17, 17)  # out of 22, then out of 23
    assert reading.verdict == "arm-2 ahead"


def test_a_difference_that_disputes_could_reverse_is_inconclusive() -> None:
    reading = read(outcomes(second=15, first=3, opposite=6), ARMS, ALPHA)
    assert reading.leader == "arm-2"
    assert reading.needed == 14  # 15 of 18 clears it on counted items
    assert reading.worst_needed == 18  # 15 of 24 does not
    assert reading.verdict == INCONCLUSIVE
    assert "could reverse it" in reading.reason


def test_a_missing_rating_counts_against_the_leader_in_the_worst_case() -> None:
    clear = read(outcomes(second=14, first=1), ARMS, ALPHA)
    assert clear.verdict == "arm-2 ahead"  # 14 of 15
    with_missing = read(outcomes(second=14, first=1, missing=4), ARMS, ALPHA)
    assert with_missing.against == 4
    assert with_missing.verdict == INCONCLUSIVE  # 14 of 19 needs 15


def test_one_sided_disputes_for_the_leader_do_not_count_against_it() -> None:
    reading = read(outcomes(second=14, first=1, one_sided_for_second=10), ARMS, ALPHA)
    assert reading.against == 0
    assert reading.verdict == "arm-2 ahead"


def test_a_difference_within_the_allowance_is_inconclusive() -> None:
    reading = read(outcomes(second=12, first=8), ARMS, ALPHA)
    assert reading.leader is None
    assert reading.verdict == INCONCLUSIVE
    assert reading.reason.startswith("within the allowance")


def test_too_few_decided_items_cannot_clear_the_allowance() -> None:
    reading = read(outcomes(second=5, even=30), ARMS, ALPHA)
    assert reading.needed is None
    assert reading.verdict == INCONCLUSIVE


def test_the_rule_treats_the_arms_alike() -> None:
    reading = read(outcomes(first=20, second=2), ARMS, ALPHA)
    assert reading.verdict == "arm-1 ahead"


def test_disputes_are_listed_with_both_verdicts_and_never_counted(frozen_dir: Path) -> None:
    study.run(frozen_dir)
    with (frozen_dir / "outcomes.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    with (frozen_dir / "disputes.csv").open(encoding="utf-8", newline="") as handle:
        listed = {row["item"]: row for row in csv.DictReader(handle)}
    disputed = [row for row in rows if row["status"] == DISPUTE]
    assert disputed
    assert set(listed) == {row["item"] for row in disputed}
    for row in disputed:
        assert row["counted_as"] == ""
        pair = (row["strict-on-harm"], row["strict-on-completeness"])
        assert pair[0] != pair[1]
        entry = listed[row["item"]]
        assert (entry["strict-on-harm"], entry["strict-on-completeness"]) == pair
