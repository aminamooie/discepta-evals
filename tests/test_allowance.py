"""5. The noise allowance: an exact sign test fixed before data, checked on equal arms."""

from __future__ import annotations

from dataclasses import replace
from fractions import Fraction
from math import comb
from pathlib import Path

import pytest

from demo.freeze import load_frozen
from demo.reading import allowance_table, needed, two_sided_p
from demo.settings import DEFAULT
from demo.simulate import FalseAlarms, equal_arms, equal_arms_settings

ALPHA = Fraction(DEFAULT.alpha)


def test_exact_two_sided_p_values() -> None:
    assert two_sided_p(9, 10) == Fraction(22, 1024)
    assert two_sided_p(1, 10) == Fraction(22, 1024)
    assert two_sided_p(5, 10) == 1
    assert two_sided_p(0, 0) == 1


@pytest.mark.parametrize(
    ("decided", "need"), [(5, None), (6, 6), (10, 9), (20, 15), (23, 17), (30, 21), (33, 23)]
)
def test_wins_needed(decided: int, need: int | None) -> None:
    assert needed(decided, ALPHA) == need


def test_the_allowance_holds_its_level_exactly() -> None:
    """On equal arms a claim at n decided items has chance at most alpha, for every n."""
    for n in range(1, 201):
        need = needed(n, ALPHA)
        if need is None:
            assert Fraction(2, 2**n) > ALPHA
            continue
        size = Fraction(2 * sum(comb(n, wins) for wins in range(need, n + 1)), 2**n)
        assert size <= ALPHA
        assert need == n or two_sided_p(need - 1, n) > ALPHA


def test_the_allowance_is_in_the_manifest_before_any_rating(frozen_dir: Path) -> None:
    frozen = load_frozen(frozen_dir)
    assert list(frozen.allowance) == allowance_table(DEFAULT.n_items, ALPHA)
    assert not (frozen_dir / "ratings.csv").exists()


def test_false_alarms_on_equal_arms_stay_at_or_below_nominal(
    equal_arms_check: FalseAlarms,
) -> None:
    # The fixed seed is the frozen one: this is the check the demo reports.
    assert equal_arms_check.runs == DEFAULT.sim_runs
    assert Fraction(equal_arms_check.rule, equal_arms_check.runs) <= ALPHA
    for alone in equal_arms_check.alone:
        assert Fraction(alone, equal_arms_check.runs) <= ALPHA


def test_the_combined_reading_is_no_looser_than_either_family_alone(
    equal_arms_check: FalseAlarms,
) -> None:
    assert equal_arms_check.rule <= min(equal_arms_check.alone)


def test_the_equal_arms_check_is_reproducible() -> None:
    small = replace(DEFAULT, sim_runs=25)
    assert equal_arms(small) == equal_arms(small)


def test_equal_arms_differ_only_in_name() -> None:
    equal = equal_arms_settings(DEFAULT)
    assert equal.arm_names == DEFAULT.arm_names
    assert equal.arms[1] == replace(equal.arms[0], name=equal.arms[1].name)
    assert equal.families == DEFAULT.families
