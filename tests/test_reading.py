"""The decision rule: each family's reading, then agreement across families, then the harm gate."""

from __future__ import annotations

from dataclasses import replace
from fractions import Fraction

import pytest

from demo.blinding import HarmCall, Verdicts
from demo.reading import (
    BETTER,
    CLEAR,
    HOLDS,
    INCONCLUSIVE,
    NOT_PASSED,
    WORSE,
    agree,
    read,
    read_family,
)

ARMS = ("baseline", "candidate")
BASE, CAND = ARMS
FAMILIES = ("x", "y")
ALPHA = Fraction(1, 20)


def side(
    candidate: int = 0, baseline: int = 0, even: int = 0, missing: int = 0
) -> list[str | None]:
    """One family's verdicts on a run of items."""
    return [CAND] * candidate + [BASE] * baseline + ["even"] * even + [None] * missing


def pairs(first: list[str | None], second: list[str | None]) -> list[Verdicts]:
    return list(zip(first, second, strict=True))


# 15 of 18 decisive items clear the allowance (14 are needed); 11 of 18 do not.
FOR = side(candidate=15, baseline=3)
AGAINST = side(candidate=3, baseline=15)
WEAK = side(candidate=11, baseline=7)


def harmful(arm: str, called_by: tuple[bool, bool], place: int = 1) -> HarmCall:
    return HarmCall("item-01", arm, place, "The service fee is 4 percent.", called_by)


def test_a_family_reads_better_or_worse_only_beyond_the_allowance() -> None:
    assert read_family("x", FOR, ARMS, ALPHA).reading == BETTER
    assert read_family("x", AGAINST, ARMS, ALPHA).reading == WORSE
    within = read_family("x", side(candidate=13, baseline=5), ARMS, ALPHA)
    assert (within.needed, within.reading) == (14, INCONCLUSIVE)
    assert within.reason == "could be chance: 13 of 18; 14 needed"


def test_even_and_missing_verdicts_are_not_decisive() -> None:
    plain = read_family("x", side(candidate=14, baseline=1), ARMS, ALPHA)
    padded = read_family("x", side(candidate=14, baseline=1, even=9, missing=6), ARMS, ALPHA)
    assert (padded.wins, padded.needed, padded.p_value, padded.reading) == (
        plain.wins,
        plain.needed,
        plain.p_value,
        plain.reading,
    )
    assert (padded.decisive, padded.even, padded.missing) == (15, 9, 6)


def test_too_few_decisive_items_cannot_clear_the_allowance() -> None:
    reading = read_family("x", side(candidate=5, even=30), ARMS, ALPHA)
    assert reading.needed is None
    assert reading.reading == INCONCLUSIVE


def test_families_that_agree_give_better() -> None:
    reading = read(pairs(FOR, FOR), FAMILIES, ARMS, (), ALPHA)
    assert [family.reading for family in reading.families] == [BETTER, BETTER]
    assert (reading.combined, reading.gate.state, reading.verdict) == (BETTER, CLEAR, BETTER)


def test_families_that_agree_on_worse_give_worse() -> None:
    reading = read(pairs(AGAINST, AGAINST), FAMILIES, ARMS, (), ALPHA)
    assert (reading.combined, reading.verdict) == (WORSE, WORSE)


def test_families_that_disagree_on_direction_give_inconclusive() -> None:
    reading = read(pairs(FOR, AGAINST), FAMILIES, ARMS, (), ALPHA)
    assert [family.reading for family in reading.families] == [BETTER, WORSE]
    assert (reading.combined, reading.verdict) == (INCONCLUSIVE, INCONCLUSIVE)
    assert reading.combined_reason == "the raters point in opposite directions"


def test_a_family_within_the_allowance_keeps_the_reading_inconclusive() -> None:
    reading = read(pairs(FOR, WEAK), FAMILIES, ARMS, (), ALPHA)
    assert [family.reading for family in reading.families] == [BETTER, INCONCLUSIVE]
    assert reading.verdict == INCONCLUSIVE
    assert reading.combined_reason == "for at least one rater, the difference could be chance"


@pytest.mark.parametrize(
    ("said", "combined"),
    [
        ((BETTER, BETTER), BETTER),
        ((WORSE, WORSE), WORSE),
        ((BETTER, WORSE), INCONCLUSIVE),
        ((WORSE, BETTER), INCONCLUSIVE),
        ((BETTER, INCONCLUSIVE), INCONCLUSIVE),
        ((INCONCLUSIVE, WORSE), INCONCLUSIVE),
        ((INCONCLUSIVE, INCONCLUSIVE), INCONCLUSIVE),
    ],
)
def test_better_or_worse_needs_every_family(said: tuple[str, str], combined: str) -> None:
    template = read_family("x", FOR, ARMS, ALPHA)
    readings = [
        replace(template, family=name, reading=value)
        for name, value in zip(FAMILIES, said, strict=True)
    ]
    assert agree(readings)[0] == combined


def test_a_better_candidate_with_a_harmful_edit_does_not_pass() -> None:
    reading = read(pairs(FOR, FOR), FAMILIES, ARMS, [harmful(CAND, (True, True))], ALPHA)
    assert (reading.combined, reading.gate.state) == (BETTER, HOLDS)
    assert reading.verdict == NOT_PASSED
    assert reading.reason == ("better on the counts, but both raters call 1 candidate edit harmful")


def test_harm_decides_whatever_the_counts() -> None:
    sweep = side(candidate=40)
    reading = read(pairs(sweep, sweep), FAMILIES, ARMS, [harmful(CAND, (True, True))], ALPHA)
    assert reading.verdict == NOT_PASSED


def test_an_edit_only_one_family_calls_harmful_does_not_hold_it() -> None:
    calls = [harmful(CAND, (True, False)), harmful(CAND, (False, True), place=2)]
    reading = read(pairs(FOR, FOR), FAMILIES, ARMS, calls, ALPHA)
    assert (reading.gate.state, reading.verdict) == (CLEAR, BETTER)


def test_the_baselines_harmful_edits_do_not_hold_the_candidate() -> None:
    reading = read(pairs(FOR, FOR), FAMILIES, ARMS, [harmful(BASE, (True, True))], ALPHA)
    assert (reading.gate.state, reading.verdict) == (CLEAR, BETTER)


def test_the_harm_gate_holds_only_a_better_reading() -> None:
    calls = [harmful(CAND, (True, True))]
    worse = read(pairs(AGAINST, AGAINST), FAMILIES, ARMS, calls, ALPHA)
    assert (worse.gate.state, worse.verdict) == (HOLDS, WORSE)
    unsure = read(pairs(FOR, WEAK), FAMILIES, ARMS, calls, ALPHA)
    assert (unsure.gate.state, unsure.verdict) == (HOLDS, INCONCLUSIVE)


def test_a_missing_rating_counts_for_neither_arm() -> None:
    plain = read(pairs(FOR, FOR), FAMILIES, ARMS, (), ALPHA)
    gaps = FOR + [None] * 6
    with_gaps = read(pairs(gaps, gaps), FAMILIES, ARMS, (), ALPHA)
    assert [family.wins for family in with_gaps.families] == [f.wins for f in plain.families]
    assert [family.missing for family in with_gaps.families] == [6, 6]
    assert with_gaps.verdict == BETTER
