"""The judging steps in their fixed order.

First the runs the evaluation's limit cut short are listed: their items have
no reading and count for neither arm. Then the rest are blinded and rated, the
ledger is closed, the key is applied, and the reading is formed: each family's
reading, agreement across families, the harm gate.

The demo run and the equal-arms check both go through ``judge``, so the false
alarms are measured on exactly the rule the run applies.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from fractions import Fraction

from demo.blinding import HarmCall, Key, Packet, blind, unblind, unblind_harm
from demo.disputes import Outcome, compare, not_rated
from demo.ledger import ClosedLedger, Ledger, Missing, Rating
from demo.raters import RatingError, rate
from demo.reading import Reading, read
from demo.settings import RaterFamily, Settings
from demo.synthetic import Item, run_cost

Rater = Callable[[Packet, RaterFamily], Rating]


@dataclass(frozen=True)
class CutShort:
    """An arm's run that the evaluation's limit stopped: no reading, and never a loss."""

    item_id: str
    arm: str
    reason: str


@dataclass(frozen=True)
class Judged:
    cut_short: tuple[CutShort, ...]
    packets: tuple[Packet, ...]
    key: Key
    ledger: ClosedLedger
    harm: tuple[HarmCall, ...]  # every edit some family calls harmful
    outcomes: tuple[Outcome, ...]  # every item, for the list of disputes
    reading: Reading

    @property
    def complete(self) -> bool:
        """Every item rated by every family: no run cut short, no rating missing."""
        return not self.cut_short and self.ledger.complete

    @property
    def conclusion(self) -> str | None:
        """Only a complete synthetic run can have a study-level verdict."""
        return self.reading.verdict if self.complete else None

    @property
    def scope(self) -> str:
        """Stands in every row of the tables, so that no row is quoted as a result alone."""
        return "complete" if self.complete else "INCOMPLETE"


def cut_short_runs(items: Sequence[Item], settings: Settings) -> tuple[CutShort, ...]:
    """Every run the evaluation's limit stopped, with what it needed."""
    stopped: list[CutShort] = []
    for item in items:
        for arm, output in zip(settings.arms, item.outputs, strict=True):
            if output is None:
                needs = run_cost(arm, item.passages)
                reason = f"needs {needs:g} budget units; the limit is {settings.run_limit:g} a run"
                stopped.append(CutShort(item.item_id, arm.name, reason))
    return tuple(stopped)


def collect(
    packets: Sequence[Packet], families: tuple[RaterFamily, RaterFamily], rater: Rater = rate
) -> ClosedLedger:
    """Every family rates every packet; a failure is recorded with its reason."""
    ledger = Ledger([packet.item_id for packet in packets], (families[0].name, families[1].name))
    for packet in packets:
        for family in families:
            try:
                ledger.record(rater(packet, family))
            except RatingError as failure:
                ledger.record(Missing(packet.item_id, family.name, str(failure)))
    return ledger.close()


def judge(items: Sequence[Item], settings: Settings, rater: Rater = rate) -> Judged:
    stopped = cut_short_runs(items, settings)
    packets, key = blind(
        [item for item in items if item.rateable], settings.arm_names, settings.salt
    )
    ledger = collect(packets, settings.families, rater)
    verdicts = unblind(ledger, key)
    harm = unblind_harm(ledger, key, packets)
    outcomes = tuple(
        compare(item.item_id, verdicts[item.item_id]) if item.rateable else not_rated(item.item_id)
        for item in items
    )
    reading = read(
        [verdicts[item_id] for item_id in ledger.item_ids],
        settings.family_names,
        settings.arm_names,
        harm,
        Fraction(settings.alpha),
    )
    return Judged(stopped, packets, key, ledger, harm, outcomes, reading)
