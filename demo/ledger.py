"""The rating ledger: one slot per (item, rater family).

Every slot must end either rated or missing, and a missing rating keeps its
reason. The ledger closes only when no slot is open, and only a closed ledger
can be unblinded. So a rating can be neither dropped silently nor added after
the key has been applied.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass

A = "A"
B = "B"
EVEN = "even"
PREFERENCES = (A, B, EVEN)


@dataclass(frozen=True)
class Rating:
    """A blind rating: which label the family prefers, its answer on the quotes, and
    the edits it calls harmful, which go to the harm gate and not into the preference."""

    item_id: str
    family: str
    prefers: str  # "A", "B" or "even"
    quotes_found: tuple[bool, bool]  # for A and for B: every quote is in the document
    # For A and for B: the places of the edits it calls harmful, counted from 1.
    harmful: tuple[tuple[int, ...], tuple[int, ...]] = ((), ())


@dataclass(frozen=True)
class Missing:
    """A rating that did not arrive, with the reason."""

    item_id: str
    family: str
    reason: str


Entry = Rating | Missing


class LedgerOpenError(Exception):
    """The ledger was closed while a rating slot was still open."""


class Ledger:
    """Collects ratings and failures until every slot is accounted for."""

    def __init__(self, item_ids: Sequence[str], families: tuple[str, str]) -> None:
        self.item_ids = tuple(item_ids)
        self.families = families
        self._entries: dict[tuple[str, str], Entry] = {}

    def record(self, entry: Entry) -> None:
        slot = (entry.item_id, entry.family)
        if entry.item_id not in self.item_ids or entry.family not in self.families:
            raise KeyError(f"no rating slot for {entry.item_id} / {entry.family}")
        if slot in self._entries:
            raise ValueError(f"rating slot {entry.item_id} / {entry.family} is already filled")
        if isinstance(entry, Rating) and entry.prefers not in PREFERENCES:
            raise ValueError(f"unknown preference {entry.prefers!r}")
        self._entries[slot] = entry

    def open_slots(self) -> list[tuple[str, str]]:
        return [
            (item_id, family)
            for item_id in self.item_ids
            for family in self.families
            if (item_id, family) not in self._entries
        ]

    def close(self) -> ClosedLedger:
        still_open = self.open_slots()
        if still_open:
            item_id, family = still_open[0]
            raise LedgerOpenError(
                f"{len(still_open)} rating slot(s) still open, the first {item_id} / {family}"
            )
        return ClosedLedger(self.item_ids, self.families, dict(self._entries))


@dataclass(frozen=True)
class ClosedLedger:
    """Every slot rated or missing. Obtain one from ``Ledger.close``."""

    item_ids: tuple[str, ...]
    families: tuple[str, str]
    entries: Mapping[tuple[str, str], Entry]

    def entry(self, item_id: str, family: str) -> Entry:
        return self.entries[(item_id, family)]

    def ordered(self) -> list[Entry]:
        return [
            self.entry(item_id, family) for item_id in self.item_ids for family in self.families
        ]

    @property
    def missing(self) -> tuple[Missing, ...]:
        return tuple(entry for entry in self.ordered() if isinstance(entry, Missing))

    @property
    def complete(self) -> bool:
        return not self.missing

    def rated_count(self, family: str) -> int:
        return sum(
            1 for item_id in self.item_ids if isinstance(self.entry(item_id, family), Rating)
        )
