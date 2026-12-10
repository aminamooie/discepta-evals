"""The judging steps in their fixed order: blind, rate, close, unblind, combine, read.

The demo run and the equal-arms check both go through ``judge``, so the false
alarms are measured on exactly the rule the run applies.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from fractions import Fraction

from demo.blinding import Key, Packet, blind, unblind
from demo.ledger import ClosedLedger, Ledger, Missing, Rating
from demo.raters import RatingError, rate
from demo.reading import Outcome, Reading, combine, read
from demo.settings import RaterFamily, Settings
from demo.synthetic import Item

Rater = Callable[[Packet, RaterFamily], Rating]


@dataclass(frozen=True)
class Judged:
    packets: tuple[Packet, ...]
    key: Key
    ledger: ClosedLedger
    outcomes: tuple[Outcome, ...]
    reading: Reading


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
    packets, key = blind(items, settings.arm_names, settings.salt)
    ledger = collect(packets, settings.families, rater)
    verdicts = unblind(ledger, key)
    outcomes = tuple(combine(item_id, verdicts[item_id]) for item_id in ledger.item_ids)
    reading = read(outcomes, settings.arm_names, Fraction(settings.alpha))
    return Judged(packets=packets, key=key, ledger=ledger, outcomes=outcomes, reading=reading)
