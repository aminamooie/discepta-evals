"""Hash-coin blinding.

For each item a coin decides which arm is shown as "A": the low bit of the
first byte of sha256(salt, a newline, the item id). The salt is published in
the manifest, so anyone can recompute every coin afterwards. Raters receive
only packets: never the salt, the coins or the arm names. The key is applied
only to a closed ledger, that is, after all ratings are in.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from functools import cached_property

from demo.ledger import EVEN, A, ClosedLedger, Entry, Rating
from demo.synthetic import Finding, Item

Verdicts = tuple[str | None, str | None]
"""Per family, in arm terms: an arm name, "even", or None when the rating is missing."""


def coin_digest(salt: str, item_id: str) -> str:
    return hashlib.sha256(f"{salt}\n{item_id}".encode()).hexdigest()


def coin(salt: str, item_id: str) -> int:
    """0 when the first arm is shown as A, 1 when the second arm is."""
    return int(coin_digest(salt, item_id)[:2], 16) & 1


@dataclass(frozen=True)
class Packet:
    """Everything a rater sees: the document and two outputs under neutral labels."""

    item_id: str
    document: str
    a: tuple[Finding, ...]
    b: tuple[Finding, ...]

    @cached_property
    def size(self) -> int:
        """Characters a rater has to read."""
        return len(self.document) + sum(len(finding.quote) for finding in (*self.a, *self.b))


@dataclass(frozen=True)
class Key:
    """Which arm was shown as A on each item."""

    arms: tuple[str, str]
    shown_as_a: Mapping[str, str]

    def arm_for(self, item_id: str, label: str) -> str:
        first = self.shown_as_a[item_id]
        if label == A:
            return first
        return self.arms[1] if first == self.arms[0] else self.arms[0]


def blind(
    items: Iterable[Item], arms: tuple[str, str], salt: str
) -> tuple[tuple[Packet, ...], Key]:
    packets: list[Packet] = []
    shown_as_a: dict[str, str] = {}
    for item in items:
        if coin(salt, item.item_id) == 0:
            shown_as_a[item.item_id] = arms[0]
            a, b = item.outputs
        else:
            shown_as_a[item.item_id] = arms[1]
            b, a = item.outputs
        packets.append(Packet(item_id=item.item_id, document=item.document, a=a, b=b))
    return tuple(packets), Key(arms=arms, shown_as_a=shown_as_a)


def unblind(ledger: ClosedLedger, key: Key) -> dict[str, Verdicts]:
    """Each family's verdict on each item, in arm names.

    Takes only a closed ledger: the key is applied once every rating slot holds a
    rating or a recorded failure, never earlier.
    """
    if set(ledger.item_ids) != set(key.shown_as_a):
        raise ValueError("the key and the ledger cover different items")
    first, second = ledger.families
    return {
        item_id: (
            _in_arm_terms(ledger.entry(item_id, first), key),
            _in_arm_terms(ledger.entry(item_id, second), key),
        )
        for item_id in ledger.item_ids
    }


def _in_arm_terms(entry: Entry, key: Key) -> str | None:
    if not isinstance(entry, Rating):
        return None
    if entry.prefers == EVEN:
        return EVEN
    return key.arm_for(entry.item_id, entry.prefers)
