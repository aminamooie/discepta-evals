"""The equal-arms check: how often the frozen rule raises a false alarm.

Both arms are given the same profile, so any difference the rule claims is a
false alarm. The check runs the full judging steps many times on fresh seeded
sets, before any real rating, and its counts go into the manifest. For
comparison it also counts how often one family alone, tested the same way on
its own verdicts, would have claimed a difference.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction

from demo.judging import Judged, judge
from demo.reading import INCONCLUSIVE, needed
from demo.settings import Settings
from demo.synthetic import generate


@dataclass(frozen=True)
class FalseAlarms:
    runs: int
    rule: int  # runs in which the two-family rule claimed a difference
    alone: tuple[int, int]  # runs in which one family alone would have claimed one


def equal_arms_settings(settings: Settings) -> Settings:
    """The same protocol with the first arm's profile given to both arms."""
    first, second = settings.arms
    return replace(settings, arms=(first, replace(first, name=second.name)))


def family_alone_claims(judged: Judged, index: int, alpha: Fraction) -> bool:
    """Whether one family's own verdicts, sign-tested alone, clear the allowance."""
    arms = judged.reading.arms
    verdicts = [outcome.verdicts[index] for outcome in judged.outcomes]
    wins = (verdicts.count(arms[0]), verdicts.count(arms[1]))
    need = needed(wins[0] + wins[1], alpha)
    return need is not None and max(wins) >= need


def equal_arms(settings: Settings, runs: int | None = None) -> FalseAlarms:
    equal = equal_arms_settings(settings)
    alpha = Fraction(settings.alpha)
    total = settings.sim_runs if runs is None else runs
    rule = 0
    alone = [0, 0]
    for run in range(total):
        items = generate(equal, key=(settings.sim_seed, "equal arms", run))
        judged = judge(items, equal)
        if judged.reading.verdict != INCONCLUSIVE:
            rule += 1
        for index in (0, 1):
            if family_alone_claims(judged, index, alpha):
                alone[index] += 1
    return FalseAlarms(runs=total, rule=rule, alone=(alone[0], alone[1]))
