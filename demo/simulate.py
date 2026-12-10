"""The equal-arms check: how often the frozen rule raises a false alarm.

Both arms are given the same profile, so any "better" or "worse" the rule
reads is a false alarm. The check runs the full judging steps many times on
fresh seeded sets, before any real rating, and its counts go into the manifest.
It counts the combined reading, and for comparison each family's own reading.
The harm gate is not part of the count: it can hold a reading, never make one.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from demo.judging import judge
from demo.reading import INCONCLUSIVE
from demo.settings import Settings
from demo.synthetic import generate


@dataclass(frozen=True)
class FalseAlarms:
    runs: int
    rule: int  # runs in which the combined reading said better or worse
    alone: tuple[int, int]  # runs in which one family's own reading said better or worse


def equal_arms_settings(settings: Settings) -> Settings:
    """The same protocol with the first arm's profile given to both arms."""
    first, second = settings.arms
    return replace(settings, arms=(first, replace(first, name=second.name)))


def equal_arms(settings: Settings, runs: int | None = None) -> FalseAlarms:
    equal = equal_arms_settings(settings)
    total = settings.sim_runs if runs is None else runs
    rule = 0
    alone = [0, 0]
    for run in range(total):
        items = generate(equal, key=(settings.sim_seed, "equal arms", run))
        reading = judge(items, equal).reading
        if reading.combined != INCONCLUSIVE:
            rule += 1
        for index, family in enumerate(reading.families):
            if family.reading != INCONCLUSIVE:
                alone[index] += 1
    return FalseAlarms(runs=total, rule=rule, alone=(alone[0], alone[1]))
